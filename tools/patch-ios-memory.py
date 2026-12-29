#!/usr/bin/env python3
"""WLF iPhone 13 / iOS Jetsam memory & PWA optimization layer.

Applied AFTER tools/patch-ios-save.py in .github/workflows/pages.yml.
Strictly preserves all installed mods, player faces (all 71,996), club logos
(all 5,818), league logos, trophies, balls, and feed backgrounds.
Idempotent and independently revertible (remove the call from pages.yml).
"""
import os
import re
import sys

SW_CONTENT = r'''// WLF optimized Service Worker (OPFS-first for mod/game data, HTTP cache-first
// for hashed engine assets, immutable face caching, bounded worker memory).
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", event => event.waitUntil(self.clients.claim()));

// Keep at most 1 decoded face bundle in SW RAM and release it when idle.
// iOS WebKit counts SW memory against the page's Jetsam budget.
const groups = new Map();
const pending = new Map();
const queue = [];
let active = 0;
let idleTimer = 0;

function scheduleIdleClear() {
  clearTimeout(idleTimer);
  idleTimer = setTimeout(() => {
    if (!active && !pending.size && groups.size) groups.clear();
  }, 15000);
}

async function readOpfsFile(pathname) {
  const root = await self.navigator.storage.getDirectory();
  let dir = await root.getDirectoryHandle("wlf-game");
  const clean = pathname === "/" ? "/index.html" : pathname;
  const path = decodeURIComponent(clean).split("/").filter(Boolean);
  if (!path.length || path.some(p => p === "." || p === ".." || p.includes(":"))) {
    throw Error("unsafe path");
  }
  for (const part of path.slice(0, -1)) dir = await dir.getDirectoryHandle(part);
  return await (await dir.getFileHandle(path.at(-1))).getFile();
}

function mimeFor(pathname) {
  const ext = (pathname === "/" ? "html" : pathname.split(".").pop()).toLowerCase();
  return ({
    js: "text/javascript",
    mjs: "text/javascript",
    css: "text/css",
    html: "text/html",
    webmanifest: "application/manifest+json",
    json: "application/json",
    wasm: "application/wasm",
    webp: "image/webp",
    png: "image/png",
    jpg: "image/jpeg",
    jpeg: "image/jpeg",
    svg: "image/svg+xml",
    mp3: "audio/mpeg",
    ogg: "audio/ogg",
    wav: "audio/wav",
    woff: "font/woff",
    woff2: "font/woff2",
    ttf: "font/ttf",
    otf: "font/otf",
    bin: "application/octet-stream",
  })[ext] || "application/octet-stream";
}

async function readGroup(key) {
  const opfsPath = "/face-bundles/" + key + ".bin";
  let data;
  try {
    const file = await readOpfsFile(opfsPath);
    data = await file.arrayBuffer();
  } catch {
    const response = await fetch(opfsPath, { redirect: "error" });
    if (!response.ok) throw Error("Face bundle unavailable");
    data = await response.arrayBuffer();
  }
  const size = new DataView(data).getUint32(0);
  const paths = JSON.parse(new TextDecoder().decode(new Uint8Array(data, 4, size)));
  const group = { data, paths, start: 4 + size };
  groups.set(key, group);
  while (groups.size > 1) groups.delete(groups.keys().next().value);
  scheduleIdleClear();
  return group;
}

function drain() {
  while (active < 2 && queue.length) {
    const { key, resolve, reject } = queue.shift();
    active++;
    readGroup(key).then(resolve, reject).finally(() => {
      pending.delete(key);
      active--;
      drain();
    });
  }
}

function load(key) {
  if (groups.has(key)) {
    const g = groups.get(key);
    groups.delete(key);
    groups.set(key, g);
    scheduleIdleClear();
    return Promise.resolve(g);
  }
  if (!pending.has(key)) {
    pending.set(key, new Promise((resolve, reject) => queue.push({ key, resolve, reject })));
    drain();
  }
  return pending.get(key);
}

self.addEventListener("message", event => {
  if (event.data && event.data.type === "claim") {
    self.clients.claim();
  } else if (event.data && event.data.type === "trim") {
    if (!active && !pending.size) groups.clear();
  }
});

async function serveOpfsFirst(request, pathname) {
  try {
    const file = await readOpfsFile(pathname);
    return new Response(file, {
      headers: {
        "Content-Type": mimeFor(pathname),
        "Cache-Control": "private, max-age=31536000, immutable",
      },
    });
  } catch {}
  try {
    const res = await fetch(request);
    if (res.ok) return res;
  } catch {}
  return new Response("Arquivo nao encontrado no pacote importado", { status: 404 });
}

async function serveCacheFirst(request, pathname) {
  try {
    const res = await fetch(request, { cache: "force-cache" });
    if (res.ok) return res;
  } catch {}
  try {
    const file = await readOpfsFile(pathname);
    return new Response(file, {
      headers: {
        "Content-Type": mimeFor(pathname),
        "Cache-Control": "private, max-age=31536000, immutable",
      },
    });
  } catch {}
  return new Response("Arquivo nao encontrado", { status: 404 });
}

async function serveNetworkFirst(request, pathname) {
  try {
    const res = await fetch(request);
    if (res.ok) return res;
  } catch {}
  try {
    const file = await readOpfsFile(pathname);
    return new Response(file, {
      headers: {
        "Content-Type": mimeFor(pathname),
        "Cache-Control": "private, max-age=60",
      },
    });
  } catch {}
  return new Response("Arquivo nao encontrado", { status: 404 });
}

self.addEventListener("fetch", event => {
  const url = new URL(event.request.url);
  if (url.origin !== self.location.origin || event.request.method !== "GET") return;
  const pathname = url.pathname;

  // Never intercept or double-buffer the 20 MB game-package download parts.
  if (pathname.startsWith("/game-package/")) return;

  // Player face bundles: extract from OPFS bundle and let browser cache immutably.
  const hit = /^\/mods\/tribun-atlasi\.2026\/faces\/([a-f0-9]{2})\/(p_[a-f0-9]+\.(webp|png|jpe?g))$/i.exec(pathname);
  if (hit) {
    event.respondWith((async () => {
      const { data, paths, start } = await load(hit[1]);
      if (!Object.hasOwn(paths, hit[2])) return new Response(null, { status: 404 });
      const [at, size] = paths[hit[2]];
      const ext = hit[3].toLowerCase();
      return new Response(data.slice(start + at, start + at + size), {
        headers: {
          "Content-Type": "image/" + (ext === "jpg" ? "jpeg" : ext),
          "Cache-Control": "private, max-age=31536000, immutable",
        },
      });
    })().catch(() => new Response(null, { status: 503 })));
    return;
  }

  // Shell / boot files: network-first (respects ETag/304, no forced cache:reload).
  if (
    pathname === "/" ||
    pathname === "/index.html" ||
    pathname === "/entrada.js" ||
    pathname === "/private-loader.js" ||
    pathname === "/mobile.css" ||
    pathname === "/web.webmanifest" ||
    pathname === "/face-bundles-sw.js"
  ) {
    event.respondWith(serveNetworkFirst(event.request, pathname));
    return;
  }

  // Vite-hashed engine assets: cache-first, fallback to OPFS.
  if (pathname.startsWith("/assets/")) {
    event.respondWith(serveCacheFirst(event.request, pathname));
    return;
  }

  // Mod assets, packs.json, app icons, sounds, backgrounds: OPFS-first (avoids 404 roundtrips).
  event.respondWith(serveOpfsFirst(event.request, pathname));
});
'''

PACKS_LOADER_NEW = r'''// WLF iOS memory v1: streaming packs.json parser + OPFS slim cache.
// Keeps 100% of mods, all 71,996 player faces, and all club/league/trophy logos
// while eliminating the ~23 MB ArrayBuffer + ~46 MB UTF-16 + 70k JSON object boot spike.
const wlfMobile=matchMedia("(pointer: coarse)").matches;
async function wlfOpfsDir(){
  const root=await navigator.storage.getDirectory();
  return await root.getDirectoryHandle("wlf-game",{create:true});
}
async function wlfInstalledVer(){
  try{
    const dir=await wlfOpfsDir();
    const txt=await (await (await dir.getFileHandle(".wlf-import-complete")).getFile()).text();
    if(txt==="1")return null;
    const v=JSON.parse(txt).version;
    return /^[a-f0-9]{64}$/.test(v)?v:null;
  }catch{return null}
}
async function wlfReadSlimCache(ver){
  try{
    const dir=await wlfOpfsDir();
    const meta=JSON.parse(await (await (await dir.getFileHandle(".wlf-packs-meta.json")).getFile()).text());
    if(!meta||meta.version!==ver)return null;
    const slimTxt=await (await (await dir.getFileHandle(".wlf-packs-slim.json")).getFile()).text();
    const facesBuf=await (await (await dir.getFileHandle(".wlf-faces-u32.bin")).getFile()).arrayBuffer();
    const packs=JSON.parse(slimTxt);
    const faceU32=new Uint32Array(facesBuf);
    const worldPacks=packs.filter(e=>e?.pack?.world);
    for(const e of packs){
      if(ver&&worldPacks.length===1&&e===worldPacks[0])e.print=ver;
      if(e?.pack?.manifest?.id==="tribun-atlasi.2026"&&faceU32.length)e.faces=faceU32;
    }
    return packs;
  }catch{return null}
}
async function wlfWriteSlimCache(ver,slimTxt,faceU32){
  try{
    const dir=await wlfOpfsDir();
    const w1=await (await dir.getFileHandle(".wlf-packs-slim.json",{create:true})).createWritable();
    await w1.write(slimTxt);await w1.close();
    const w2=await (await dir.getFileHandle(".wlf-faces-u32.bin",{create:true})).createWritable();
    await w2.write(faceU32);await w2.close();
    const w3=await (await dir.getFileHandle(".wlf-packs-meta.json",{create:true})).createWritable();
    await w3.write(JSON.stringify({version:ver,faces:faceU32.length,v:1}));await w3.close();
  }catch{}
}
async function wlfStreamStripPacks(response,ver){
  const reader=response.body.getReader();
  const decoder=new TextDecoder("utf-8",{fatal:false});
  const faceRx=/\{"kind":"faces","id":"p_([a-f0-9]{8})","path":"faces\/p_\1\.webp"[^}]*\},?/g;
  const parts=[];
  const faces=[];
  let carry="";
  let prevEndedComma=false;
  const flushPiece=(txt)=>{
    if(!txt)return;
    const cleaned=txt.replace(faceRx,(_,hex)=>{faces.push(parseInt(hex,16));return ""});
    if(!cleaned)return;
    let fixed=cleaned;
    if(prevEndedComma&&parts.length&&/^\s*\]/.test(cleaned)){
      parts[parts.length-1]=parts[parts.length-1].slice(0,-1);
    }
    const out=fixed.replace(/,(\s*\])/g,"$1");
    if(out){
      prevEndedComma=out.endsWith(",");
      parts.push(out);
    }
  };
  while(true){
    const {done,value}=await reader.read();
    if(done)break;
    const chunk=carry+decoder.decode(value,{stream:true});
    const lastBrace=chunk.lastIndexOf("{");
    if(lastBrace>=0&&chunk.length-lastBrace<220){
      flushPiece(chunk.slice(0,lastBrace));
      carry=chunk.slice(lastBrace);
    }else{
      flushPiece(chunk);
      carry="";
    }
  }
  const tail=carry+decoder.decode();
  if(tail)flushPiece(tail);
  // Join carefully; handle any comma left right before a closing bracket across boundaries
  let slimTxt=parts.join("").replace(/,(\s*\])/g,"$1");
  parts.length=0;
  const faceU32=new Uint32Array(faces.length);
  for(let i=0;i<faces.length;i++)faceU32[i]=faces[i];
  faces.length=0;
  faceU32.sort();
  if(ver&&faceU32.length){
    await wlfWriteSlimCache(ver,slimTxt,faceU32);
  }
  const packs=JSON.parse(slimTxt);
  slimTxt="";
  const worldPacks=packs.filter(e=>e?.pack?.world);
  for(const e of packs){
    if(ver&&worldPacks.length===1&&e===worldPacks[0])e.print=ver;
    if(e?.pack?.manifest?.id==="tribun-atlasi.2026"&&faceU32.length)e.faces=faceU32;
  }
  return packs;
}
async function wlfLoadPacks(){
  const ver=await wlfInstalledVer();
  if(wlfMobile&&ver){
    const cached=await wlfReadSlimCache(ver);
    if(cached)return cached;
  }
  const r=await fetch("/packs.json");
  if(!r.ok)throw Error("Oficina indisponível");
  if(wlfMobile&&r.body?.getReader){
    try{
      return await wlfStreamStripPacks(r,ver);
    }catch(e){
      console.warn("[wlf-mem] fallback packs:",e);
    }
  }
  const r2=wlfMobile?await fetch("/packs.json"):r;
  if(!r2.ok)throw Error("Oficina indisponível");
  const packs=await r2.json();
  const worldPacks=packs.filter(e=>e?.pack?.world);
  for(const e of packs){
    if(ver&&worldPacks.length===1&&e===worldPacks[0])e.print=ver;
    const p=e?.pack;
    if(!wlfMobile||p?.manifest?.id!=="tribun-atlasi.2026"||!Array.isArray(p.pictures))continue;
    const faces=[],keep=[];
    for(const pic of p.pictures){
      if(pic.kind==="faces"&&/^p_[a-f0-9]{8}$/.test(pic.id)&&pic.path==="faces/"+pic.id+".webp")
        faces.push(parseInt(pic.id.slice(2),16));
      else keep.push(pic);
    }
    if(faces.length){
      const u=new Uint32Array(faces.length);
      for(let i=0;i<faces.length;i++)u[i]=faces[i];
      u.sort();e.faces=u;p.pictures=keep;
    }
  }
  return packs;
}
const packs=await wlfLoadPacks();
globalThis.wlfMods={packs,scanning:false,downloading:[],rescan:async()=>({packs,downloading:[]})};'''


def replace_once(text, old, new, label):
    if new in text:
        print(f"  [skip] {label} already applied")
        return text
    cnt = text.count(old)
    if cnt != 1:
        raise SystemExit(f"ERROR: {label}: expected 1 match, found {cnt}: {old[:80]!r}")
    print(f"  [ok]   {label}")
    return text.replace(old, new, 1)


def read_utf8(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def write_utf8(path, content):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)


def patch_sw(site_dir):
    sw_path = os.path.join(site_dir, "face-bundles-sw.js")
    if not os.path.exists(sw_path):
        raise SystemExit(f"ERROR: missing {sw_path}")
    cur = read_utf8(sw_path)
    if cur == SW_CONTENT:
        print("  [skip] face-bundles-sw.js already optimized")
        return
    write_utf8(sw_path, SW_CONTENT)
    print("  [ok]   face-bundles-sw.js rewritten (OPFS-first + cache-first + immutable faces + 1 bundle cap)")


def patch_entrada(site_dir):
    path = os.path.join(site_dir, "entrada.js")
    text = read_utf8(path)
    marker = "// WLF iOS memory v1: streaming packs.json parser"
    if marker in text:
        print("  [skip] entrada.js packs streamer already applied")
    else:
        start_marker = "// WLF v9 Frente A: packs enxuto no mobile + print p/ cache de validação"
        end_marker = 'globalThis.wlfMods={packs,scanning:false,downloading:[],rescan:async()=>({packs,downloading:[]})};'
        s = text.find(start_marker)
        e = text.find(end_marker, s if s >= 0 else 0)
        if s < 0 or e < 0:
            raise SystemExit(f"ERROR: entrada.js wlfLoadPacks block not found ({s}, {e})")
        text = text[:s] + PACKS_LOADER_NEW + text[e + len(end_marker):]
        print("  [ok]   entrada.js wlfLoadPacks streaming + OPFS slim cache")
    # Also ensure trim message is sent to SW when hidden/pagehide
    trim_hook = 'try{addEventListener("pagehide",()=>navigator.serviceWorker?.controller?.postMessage({type:"trim"}))}catch{}'
    if trim_hook not in text:
        text = text + "\n" + trim_hook + "\n"
        print("  [ok]   entrada.js SW trim hook on pagehide")
    write_utf8(path, text)


def patch_private_loader(site_dir):
    path = os.path.join(site_dir, "private-loader.js")
    if not os.path.exists(path):
        print("  [skip] private-loader.js not found")
        return
    text = read_utf8(path)
    old = '  try { await reg.update(); } catch {}'
    new = (
        '  if (reg.active && navigator.serviceWorker.controller === reg.active) {\n'
        '    setTimeout(() => { reg.update().catch(() => {}); }, 8000);\n'
        '  } else {\n'
        '    try { await reg.update(); } catch {}\n'
        '  }'
    )
    text = replace_once(text, old, new, "private-loader.js defer SW update")
    write_utf8(path, text)


def patch_mobile_artwork(site_dir):
    path = os.path.join(site_dir, "assets", "mobile-artwork.mjs")
    if not os.path.exists(path):
        print("  [skip] mobile-artwork.mjs not found")
        return
    text = read_utf8(path)
    old = "const faceIds = Uint32Array.from(facePack?.faces ?? []);"
    new = "const faceIds = facePack?.faces instanceof Uint32Array ? facePack.faces : Uint32Array.from(facePack?.faces ?? []);"
    text = replace_once(text, old, new, "mobile-artwork.mjs zero-copy Uint32Array faces")
    write_utf8(path, text)


def patch_index_html(site_dir):
    path = os.path.join(site_dir, "index.html")
    if not os.path.exists(path):
        return
    text = read_utf8(path)
    old = '<meta name="apple-mobile-web-app-capable" content="yes">'
    new = (
        '<meta name="apple-mobile-web-app-capable" content="yes">'
        '<meta name="apple-mobile-web-app-title" content="WLF">'
        '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">'
        '<link rel="icon" type="image/png" sizes="32x32" href="/app-icon/favicon-32.png">'
        '<link rel="apple-touch-icon" href="/app-icon/apple-touch-icon.png">'
    )
    if 'rel="apple-touch-icon"' in text:
        print("  [skip] index.html apple-touch-icon already present")
        return
    text = replace_once(text, old, new, "index.html PWA icons and status bar meta")
    write_utf8(path, text)


def patch_stage_3d(site_dir):
    path = os.path.join(site_dir, "assets", "stage-DzRMlpzf.js")
    if not os.path.exists(path):
        print("  [skip] stage-DzRMlpzf.js not found")
        return
    text = read_utf8(path)
    old = "fit(e,t,o){const s=this.layout;s.width=e,s.height=t,s.dpr=o,!(e===this.w&&t===this.h&&o===this.ratio)&&(this.w=e,this.h=t,this.ratio=o,this.renderer.setPixelRatio(o),this.renderer.setSize(e,t,!1))}"
    new = "fit(e,t,o){const _m=globalThis.matchMedia?.(\"(pointer: coarse)\").matches;if(_m&&o>1.25)o=1.25;const s=this.layout;s.width=e,s.height=t,s.dpr=o,!(e===this.w&&t===this.h&&o===this.ratio)&&(this.w=e,this.h=t,this.ratio=o,this.renderer.setPixelRatio(o),this.renderer.setSize(e,t,!1))}"
    text = replace_once(text, old, new, "stage-DzRMlpzf.js cap mobile DPR to 1.25")
    write_utf8(path, text)


def patch_main_bundle(site_dir):
    assets = os.path.join(site_dir, "assets")
    mains = [f for f in os.listdir(assets) if re.match(r"^main-.*\.js$", f)]
    if len(mains) != 1:
        raise SystemExit(f"ERROR: expected 1 main-*.js in {assets}, found {mains}")
    path = os.path.join(assets, mains[0])
    text = read_utf8(path)

    # 1. Pre-allocate Sets & lookup maps for O(1) zero-alloc validation in makeStore/compact
    text = replace_once(
        text,
        "const PStore=makeStore(),CStore=makeStore();",
        "const _PKEYS=new Set([\"version\",\"source\",\"rating\",\"referenceAge\",\"values\",\"components\"]);"
        "const _YSET=new Set(_y),_XDSET=new Set(XD);"
        "const _YIDX=new Map(_y.map((k,i)=>[k,i])),_XDIDX=new Map(XD.map((k,i)=>[k,i]));"
        "const PStore=makeStore(),CStore=makeStore();",
        "main: precompute _PKEYS/_YSET/_XDSET/_YIDX/_XDIDX",
    )

    # 2. Add reserve(minCap) and verify(slot,p) (zero-alloc scalar verification) to makeStore
    text = replace_once(
        text,
        " function eligible(p){if(!p||p.version!==2||p.source!==\"wlf\"||!p.values)return!1;\n"
        "  if(!intLane(p.rating))return!1;\n"
        "  if(p.referenceAge!==void 0&&!(Number.isInteger(p.referenceAge)&&p.referenceAge>=0&&p.referenceAge<=255))return!1;\n"
        "  for(const k of Object.keys(p))\n"
        "   if(![\"version\",\"source\",\"rating\",\"referenceAge\",\"values\",\"components\"].includes(k))return!1;\n"
        "  for(const k of Object.keys(p.values))if(!_y.includes(k)||!intLane(p.values[k]))return!1;\n"
        "  if(p.components)for(const k of Object.keys(p.components))\n"
        "   if(!XD.includes(k)||!intLane(p.components[k]))return!1;\n"
        "  return!0}",
        " function reserve(minCap){if(minCap<=cap)return;let c2=cap;while(c2<minCap)c2*=2;"
        "  const nv=new Uint8Array(c2*24);nv.set(vals);vals=nv;"
        "  const nc=new Uint8Array(c2*9);nc.set(comps);comps=nc;"
        "  const nmv=new Uint32Array(c2);nmv.set(maskV);maskV=nmv;"
        "  const nmc=new Uint16Array(c2);nmc.set(maskC);maskC=nmc;"
        "  const nr=new Uint8Array(c2);nr.set(rating);rating=nr;"
        "  const na=new Uint8Array(c2);na.set(refAge);refAge=na;"
        "  const nah=new Uint8Array(c2);nah.set(refAgeHas);refAgeHas=nah;cap=c2}\n"
        " function eligible(p){if(!p||p.version!==2||p.source!==\"wlf\"||!p.values)return!1;\n"
        "  if(!intLane(p.rating))return!1;\n"
        "  if(p.referenceAge!==void 0&&!(Number.isInteger(p.referenceAge)&&p.referenceAge>=0&&p.referenceAge<=255))return!1;\n"
        "  for(const k in p)if(!_PKEYS.has(k))return!1;\n"
        "  for(const k in p.values)if(!_YSET.has(k)||!intLane(p.values[k]))return!1;\n"
        "  if(p.components)for(const k in p.components)if(!_XDSET.has(k)||!intLane(p.components[k]))return!1;\n"
        "  return!0}\n"
        " function verify(slot,p){if(rating[slot]!==p.rating)return!1;\n"
        "  if((refAgeHas[slot]?refAge[slot]:void 0)!==p.referenceAge)return!1;\n"
        "  for(let j=0;j<_y.length;j++){const v=p.values[_y[j]];\n"
        "   if(((maskV[slot]>>j)&1)!==(v!==void 0?1:0))return!1;\n"
        "   if(v!==void 0&&vals[slot*24+j]!==v)return!1}\n"
        "  for(let j=0;j<XD.length;j++){const v=p.components?.[XD[j]];\n"
        "   if(((maskC[slot]>>j)&1)!==(v!==void 0?1:0))return!1;\n"
        "   if(v!==void 0&&comps[slot*9+j]!==v)return!1}\n"
        "  return!0}",
        "main: makeStore zero-alloc eligible/verify/reserve",
    )

    text = replace_once(
        text,
        " return{eligible,alloc,materialize,\n  release(slot){if(slot>=0&&slot<n)free.push(slot)},",
        " return{eligible,alloc,verify,reserve,materialize,\n  release(slot){if(slot>=0&&slot<n)free.push(slot)},",
        "main: export verify/reserve on store",
    )

    # 3. Zero-alloc direct store fast-path in compact(player) — skips dya Proxy,
    #    markerFor, materialize, sameProfile, and expand for the ~90k out-of-region players!
    text = replace_once(
        text,
        "function compact(player){const p=player?.abilityProfile;\n"
        " if(!p||isRef(p)||p.version!==2||p.source!==\"wlf\"||!p.values)return!1;\n"
        " if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n"
        " if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n"
        " for(const k of Object.keys(p))\n"
        "  if(![\"version\",\"source\",\"rating\",\"referenceAge\",\"values\",\"components\"].includes(k))return!1;\n"
        " for(const k of Object.keys(p.values))\n"
        "  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n"
        " if(p.components)for(const k of Object.keys(p.components))\n"
        "  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n"
        " let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n"
        " if(cat&&(cat.version!==2||cat.source!==\"wlf\"))cat=void 0;\n"
        " const marker=markerFor(player,p,cat);\n"
        " const slim=storeExpensive(player,p,marker);\n"
        " if(slim){ids.set(slim,player.id);player.abilityProfile=slim;return!0}\n"
        " releasePlayer(player.id);\n"
        " const full=expand(player.id,marker,!1);\n"
        " if(!sameProfile(full,p))return!1;\n"
        " ids.set(marker,player.id);\n"
        " player.abilityProfile=marker;\n"
        " return!0}",
        "function compact(player){const p=player?.abilityProfile;\n"
        " if(!p||isRef(p)||p.version!==2||p.source!==\"wlf\"||!p.values)return!1;\n"
        " if(PStore.eligible(p)){\n"
        "  const slot=PStore.alloc(p,playerIdx.get(player.id));\n"
        "  if(slot>=0&&PStore.verify(slot,p)){\n"
        "   saveMemo.delete(slot);\n"
        "   const slim={ref:1,version:2,source:\"wlf\",rating:p.rating};\n"
        "   if(p.referenceAge!==void 0)slim.referenceAge=p.referenceAge;\n"
        "   playerIdx.set(player.id,slot);ids.set(slim,player.id);\n"
        "   player.abilityProfile=slim;return!0}\n"
        "  if(slot>=0&&!playerIdx.has(player.id))PStore.release(slot)}\n"
        " if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n"
        " if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n"
        " for(const k in p)if(!_PKEYS.has(k))return!1;\n"
        " for(const k in p.values)if(!_YSET.has(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n"
        " if(p.components)for(const k in p.components)if(!_XDSET.has(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n"
        " let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n"
        " if(cat&&(cat.version!==2||cat.source!==\"wlf\"))cat=void 0;\n"
        " const marker=markerFor(player,p,cat);\n"
        " const slim=storeExpensive(player,p,marker);\n"
        " if(slim){ids.set(slim,player.id);player.abilityProfile=slim;return!0}\n"
        " releasePlayer(player.id);\n"
        " const full=expand(player.id,marker,!1);\n"
        " if(!sameProfile(full,p))return!1;\n"
        " ids.set(marker,player.id);\n"
        " player.abilityProfile=marker;\n"
        " return!0}",
        "main: compact() zero-alloc PStore fast-path",
    )

    # 4. Pre-reserve PStore on creation (avoids 7 array doublings/copies) and clear caches right after
    text = replace_once(
        text,
        " if(creating){playerIdx.clear();PStore.reset();saveMemo.clear();\n"
        "  compactFailed.clear();deferredCount=0;budget=1e9}",
        " if(creating){playerIdx.clear();PStore.reset();PStore.reserve(96000);saveMemo.clear();\n"
        "  cache=new WeakMap();cachePrev=new WeakMap();cacheCount=0;\n"
        "  compactFailed.clear();deferredCount=0;budget=1e9}",
        "main: sweepInner reserve PStore(96000) and clear caches on creation",
    )

    text = replace_once(
        text,
        " if(!deferred){st.catalogSlimmed=slimCatalog();st.behavioursFreed=freeBehaviours()}\n"
        " lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n"
        " if(deferred)scheduleDeferred(state);",
        " if(!deferred){st.catalogSlimmed=slimCatalog();st.behavioursFreed=freeBehaviours()}\n"
        " if(creating){cache=new WeakMap();cachePrev=new WeakMap();cacheCount=0;saveMemo.clear()}\n"
        " lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n"
        " if(deferred)scheduleDeferred(state);",
        "main: sweepInner drop transient caches right after creation sweep",
    )

    # 5. Cap saveMemo growth across many days/seasons and clear cachePrev on explicit evict
    text = replace_once(
        text,
        "  m=markerFor({id},p,cat);saveMemo.set(slot,m)}",
        "  m=markerFor({id},p,cat);if(saveMemo.size>4000)saveMemo.clear();saveMemo.set(slot,m)}",
        "main: cap saveMemo at 4000 entries",
    )

    text = replace_once(
        text,
        " clearCache(){/* L5: evict de navegacao nao limpa; teto e a rotacao */},",
        " clearCache(){cachePrev=new WeakMap();if(saveMemo.size>2000)saveMemo.clear()},",
        "main: clearCache drops old generation cachePrev and oversized saveMemo",
    )

    # 6. freePacks clears redundant plain abilityProfiles copy even when active catalog is binary
    text = replace_once(
        text,
        "   if(catalogSlimmed&&w.abilityProfiles&&w.abilityProfiles!==cat)\n"
        "    clear(w,\"abilityProfiles\")}",
        "   if(w.abilityProfiles&&w.abilityProfiles!==cat)\n"
        "    clear(w,\"abilityProfiles\")}",
        "main: freePacks releases duplicate plain abilityProfiles copy",
    )

    # 7. Also trim SW face bundle cache whenever evictTransientCaches runs with force=true
    text = replace_once(
        text,
        "__wlfX.crumbEvict(),TBo(),__wlfX.clearCache(),",
        "__wlfX.crumbEvict(),a&&navigator.serviceWorker?.controller?.postMessage?.({type:\"trim\"}),TBo(),__wlfX.clearCache(),",
        "main: evictTransientCaches(true) trims SW face bundle RAM",
    )

    write_utf8(path, text)


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: patch-ios-memory.py <_site directory>")
    site_dir = sys.argv[1]
    print(f"Applying WLF iOS memory v1 patches to {site_dir}")
    patch_sw(site_dir)
    patch_entrada(site_dir)
    patch_private_loader(site_dir)
    patch_mobile_artwork(site_dir)
    patch_index_html(site_dir)
    patch_stage_3d(site_dir)
    patch_main_bundle(site_dir)
    print("Done.")


if __name__ == "__main__":
    main()
