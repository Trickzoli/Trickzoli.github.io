#!/usr/bin/env python3
"""WLF v29 cache/PWA + render FUNCOES (2026-12-29) sobre a v28: ver camada V29 no fim.\n\n--- historico ---\nWLF v22 base.players (2026-12-28) sobre a v21: camada L9 revertivel
(remover ENXUTA_PATCHES_L9 volta a v21). Erro exato no iPhone ao clicar
"Comecar com este clube": undefined is not an object (evaluating
'base.players') em lvn, base=ownWorldFiles.abilityProfiles undefined
(overlay do mod sem a chave / base liberada). Raiz: lvn/cvn assumiam
abilityProfiles presente. L9: fallback exato para o catalogo base
md().abilityProfiles (a) quando ownWorldFiles nao traz a chave — se o
mod nao sobrescreveu, e o mesmo catalogo; modBase so e setado quando
ha diferenca real. Unicos acessos .abilityProfiles do bundle auditados
(lvn, cvn, Pua ja guardado). Atributo exato, mod/save/determinismo
intactos. Nao declarar corrigido sem o iPhone.

--- historico ---
WLF v21 Criacao completa (2026-12-28) sobre a v20: camada L8 revertivel
(remover ENXUTA_PATCHES_L8 volta a v20). Auditoria: na criacao o sweep com
orcamento deixava ~90 mil perfis completos retidos durante state/save/walk
(v14 apagava fora do pais), provavel RangeError/OOM -> toast crash.notice.
L8: sweep do estado fake da criacao (sem currentView) reseta stores da
carreira antiga e compacta tudo antes de state/save, sem deferred em timer
concorrendo; guard base?.players no lvn. Atributo exato, mod/save/
determinismo intactos. Nao declarar corrigido sem o iPhone.

--- historico ---
WLF v20 Criacao (2026-12-28) sobre a v19: camada L7 revertivel
(remover ENXUTA_PATCHES_L7 da soma volta a v19). Patrick clicou
"Comecar com este clube" e recebeu toast crash.notice. L7: sweep/load da
enxuta nunca derrubam o jogo (excecao vira breadcrumb + criacao segue com
perfil cheio); sweep com orcamento padrao 4000 (pico sincrono menor na criacao);
fatias deferred 2000/900ms; toast de erro mostra a mensagem real e o
banner do breadcrumb mostra o ultimo erro registrado. Mod/save/
determinismo/atributo exato intactos. Nao declarar corrigido sem o iPhone.

--- historico ---
WLF v19 Nova carreira (2026-12-28) sobre a v18: camada L6 revertivel
(remover ENXUTA_PATCHES_L6 da soma volta a v18). Causa: slimCatalog/
freeBehaviours (v16) setavam __wlfWorldFreed, flag que setView/beginSetup
usam p/ reload antes do NEW_GAME; como rodam no boot atras do menu, clicar
Nova carreira caia em flushSave+reload em loop e o setup nunca abria.
L6: catalogo/behaviours setam __wlfCatalogFreed (criacao usa catEntry/
attachBehaviour, atributo exato); behaviour so recria em tier/keep no
sweep/load (nao 107k por varredura); compact/store que falha nao re-tenta
toda fatia; fatias deferred pausam em MAIN_MENU/NEW_GAME e caem p/
4000/600ms. Mod/save/determinismo intactos. Nao declarar corrigido sem
o iPhone do Patrick.

--- historico ---
WLF v17 fechamento rapido (2026-12-28) sobre a v16: camada L5 revertivel
(remover ENXUTA_PATCHES_L5 da soma no fim volta a v16; L5 pressupoe L1-L4).
Auditoria fechamento-rapido/auditoria.md: residente v16 menor, mas pico no
boot + churn piores. L5: (A) aRe usa Dwe({...e,abilityProfile:__p},e) e
restaura hit do WeakMap Jwe; (B) cache de expandidos em duas geracoes
(rotaciona em 8192, sem wipe) e clearCache de navegacao/evict so rotaciona,
sem limpar; (C) tla (cache de exibicao sem teto) limpo no evict;
(D) saveMarker memoizado por slot (invalida em alloc/release/load);
(E) compactacao/store no load e no sweep com orcamento de 12000 e resto em
fatias de 8000 via setTimeout (atributo/save exatos iguais; slimCatalog/
freeBehaviours so na ultima fatia; plainPlayers sem Object.keys completo e
sem rechecar catalogo binario a cada sweep); (G) breadcrumb leve
localStorage wlf:crumb:v1 (tela/acao/dia/temporada/contadores, banner ao
reabrir se fechou sem sair limpo). Mod intacto, save formato v15/v16,
determinismo inalterado (hooks so leem estado). Instalacao de packs nao
tocada nesta versao. Nao declarar corrigido sem o iPhone do Patrick.

--- historico ---
WLF v16 enxuta store (2026-12-28) sobre a v15: store tipado onde ganha.

Prova de teto (harness V8, ver enxuta-2026-12-28.md secao v16): o marcador
delta da v15 custa ~3,8 MB/107k incremental e ja e o minimo save-safe; o
catalogo real do mod ja e binario tipado (mobile-profiles.mjs), entao
duplicar valores fora da regiao em store+Map custa mais que o marcador.
Camada nova ENXUTA_PATCHES_L4 (revertivel removendo a soma no fim do
arquivo; helper v16 substitui o v15 na L1): (1) marcador caro (full:1
sem-catalogo/newgen ou delta >=8 chaves, lanes inteiras) vira store
tipado + marcador slim, save injeta marcador v15 exato no savePreps;
(2) catalogo abilityProfiles plain (sem binario) vira store tipado +
entrada slim com slot (dya/fb materializam); (3) catalogo behaviours
plain liberado apos anexar a todos, com reload antes de nova
carreira/aplicar mod (precedente world.players v13). Float nao entra no
store (fica marcador v15). Save continua ref:1/full:1 formato v15.
Rollback: remover L4 volta ao comportamento v15 exceto helper (store
inerte sem savePreps/dya); voltar ao arquivo v15 reverte tudo e expande
os marcadores gravados. Nao declarar corrigido sem o iPhone do Patrick.

--- historico ---
WLF v15 enxuta (2026-12-28) sobre a v14: atributo preguicoso = atributo real.

Camadas novas (cada uma revertivel removendo a lista da soma; ordem de
reversao L3 -> L2 -> L1):
- ENXUTA_PATCHES_L1: helper __wlfX + fechamento dos funis leitores
  (fb/aRe/m0/S_/ZSe/h_/fJ/Bke/m4a/$Qe/evict). No-op sem compactar ninguem.
- ENXUTA_PATCHES_L2: compactacao exata fora do pais no lugar do delete HOME
  (criacao, opt-in, setWorldDetailMode, load sem pico) usando o marcador
  ref:1 que o proprio jogo ja le (delta contra o catalogo; valores
  completos full:1 p/ sem-catalogo, com patch em J_n). behaviour nunca e
  apagado; save ja cortado migra p/ ref + behaviour do catalogo.
- ENXUTA_PATCHES_L3: tier por regiao (continente completo; Europa pais +
  top-5), re-tier no evict ao trocar de pais, shortlist promove.

Rollback: remover L3 volta ao tier pais; remover L2+L3 volta ao
comportamento v14 (delete HOME); remover tudo = arquivo v14. Save gravado
com marcador ref expande em qualquer build atual via J_n, exceto ref
completo (full:1, sem catalogo), que so esta versao le: antes de reverter
L2, abrir e salvar no desktop (expande tudo) ou aceitar perder o perfil
desses jogadores. Nao declarar corrigido sem o iPhone do Patrick.

--- historico ---
WLF v14 = v13 + dias/elenco/taticas (camadas revertiveis).

v14 acrescenta: (1) PERF_PATCHES_DIAS (COPAS+RODADA+EVICT; sem a
L4 INBOX opcional) — compacta fixtures jogadas nos caminhos que
nao compactavam e evict ao virar o dia, contra o fechamento apos
uns dias avancando a data; (2) CSS do Elenco (rolagem/altura em
paisagem baixa) anexado ao MOBILE_CSS; (3) TATICAS_PATCHES_MAIN +
TATICAS_CSS — lista de substitutos e Melhor XI/XI jovem no
campinho ampliado, mesmos handlers da parte detalhada. Mod,
resultado de partida e formato de save inalterados. Detalhes:
wlf-calibracao/v14-2026-12-28.md. O restante descreve v13/v12/v11.

WLF v13 = v12 + desempenho/estabilidade (PERF_PATCHES_*).

v13 acrescenta, depois das camadas de engine, quatro camadas
revertiveis separadamente: (L1) modo leve 3D — so imagem por
padrao em paisagem touch baixa, botao Abrir 3D na tela do
estadio, sem pre-carga 3D no boot; (L2) caches/memoria —
indice de faces sob demanda, v_ 40->16, audio com teto por
bytes, caches no evict, evict ao sair do perfil; (L3) liberar
world.players duplicado apos abrir a carreira (reload antes
de nova carreira/aplicar/alternar mod); (L4) recorder a 15Hz
e fatia do scheduler 7->4ms no mobile. Mod carrega sempre;
resultado de partida e formato de save inalterados.
Detalhes/provas: wlf-calibracao/desempenho/v13/RELATORIO-V13.md.
O restante deste docstring descreve a v12/v11, mantidas intactas.

WLF v12 = v11 (memoria iOS) + camadas de engine do motor rapido.

v12 acrescenta ao MAIN_PATCHES, depois dos patches mobile v11, o
ENGINE_PATCHES: (1) recalibracao v2, (2) equilibrio tatico,
(3) superioridade numerica na saida x frente de pressao (rapido) e
(4) leitura de superioridade local/homem livre (completo). Cada camada
e uma lista separada (ENGINE_PATCHES_*) e pode ser revertida
retirando-a da soma ENGINE_PATCHES. Detalhes e provas:
wlf-calibracao/implementacao/RELATORIO.md. O restante deste docstring
descreve a v11, mantida intacta.

WLF iOS v11: otimizacao profunda de memoria (jetsam).

Substituto direto do tools/patch-ios-save.py v8 (mesma chamada no deploy:
patch-ios-save.py <main.js> <entrada.js>; mobile.css derivado do
diretorio do entrada.js). Idempotente; upgrade v8->v9 e original->v9
produzem os mesmos bytes. Sem mudar formato de save.

MOD CARREGA SEMPRE (regra do Patrick): fotos de jogadores e
escudos/fotos de times continuam iguais e rapidos. Nada desliga, adia
ou esvazia packs/mods; so some copia duplicada retida.

Frente A (packs/mundo): faces p_* viram indice Uint32 no entrada,
print sha256 ativa cache de validacao, libera base substituida pelo
overlay, preview sem cache no mobile, T2o sem Map de faces, evict
libera playerHistory.
Frente B (crescimento): sem preload idle de chunks pesados no mobile,
sem ensaio de dia/pre-aquecimento de kits, watchdog de evict, tetos
duros de caches/imagens/retratos/dataURLs, audio com teto, saveWorker
recicla apos 1 op.
Frente C (picos/corte maior): novas carreiras mobile nascem HOME e
sem abilityProfile/behaviour fora do pais (catalogo sob demanda,
escala preservada); carreira existente intacta, corte nela so opt-in
via Configuracoes > detalhe do mundo. Animacoes decorativas off.
Mantem v1-v8. Detalhes: fix-v9/README.md.
"""
import os
import sys


MAIN_PATCHES = [[["let r=0;for(const i of e){const s=n.encodeInto(i,o.subarray(r));"], "let r=0;for(let k=0;k<e.length;k++){const i=e[k];e[k]=null;const s=n.encodeInto(i,o.subarray(r));", 1], [["c9n={chars:(bT()?2:16)*1024*1024}"], "c9n={chars:(bT()?.25:16)*1024*1024}", 1], [["this.markInPlay(),await i?.onStage?.(\"saving\"),this.saveGame(),await this.flushSave(),!0", "this.markInPlay(),bT()&&(this.evictTransientCaches(!0),await new Promise(r=>setTimeout(r,300))),await i?.onStage?.(\"saving\"),this.saveGame(),await this.flushSave(),!0"], "this.markInPlay(),bT()&&(this.evictTransientCaches(!0),this.savesSinceBackup=0,await new Promise(r=>setTimeout(r,600))),await i?.onStage?.(\"saving\"),bT()&&this.holdSavesForMoment(!0),this.saveGame(),bT()?setTimeout(()=>this.evictTransientCaches(!0),40000):await this.flushSave(),!0", 1], [["Poe=1200,GOn=5e3,WOn=5,b6e=8e3,UOn=3e4,fj=4500"], "Poe=bT()?4e3:1200,GOn=5e3,WOn=5,b6e=bT()?3e4:8e3,UOn=bT()?6e4:3e4,fj=bT()?12e3:4500", 1], [["const yra=\"held\",gra=\"slicing\",TL=15;"], "const yra=\"held\",gra=\"slicing\",TL=bT()?60:15;", 1], [["static saveAfterStep(){this===hl&&(this.evictTransientCaches(!1),!(!this.saveDirty||this.saveTimer===null||this.slicing||this.pageGoing)&&(this.liveOn&&!this.liveStill||this.flushSave(!1)))}"], "static saveAfterStep(){this===hl&&(this.evictTransientCaches(!1),!(!this.saveDirty||this.saveTimer===null||this.slicing||this.pageGoing)&&(bT()&&!this.liveOn||this.liveOn&&!this.liveStill||this.flushSave(!1)))}", 1], [["!this.pageGoing&&(!o||this.bookDue||o.season!==this.state.seasonYear)&&this.evictTransientCaches(!1)"], "!this.pageGoing&&(bT()||!o||this.bookDue||o.season!==this.state.seasonYear)&&this.evictTransientCaches(!1)", 1], [["const ACe=2e7,D9n=8,", "const ACe=bT()?4e6:2e7,D9n=bT()?3:8,"], "const ACe=bT()?1e6:2e7,D9n=bT()?1:8,", 1], [["function GX(){const e=\"(min-width: 768px)\""], "function GX(){const e=\"(min-width: 768px) and (min-height: 561px), (min-width: 768px) and (pointer: fine)\"", 1], [["function m5o(){const e=\"(max-width: 767px)\""], "function m5o(){const e=\"(max-width: 767px), (max-height: 560px) and (pointer: coarse)\"", 1], [["const de=window.matchMedia(`(min-width: ${Y}px)`),Se=()=>{ae(de.matches)"], "const de=window.matchMedia(\"(min-width: 768px) and (min-height: 561px), (min-width: 768px) and (pointer: fine)\"),Se=()=>{ae(de.matches)", 1], [["[oe,ae]=J.useState(()=>typeof window<\"u\"&&window.innerWidth>=Y)"], "[oe,ae]=J.useState(()=>typeof window<\"u\"&&window.matchMedia(\"(min-width: 768px) and (min-height: 561px), (min-width: 768px) and (pointer: fine)\").matches)", 1], [["window.matchMedia(\"(max-width: 767px)\")"], "window.matchMedia(\"(max-width: 767px), (max-height: 560px) and (pointer: coarse)\")", 1], [["e>=2300&&a>=1280?\"xl\":e>=2e3&&a>=1100?\"lg\":\"md\""], "e>=2300&&a>=1280?\"xl\":e>=2e3&&a>=1100?\"lg\":a<=560&&typeof window<\"u\"&&window.matchMedia(\"(pointer: coarse)\").matches?\"sm\":\"md\"", 1], [["static saveWhenResting(a=0){"], "static autosaveDays(){try{const a=localStorage.getItem(\"wlf.settings.autosaveDays\");return[\"0\",\"5\",\"7\",\"14\",\"30\"].includes(a)?+a:7}catch{return 7}}static autosaveDue(){if(!bT()||!this.state||this.placeholder)return!0;const a=this.autosaveDays();if(!a)return!1;try{const t=localStorage.getItem(\"wlf.autosave.last\"),o=t?JSON.parse(t):null;if(!o||o.seed!==this.state.careerSeed||!/^\\d{4}-\\d{2}-\\d{2}$/.test(o.date||\"\"))return!0;const n=De(o.date,this.currentDate());return!(n>=0&&n<a)}catch{return!0}}static noteAutosave(a,t){try{const o=t?.split(\"|\")[4];o&&a&&/^\\d{4}-\\d{2}-\\d{2}$/.test(o)&&localStorage.setItem(\"wlf.autosave.last\",JSON.stringify({seed:a.careerSeed,date:o}))}catch{}try{window.dispatchEvent(new CustomEvent(\"wlf:save\",{detail:{phase:\"saved\"}}))}catch{}}static saveWhenResting(a=0){", 1], [["this.flushSave(!1)}static flushSave(a=!0){"], "this.autosaveDue()?this.flushSave(!1):void 0}static flushSave(a=!0){", 1], [["if(!this.textsForced&&a&&this.kept.has(a)&&(t===void 0||performance.now()-t<=UOn))"], "if(!this.textsForced&&a&&this.kept.has(a)&&(!this.autosaveDue()||t===void 0||performance.now()-t<=UOn))", 1], [["u&&this.savedStamp.set(u,f)"], "u&&(this.savedStamp.set(u,f),this.noteAutosave(u,f))", 1], [["else if(this.saveDirty&&!this.startHold()){this.saveDirty=!1;const t=this.textAsked(a);this.pendingSave=this.pendingSave.catch(()=>{}).then(()=>this.writeActive(a,t)).finally(t)}"], "else if(this.saveDirty&&!this.startHold()){this.saveDirty=!1;const t=this.textAsked(a);try{window.dispatchEvent(new CustomEvent(\"wlf:save\",{detail:{phase:\"start\",forced:!!a}}))}catch{}this.pendingSave=this.pendingSave.catch(()=>{}).then(()=>this.writeActive(a,t)).finally(()=>{t();try{window.dispatchEvent(new CustomEvent(\"wlf:save\",{detail:{phase:\"end\",forced:!!a}}))}catch{}})}", 1], [["globalThis.wlfSaveDrain=()=>this.pendingSave.catch(()=>{})}"], "globalThis.wlfSaveDrain=()=>this.pendingSave.catch(()=>{}),window.addEventListener(\"wlf:autosave-config\",()=>{this.saveDirty&&this.autosaveDue()&&this.saveTimer===null&&!this.liveScreenHeld&&(this.saveTimer=setTimeout(()=>this.saveWhenResting(),Poe))})}", 1], [["if(t-this.lastPressureEvictAt<3e4)return!1", "if(t-this.lastPressureEvictAt<(bT()?3e3:3e4))return!1"], "if(t-this.lastPressureEvictAt<(bT()?8e3:3e4))return!1", 1], [["this.meansKept=null,this.previews.clear()", "this.meansKept=null,this.mediaKept=null,this.watchedCache=null,this.liveRivalsCache=null,this.liveTableCache=null,this.leagueClubsKept.delete(this.state?.teams),this.previews.clear()"], "this.meansKept=null,this.mediaKept=null,this.watchedCache=null,this.liveRivalsCache=null,this.liveTableCache=null,this.previews.clear()", 1], [["static setView(a){if(this.state){", "static setView(a){if(this.state){bT()&&(/^(OFFICE|STADIUM_FINANCE|TRANSFERS|DATA_ROOM)$/.test(a)?this.evictTransientCaches(!0):setTimeout(()=>this.evictTransientCaches(Date.now()-this.lastPressureEvictAt>2e4),350));"], "static setView(a){if(this.state){bT()&&setTimeout(()=>this.evictTransientCaches(!1),350);", 1], [["this.tableCache.size>400&&this.tableCache.clear()", "this.tableCache.size>(bT()?24:400)&&this.tableCache.clear()"], "this.tableCache.size>(bT()?80:400)&&this.tableCache.clear()", 1], [["const MGn=64,b_e=140", "const MGn=bT()?4:64,b_e=bT()?12:140"], "const MGn=bT()?8:64,b_e=bT()?24:140", 1], [["const y0a=560,g0a=315,tar=2e4,b0a=15e3"], "const y0a=560,g0a=315,tar=bT()?3e3:2e4,b0a=15e3", 1], [["Math.min(window.devicePixelRatio||1,1.5)"], "Math.min(window.devicePixelRatio||1,bT()?1:1.5)", 4], [["Gj={quality:\"high\",roof:\"solid\",fps:\"auto\"}"], "Gj={quality:bT()?\"low\":\"high\",roof:\"solid\",fps:\"auto\"}", 1], [["high:{dprCap:4,frameMs:1e3/60,groundScreens:1e3}"], "high:{dprCap:bT()?1:4,frameMs:1e3/60,groundScreens:bT()?1.5:1e3}", 1], [["Ue=async()=>{try{const[{Stage:$a}"], "Ue=async()=>{try{bT()&&(fe.evictTransientCaches(!0),await new Promise(r=>setTimeout(r,250)));const[{Stage:$a}", 1], [["static setEnabledMods(a){this.enabledMods=[...new Set(a)],this.modWorldFilesGen++,this.modWorldFilesRead=null,this.modsChanged(),this.state?.currentView===\"NEW_GAME\"&&this.ensureModWorldFiles(),Xf(S6e,this.enabledMods).catch(t=>console.warn(\"Mods setting not kept:\",t))}"], "static setEnabledMods(a){const wlfOld=JSON.stringify(this.enabledMods);this.enabledMods=[...new Set(a)];this.modWorldFilesGen++;this.modWorldFilesRead=null;this.modsChanged();this.state?.currentView===\"NEW_GAME\"&&this.ensureModWorldFiles();const wlfSaved=Xf(S6e,this.enabledMods).catch(t=>console.warn(\"Mods setting not kept:\",t));globalThis.__wlfV9BaseFreed&&wlfOld!==JSON.stringify(this.enabledMods)&&wlfSaved.then(()=>location.reload())}", 1], [["return Yta(l.teams,c),t||this.previews.set(a,l),l}"], "return Yta(l.teams,c),(t||bT())||this.previews.set(a,l),l}", 1], [["oje(g.length?overlayWorld(i,g):i,g.map(([b])=>b)),g.length||(this.ownWorldFiles=null),Mge(),Bge(!0),jta(),this.modsWorked=null,this.modChecks=null,"], "oje(g.length?overlayWorld(i,g):i,g.map(([b])=>b)),g.length||(this.ownWorldFiles=null),bT()&&g.length&&(globalThis.__wlfV9BaseFreed=1,(()=>{const wlfBase=L_o();if(wlfBase)for(const[b]of g)b!==\"squads\"&&b!==\"classicSquads\"&&Object.defineProperty(wlfBase,b,{configurable:!0,writable:!0,value:void 0})})()),Mge(),Bge(!0),jta(),this.modsWorked=null,this.modChecks=null,", 1], [["function T2o(e){r1a+=1;for(const n of Object.values(t7e))n.clear();let a=\"\",o=!1;for(let n=0;n<e.length;n++){const{mod:r,picture:i}=e[n],s=t7e[i.kind];if(!s||(r!==a&&(a=r,o=E2o.test(r)),!o))continue;"], "function T2o(e){r1a+=1;for(const n of Object.values(t7e))n.clear();let a=\"\",o=!1;for(let n=0;n<e.length;n++){const{mod:r,picture:i}=e[n],s=t7e[i.kind];if(!s||bT()&&i.kind===\"faces\"&&/^p_[a-f0-9]{8}$/.test(i.id)||(r!==a&&(a=r,o=E2o.test(r)),!o))continue;", 1], [["JYo(),TBo(),Fte(),gte(),Mge(),Bge(!1),WQo(),F2n(),xna(),V0e(),this.tableCache.clear()"], "bT()&&(Jk=null),JYo(),TBo(),Fte(),gte(),Mge(),Bge(!1),WQo(),F2n(),xna(),V0e(),this.tableCache.clear()", 1], [["if(t-this.lastPressureEvictAt<(bT()?8e3:3e4))return!1"], "if(t-this.lastPressureEvictAt<(bT()?3e3:3e4))return!1", 1], [["this.meansKept=null,this.mediaKept=null,this.watchedCache=null,this.liveRivalsCache=null,this.liveTableCache=null,this.previews.clear()"], "this.meansKept=null,this.mediaKept=null,this.watchedCache=null,this.liveRivalsCache=null,this.liveTableCache=null,this.leagueClubsKept.delete(this.state?.teams),this.previews.clear()", 1], [["static setView(a){if(this.state){bT()&&setTimeout(()=>this.evictTransientCaches(!1),350);"], "static setView(a){if(this.state){bT()&&(/^(OFFICE|STADIUM_FINANCE|TRANSFERS|DATA_ROOM)$/.test(a)?this.evictTransientCaches(!0):setTimeout(()=>this.evictTransientCaches(Date.now()-this.lastPressureEvictAt>2e4),350));", 1], [["this.tableCache.size>(bT()?80:400)&&this.tableCache.clear()"], "this.tableCache.size>(bT()?24:400)&&this.tableCache.clear()", 1], [["const MGn=bT()?8:64,b_e=bT()?24:140"], "const MGn=bT()?4:64,b_e=bT()?12:140", 1], [["lLn=160,v_=new Map"], "lLn=bT()?40:160,v_=new Map", 1], [["const VUn=48,jp=new Map"], "const VUn=bT()?16:48,jp=new Map", 1], [["const gJn=40,e_=new Map"], "const gJn=bT()?12:40,e_=new Map", 1], [["Ier=80,Fg=new Map"], "Ier=bT()?24:80,Fg=new Map", 1], [["const gre=1.5,Bar=16,g7=new Map"], "const gre=bT()?1:1.5,Bar=bT()?6:16,g7=new Map", 1], [["Gtr=24,zp=new Map"], "Gtr=bT()?8:24,zp=new Map", 1], [["zMa=()=>Math.min(3,window.devicePixelRatio||1)"], "zMa=()=>Math.min(bT()?1.5:3,window.devicePixelRatio||1)", 1], [["Y0a=FSe()<=4?[aDa,eDa,nDa,oDa,tDa]:[aDa,tDa,eDa,oDa,nDa,rDa,iDa]"], "Y0a=bT()?[aDa,eDa]:FSe()<=4?[aDa,eDa,nDa,oDa,tDa]:[aDa,tDa,eDa,oDa,nDa,rDa,iDa]", 1], [["function wRa(e,a){if(!e||Psa.has(e))return!0;"], "function wRa(e,a){if(bT())return!0;if(!e||Psa.has(e))return!0;", 1], [["function Htr(e){const a=fe.nextUserMatch()"], "function Htr(e){if(bT())return;const a=fe.nextUserMatch()", 1], [["const ACe=bT()?1e6:2e7,D9n=bT()?1:8,P9n=2500,B9n=500,"], "const ACe=bT()?1e6:2e7,D9n=bT()?1:8,P9n=2500,B9n=bT()?150:500,", 1], [["load(a){const t=this.context();if(!t)return Promise.resolve(null);let o=this.cache.get(a);return o||(o=fetch(a)"], "load(a){const t=this.context();if(!t)return Promise.resolve(null);let o=this.cache.get(a);if(!o&&bT())for(;this.decoded.size>=8;){const n=this.decoded.keys().next().value;if(n===void 0)break;this.decoded.delete(n),this.cache.delete(n)}return o||(o=fetch(a)", 1], [[".then(n=>(n&&this.decoded.set(a,n),n))"], ".then(n=>{if(n){this.decoded.set(a,n);const cap=bT()?16:256;while(this.decoded.size>cap){const k=this.decoded.keys().next().value;if(k===a)break;this.decoded.delete(k),this.cache.delete(k)}}return n})", 1], [["is=e=>e?.abilityProfile?.version===2"], "is=(()=>{let c=!1;return e=>e?.abilityProfile?.version===2||bT()&&(c||(c=(()=>{try{return!!AA()}catch{return!1}})()))})()", 1], [["const t=a?.sourceProfile===!1?void 0:fb(e.abilityProfile)"], "const t=a?.sourceProfile===!1?void 0:fb(e.abilityProfile)??(bT()?(()=>{try{const c=fb(dya(e.id)?.abilityProfile);c&&c.referenceAge===void 0&&(c.referenceAge=e.age);return c}catch{return}})():void 0)", 1], [["function S_(e,a,t=0){const o=e.abilityProfile,n=o?.components?.[a];"], "function S_(e,a,t=0){const o=e.abilityProfile??(bT()?(()=>{try{return dya(e.id)?.abilityProfile}catch{return}})():void 0),n=o?.components?.[a];", 1], [["yield;this.state={manager:H,"], "yield;if(bT()&&T?.national?.country&&(()=>{try{return AA()}catch{return!1}})()){const _l=new Set(k.filter(ae=>ae.national?.country===T.national.country).map(ae=>ae.id));for(const ae of u)if(ae.id!==a&&!_l.has(ae.leagueId))for(const ce of y[ae.id]||[])delete ce.abilityProfile,delete ce.behaviour;for(const ce of g)delete ce.abilityProfile,delete ce.behaviour}this.state={manager:H,", 1], [["finalizedRounds:[],transactions:[],transactionSequence:0,"], "...bT()&&T?.national?.country?{detailLeagues:k.filter(ae=>ae.national?.country===T.national.country).map(ae=>ae.id)}:{},finalizedRounds:[],transactions:[],transactionSequence:0,", 1], [["static trimBackgroundYouthProfiles(a){const t=this.detailSet();if(!t)return;const o=U5(a);"], "static trimBackgroundYouthProfiles(a){const t=this.detailSet();if(!t)return;const o=U5(a);if(bT()&&(()=>{try{return AA()}catch{return!1}})()){for(const r of a.teams)if(!t.has(r.leagueId)&&!bo(a,r.id))for(const p of a.playersMap[r.id]||[])delete p.abilityProfile,delete p.behaviour;for(const p of a.freeAgents||[])delete p.abilityProfile,delete p.behaviour}", 1], [["function bT(){if(globalThis.matchMedia?.(\"(pointer: coarse)\").matches)return true;if(t$!==null)return t$<=8.5;const a=(typeof navigator<\"u\"?navigator:void 0)?.deviceMemory;return!!(typeof a==\"number\"&&Number.isFinite(a)&&a>0&&a<8)}\n;globalThis.__wlfYield=ms=>new Promise(r=>setTimeout(r,ms));\nglobalThis.__wlfProg=(()=>{let el=null,timer=0;\nconst steps=[\"Liberando memória\",\"Carregando o 3D\",\"Construindo o estádio\",\"Pronto\"];\nreturn(step,label,title)=>{try{\nif(!step){el?.remove();el=null;globalThis.__wlfProgOn=!1;clearTimeout(timer);\ndocument.documentElement.classList.remove(\"wlf-stadium-live\");return}\nif(!el){el=document.createElement(\"div\");el.className=\"wlf-stadload\";\nel.setAttribute(\"role\",\"status\");el.setAttribute(\"aria-live\",\"polite\");\nel.style.cssText=\"position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:9999;pointer-events:none;background:rgba(8,14,24,.92);color:#fff;border:1px solid rgba(255,255,255,.18);border-radius:14px;padding:10px 14px;font:600 13px/1.35 system-ui,sans-serif;min-width:min(320px,86vw);box-shadow:0 10px 30px rgba(0,0,0,.45)\";\ndocument.body.appendChild(el);\ndocument.documentElement.classList.add(\"wlf-stadium-live\")}\nglobalThis.__wlfProgOn=!0;clearTimeout(timer);\ntimer=setTimeout(()=>{el?.remove();el=null;globalThis.__wlfProgOn=!1;\ndocument.documentElement.classList.remove(\"wlf-stadium-live\")},45000);\nel.innerHTML=\"\";const t=document.createElement(\"div\");\nt.textContent=title||\"Preparando o estádio…\";\nconst s=document.createElement(\"div\");\ns.style.cssText=\"opacity:.82;font-weight:500;margin-top:2px\";\ns.textContent=\"Etapa \"+step+\" de 4 — \"+(label||steps[step-1]||\"\");\nconst bar=document.createElement(\"div\");\nbar.style.cssText=\"height:5px;border-radius:99px;background:rgba(255,255,255,.18);margin-top:8px;overflow:hidden\";\nconst fill=document.createElement(\"div\");\nfill.style.cssText=\"height:100%;width:\"+(step*25)+\"%;background:#7dd3fc;border-radius:99px;transition:width .35s\";\nbar.appendChild(fill);el.append(t,s,bar)}catch{}}})();\n(()=>{try{\nif(!bT()||typeof Worker>\"u\"||globalThis.__wlfWorkerGate)return;\nglobalThis.__wlfWorkerGate=1;const Native=Worker;\nconst heavy=/\\/(?:ground|crowd|light|flagMotion)Worker-[^/]+\\.js/;\nconst queue=[];let busy=!1;\nconst release=()=>{busy=!1;setTimeout(pump,120)};\nfunction pump(){if(busy)return;const i=queue.findIndex(j=>!j._dead);\nif(i<0)return;busy=!0;queue.splice(i,1)[0]._start()}\nclass Gated{\nconstructor(url,opts){this._url=String(url?.href??url);this._opts=opts;\nthis._real=null;this._dead=!1;this._msgs=[];this._slot=!1;this._timer=0;\nthis._listeners={message:[],error:[],messageerror:[]};this._on={};\nif(!heavy.test(this._url))return new Native(url,opts);\nqueue.push(this);pump()}\n_start(){if(this._dead){release();return}\nthis._slot=!0;this._timer=setTimeout(()=>this._done(),1800);\ntry{this._real=new Native(this._url,this._opts)}\ncatch(e){this._done();setTimeout(()=>this._emit(\"error\",e),0);return}\nconst r=this._real;\nfor(const t of[\"message\",\"error\",\"messageerror\"])\nr.addEventListener(t,e=>{this._done();this._emit(t,e)});\nfor(const m of this._msgs)try{r.postMessage(m[0],m[1])}catch{}\nthis._msgs=[]}\n_done(){if(this._slot){this._slot=!1;clearTimeout(this._timer);release()}}\n_emit(t,e){const h=this._on[t];if(h)try{h.call(this,e)}catch{}\nfor(const f of[...(this._listeners[t]||[])])try{f.call(this,e)}catch{}}\npostMessage(m,tr){if(this._dead)return;\nthis._real?this._real.postMessage(m,tr):this._msgs.push([m,tr])}\naddEventListener(t,f){this._listeners[t]?this._listeners[t].push(f)\n:this._real?.addEventListener(t,f)}\nremoveEventListener(t,f){const a=this._listeners[t];\nif(a){const i=a.indexOf(f);i>=0&&a.splice(i,1)}}\nterminate(){this._dead=!0;this._msgs=[];\nconst i=queue.indexOf(this);i>=0&&queue.splice(i,1);\nthis._done();try{this._real?.terminate()}catch{}this._real=null}\ndispatchEvent(e){return this._real?this._real.dispatchEvent(e):!0}}\nfor(const t of[\"message\",\"error\",\"messageerror\"])\nObject.defineProperty(Gated.prototype,\"on\"+t,\n{get(){return this._on[t]??null},set(f){this._on[t]=f}});\nglobalThis.Worker=Gated}catch{}})();\n", "function bT(){if(globalThis.matchMedia?.(\"(pointer: coarse)\").matches)return true;if(t$!==null)return t$<=8.5;const a=(typeof navigator<\"u\"?navigator:void 0)?.deviceMemory;return!!(typeof a==\"number\"&&Number.isFinite(a)&&a>0&&a<8)}"], "function bT(){if(globalThis.matchMedia?.(\"(pointer: coarse)\").matches)return true;if(t$!==null)return t$<=8.5;const a=(typeof navigator<\"u\"?navigator:void 0)?.deviceMemory;return!!(typeof a==\"number\"&&Number.isFinite(a)&&a>0&&a<8)}\n;globalThis.__wlfYield=ms=>new Promise(r=>setTimeout(r,ms));\nglobalThis.__wlfRace=(p,ms,fallback)=>Promise.race([Promise.resolve(p),\nnew Promise(r=>setTimeout(()=>r(fallback),ms))]);\nglobalThis.__wlfProg=(()=>{let el=null,timer=0;\nconst steps=[\"Liberando memória\",\"Carregando o 3D\",\"Construindo o estádio\",\"Pronto\"];\nreturn(step,label,title)=>{try{\nif(!step){el?.remove();el=null;globalThis.__wlfProgOn=!1;clearTimeout(timer);\ndocument.documentElement.classList.remove(\"wlf-stadium-live\");return}\nif(!el){el=document.createElement(\"div\");el.className=\"wlf-stadload\";\nel.setAttribute(\"role\",\"status\");el.setAttribute(\"aria-live\",\"polite\");\nel.style.cssText=\"position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:9999;pointer-events:none;background:rgba(8,14,24,.92);color:#fff;border:1px solid rgba(255,255,255,.18);border-radius:14px;padding:10px 14px;font:600 13px/1.35 system-ui,sans-serif;min-width:min(320px,86vw);box-shadow:0 10px 30px rgba(0,0,0,.45)\";\ndocument.body.appendChild(el);\ndocument.documentElement.classList.add(\"wlf-stadium-live\")}\nglobalThis.__wlfProgOn=!0;clearTimeout(timer);\ntimer=setTimeout(()=>{el?.remove();el=null;globalThis.__wlfProgOn=!1;\ndocument.documentElement.classList.remove(\"wlf-stadium-live\")},60000);\nel.innerHTML=\"\";const t=document.createElement(\"div\");\nt.textContent=title||\"Preparando o estádio…\";\nconst s=document.createElement(\"div\");\ns.style.cssText=\"opacity:.82;font-weight:500;margin-top:2px\";\ns.textContent=\"Etapa \"+step+\" de 4 — \"+(label||steps[step-1]||\"\");\nconst bar=document.createElement(\"div\");\nbar.style.cssText=\"height:5px;border-radius:99px;background:rgba(255,255,255,.18);margin-top:8px;overflow:hidden\";\nconst fill=document.createElement(\"div\");\nfill.style.cssText=\"height:100%;width:\"+(step*25)+\"%;background:#7dd3fc;border-radius:99px;transition:width .35s\";\nbar.appendChild(fill);el.append(t,s,bar)}catch{}}})();\n/*v11 sem gate de workers: nativos, serializacao e a pre-carga no boot*/\n", 1], [["Math.min(window.devicePixelRatio||1,bT()?1:1.5)"], "Math.min(window.devicePixelRatio||1,1.5)", 4], [["Gj={quality:bT()?\"low\":\"high\",roof:\"solid\",fps:\"auto\"}"], "Gj={quality:\"high\",roof:\"solid\",fps:\"auto\"}", 1], [["high:{dprCap:bT()?1:4,frameMs:1e3/60,groundScreens:bT()?1.5:1e3}"], "high:{dprCap:4,frameMs:1e3/60,groundScreens:1e3}", 1], [["const e=JSON.parse(localStorage.getItem(k2e)??\"null\"),a=TOa.includes(e?.quality)?e.quality:Gj.quality;"], "const e=JSON.parse(localStorage.getItem(k2e)??\"null\"),a=TOa.includes(e?.quality)&&!(bT()&&e.quality===\"low\"&&e.qualitySet!==!0)?e.quality:Gj.quality;", 1], [["function A1e(){return x9e||(x9e=Promise.all([pe(()=>import(\"./stage-DzRMlpzf.js\"),__vite__mapDeps([26,1,2,11,12,16,8,7,9,3,15,10,17,4,18,27,5,28])),pe(()=>import(\"./liveStands-5spIpqnH.js\").then(e=>e.x),[]),pe(()=>Promise.resolve().then(()=>IBn),void 0),pe(()=>import(\"./cameraChunk-CmijhPTQ.js\").then(e=>e.y),__vite__mapDeps([9,3]))]),pe(()=>import(\"./groundLayer-C38ku2UT.js\").then(e=>e.aM),__vite__mapDeps([15,11,7,10,1,2,16,8,9,3])).then(e=>e.prefetchGrain(\"/\")).catch(()=>{})),x9e}", "function A1e(){return x9e||(x9e=bT()?(async()=>{const a=await pe(()=>import(\"./stage-DzRMlpzf.js\"),__vite__mapDeps([26,1,2,11,12,16,8,7,9,3,15,10,17,4,18,27,5,28]));await __wlfYield(120);const b=await pe(()=>import(\"./liveStands-5spIpqnH.js\").then(e=>e.x),[]);const c=await pe(()=>Promise.resolve().then(()=>IBn),void 0);await __wlfYield(60);const d=await pe(()=>import(\"./cameraChunk-CmijhPTQ.js\").then(e=>e.y),__vite__mapDeps([9,3]));return[a,b,c,d]})():Promise.all([pe(()=>import(\"./stage-DzRMlpzf.js\"),__vite__mapDeps([26,1,2,11,12,16,8,7,9,3,15,10,17,4,18,27,5,28])),pe(()=>import(\"./liveStands-5spIpqnH.js\").then(e=>e.x),[]),pe(()=>Promise.resolve().then(()=>IBn),void 0),pe(()=>import(\"./cameraChunk-CmijhPTQ.js\").then(e=>e.y),__vite__mapDeps([9,3]))]),bT()||pe(()=>import(\"./groundLayer-C38ku2UT.js\").then(e=>e.aM),__vite__mapDeps([15,11,7,10,1,2,16,8,9,3])).then(e=>e.prefetchGrain(\"/\")).catch(()=>{}),x9e)}"], "function A1e(){return x9e||(x9e=(bT()?__wlfRace((async()=>{const a=await pe(()=>import(\"./stage-DzRMlpzf.js\"),__vite__mapDeps([26,1,2,11,12,16,8,7,9,3,15,10,17,4,18,27,5,28]));await __wlfYield(120);const b=await pe(()=>import(\"./liveStands-5spIpqnH.js\").then(e=>e.x),[]);const c=await pe(()=>Promise.resolve().then(()=>IBn),void 0);await __wlfYield(60);const d=await pe(()=>import(\"./cameraChunk-CmijhPTQ.js\").then(e=>e.y),__vite__mapDeps([9,3]));return[a,b,c,d]})(),25000,null).then(r=>r??Promise.all([pe(()=>import(\"./stage-DzRMlpzf.js\"),__vite__mapDeps([26,1,2,11,12,16,8,7,9,3,15,10,17,4,18,27,5,28])),pe(()=>import(\"./liveStands-5spIpqnH.js\").then(e=>e.x),[]),pe(()=>Promise.resolve().then(()=>IBn),void 0),pe(()=>import(\"./cameraChunk-CmijhPTQ.js\").then(e=>e.y),__vite__mapDeps([9,3]))])):Promise.all([pe(()=>import(\"./stage-DzRMlpzf.js\"),__vite__mapDeps([26,1,2,11,12,16,8,7,9,3,15,10,17,4,18,27,5,28])),pe(()=>import(\"./liveStands-5spIpqnH.js\").then(e=>e.x),[]),pe(()=>Promise.resolve().then(()=>IBn),void 0),pe(()=>import(\"./cameraChunk-CmijhPTQ.js\").then(e=>e.y),__vite__mapDeps([9,3]))])).catch(e=>{x9e=null;throw e}),bT()||pe(()=>import(\"./groundLayer-C38ku2UT.js\").then(e=>e.aM),__vite__mapDeps([15,11,7,10,1,2,16,8,9,3])).then(e=>e.prefetchGrain(\"/\")).catch(()=>{}),x9e)}", 1], [["const[{Stage:a},{LiveStands:t},{setBroughtGround:o}]=await Promise.all([pe(()=>import(\"./stage-DzRMlpzf.js\"),__vite__mapDeps([26,1,2,11,12,16,8,7,9,3,15,10,17,4,18,27,5,28])),pe(()=>import(\"./liveStands-5spIpqnH.js\").then(f=>f.x),[]),pe(()=>import(\"./cameraChunk-CmijhPTQ.js\").then(f=>f.y),__vite__mapDeps([9,3]))]);"], "const[{Stage:a},{LiveStands:t},{setBroughtGround:o}]=await(bT()?(async()=>{const a1=await pe(()=>import(\"./stage-DzRMlpzf.js\"),__vite__mapDeps([26,1,2,11,12,16,8,7,9,3,15,10,17,4,18,27,5,28]));await __wlfYield(80);const a2=await pe(()=>import(\"./liveStands-5spIpqnH.js\").then(f=>f.x),[]);const a3=await pe(()=>import(\"./cameraChunk-CmijhPTQ.js\").then(f=>f.y),__vite__mapDeps([9,3]));return[a1,a2,a3]})():Promise.all([pe(()=>import(\"./stage-DzRMlpzf.js\"),__vite__mapDeps([26,1,2,11,12,16,8,7,9,3,15,10,17,4,18,27,5,28])),pe(()=>import(\"./liveStands-5spIpqnH.js\").then(f=>f.x),[]),pe(()=>import(\"./cameraChunk-CmijhPTQ.js\").then(f=>f.y),__vite__mapDeps([9,3]))]));", 1], [["for(;F5;){const e=F5;F5=null;let a=null;try{a=await nar(e)}", "for(;F5;){const e=F5;F5=null;let a=null;try{if(bT()){let _w=0;while(globalThis.__wlfStadiumLive&&_w<75){await __wlfYield(400);_w++}await __wlfYield(100)}a=await nar(e)}"], "for(;F5;){const e=F5;F5=null;let a=null;try{a=bT()&&globalThis.__wlfStadiumLive?null:await nar(e)}", 1], [["const{spec:d,conditions:u}=MTe(l,e,t.seats,t.net,t.pitch,t.wear,a),f=d.groundModel?.pack===!0,h=document.createElement(\"canvas\"),p=i.forGround(h,new s,d,{previewOnly:!0});let y=0;try{p.setGround({id:d.clubId,country:d.country,capacity:d.capacity,ground:d.ground,pitchLook:d.pitchLook});const g=DTe??{w:960,h:540};if(p.fit(g.w,g.h,Math.min(window.devicePixelRatio||1,1.5)),await Promise.race([p.build("], "const{spec:d,conditions:u}=MTe(l,e,t.seats,t.net,t.pitch,t.wear,a);bT()&&await __wlfYield(150);const f=d.groundModel?.pack===!0,h=document.createElement(\"canvas\"),p=i.forGround(h,new s,d,{previewOnly:!0});let y=0;try{p.setGround({id:d.clubId,country:d.country,capacity:d.capacity,ground:d.ground,pitchLook:d.pitchLook});const g=DTe??{w:960,h:540};p.fit(g.w,g.h,Math.min(window.devicePixelRatio||1,1.5));bT()&&await __wlfYield(120);if(await Promise.race([p.build(", 1], [["Ue=async()=>{try{const[{Stage:$a},{LiveStands:la},{stadiumSpecOf:et},{setBroughtGround:aa}]=await A1e();if(Ze)return;", "Ue=async()=>{try{bT()&&(fe.evictTransientCaches(!0),await new Promise(r=>setTimeout(r,250)));const[{Stage:$a},{LiveStands:la},{stadiumSpecOf:et},{setBroughtGround:aa}]=await A1e();if(Ze)return;", "Ue=async()=>{const _mob=bT(),_show=_mob&&!g.current?.built;try{if(_mob){globalThis.__wlfStadiumLive=!0;_show&&__wlfProg(1,\"Liberando memória…\");F5&&(F5.resolve(null),F5=null);let _w=0;while(iB&&_w<25&&!Ze){await __wlfYield(200);_w++}fe.evictTransientCaches(!0),Sre(),NJ();await __wlfYield(350);_show&&__wlfProg(2,\"Carregando o 3D…\")}const[{Stage:$a},{LiveStands:la},{stadiumSpecOf:et},{setBroughtGround:aa}]=await A1e();if(_mob){_show&&__wlfProg(3,\"Montando a cena…\");await __wlfYield(120)}if(Ze)return;"], "Ue=async()=>{const _mob=bT(),_show=_mob&&!g.current?.built;try{if(_mob){globalThis.__wlfStadiumLive=!0;_show&&__wlfProg(1,\"Liberando memória…\");F5&&(F5.resolve(null),F5=null);let _w=0;while(iB&&_w<10&&!Ze){await __wlfYield(200);_w++}await __wlfYield(60);_show&&__wlfProg(2,\"Carregando o 3D…\")}const[{Stage:$a},{LiveStands:la},{stadiumSpecOf:et},{setBroughtGround:aa}]=await A1e();if(_mob){_show&&__wlfProg(3,\"Montando a cena…\");await __wlfYield(120)}if(Ze)return;", 1], [["ft.setGround({id:wa.clubId,country:wa.country,capacity:wa.capacity,ground:wa.ground,pitchLook:wa.pitchLook}),xt(ft),ua=ft.build({spec:wa,conditions:Ra,kits:[],previewOnly:!0})}"], "ft.setGround({id:wa.clubId,country:wa.country,capacity:wa.capacity,ground:wa.ground,pitchLook:wa.pitchLook}),xt(ft);if(_mob){_show&&__wlfProg(3,\"Construindo arquibancadas, gramado e iluminação…\");await __wlfYield(150)}ua=ft.build({spec:wa,conditions:Ra,kits:[],previewOnly:!0})}", 1], [["if(Ke&&ft)xt(ft),ua=ft.rebuildPreview({spec:wa,conditions:Ra,kits:[],previewOnly:!0});"], "if(Ke&&ft){xt(ft);if(_mob){_show&&__wlfProg(3,\"Reconstruindo o estádio…\");await __wlfYield(100)}ua=ft.rebuildPreview({spec:wa,conditions:Ra,kits:[],previewOnly:!0})}", 1], [["he(!0),ve(!1),Le(!1),pa(Ke?2:3,!0,300)}catch($a){Ze||(ve(!1),Le(!1),Ge(String($a?.message??$a)))}finally{bt()}};return Wa=requestAnimationFrame"], "he(!0),ve(!1),Le(!1),_show&&__wlfProg(4,\"Pronto\"),pa(Ke?2:3,!0,300)}catch($a){Ze||(ve(!1),Le(!1),Ge(String($a?.message??$a)))}finally{bt(),_show&&setTimeout(()=>__wlfProg(0),700)}};return Wa=requestAnimationFrame", 1], [["fa.current=!1,y.current=null,Wa&&(Wa.onCameraReady=null,Wa.dispose()),nt&&pe(", "fa.current=!1,Wa&&(Wa.onCameraReady=null,Wa.dispose()),bT()&&(globalThis.__wlfStadiumLive=!1,__wlfProg(0),y.current&&(y.current.width=0,y.current.height=0),setTimeout(()=>{try{!globalThis.__wlfStadiumLive&&(fe.evictTransientCaches(!0),Sre())}catch{}},350)),y.current=null,nt&&pe("], "fa.current=!1,Wa&&(Wa.onCameraReady=null,Wa.dispose()),bT()&&(globalThis.__wlfStadiumLive=!1,__wlfProg(0),y.current&&(y.current.width=0,y.current.height=0),void 0),y.current=null,nt&&pe(", 1], [["OS=()=>Promise.allSettled([cWe(),rSe(),Inr()])"], "OS=()=>bT()?(async()=>{fe.evictTransientCaches(!0);await __wlfYield(200);globalThis.__wlfProgOn&&__wlfProg(2,\"Carregando a partida…\",\"Preparando a partida\");const a=await Promise.allSettled([cWe()]);await __wlfYield(120);globalThis.__wlfProgOn&&__wlfProg(3,\"Montando o estádio da partida…\",\"Preparando a partida\");const b=await Promise.allSettled([rSe()]);await __wlfYield(80);const c=await Promise.allSettled([Inr()]);return[a[0],b[0],c[0]]})():Promise.allSettled([cWe(),rSe(),Inr()])", 1], [["_0=async()=>{const[[ie]]=await Promise.all([OS(),GGn()]);"], "_0=async()=>{bT()&&__wlfProg(1,\"Liberando memória…\",\"Preparando a partida\");const[[ie]]=await Promise.all([OS(),GGn()]);bT()&&(__wlfProg(4,\"Abrindo a partida…\",\"Preparando a partida\"),setTimeout(()=>__wlfProg(0),700));", 1], [["function Ej(){lJ(),v5&&(v5.gone=!0,v5.wake()),Xse(),Sre(),que=\"\",pe(()=>Promise.resolve().then(()=>rar),void 0).then(e=>e.disposeCompactPreviewPool()).catch(()=>{})}"], "function Ej(){lJ(),v5&&(v5.gone=!0,v5.wake()),Xse(),Sre(),que=\"\",pe(()=>Promise.resolve().then(()=>rar),void 0).then(e=>e.disposeCompactPreviewPool()).catch(()=>{}),bT()&&setTimeout(()=>{try{!globalThis.__wlfStadiumLive&&fe.evictTransientCaches(!0)}catch{}},400)}", 1], [["nt=window.setTimeout(()=>da(\"timeout\"),TMa)"], "nt=window.setTimeout(()=>da(\"timeout\"),bT()?45000:TMa)", 1], [["Wl.openUnderMenu().catch(n=>R3(n,\"startup\")).then(()=>{window.clearTimeout(o),a(),"], "globalThis.__wlfBootReady??=new Promise(r=>{globalThis.__wlfBootDone=r});Wl.openUnderMenu().catch(n=>R3(n,\"startup\")).then(()=>{window.clearTimeout(o),a(),globalThis.__wlfBootDone?.(),", 1], [["warmStadiumSnapshotCache:uar},Symbol.toStringTag,{value:\"Module\"}));"], "warmStadiumSnapshotCache:uar},Symbol.toStringTag,{value:\"Module\"}));globalThis.__wlfStadiumPreload={steps:[{id:\"three\",label:\"Motor 3D\",bytes:595515,timeoutMs:10000,pauseAfterMs:150,critical:!0,load:()=>pe(()=>import(\"./three.module-7WvIFbt0.js\"),[])},{id:\"cameraView\",label:\"Câmeras do estádio\",bytes:2468,timeoutMs:6000,pauseAfterMs:60,critical:!0,load:()=>pe(()=>import(\"./cameraView-gb6CUVrW.js\"),[])},{id:\"camera\",label:\"Câmeras do estádio\",bytes:10887,timeoutMs:6000,pauseAfterMs:60,critical:!0,load:()=>pe(()=>import(\"./camera-DBiha6In.js\"),[])},{id:\"liveStands\",label:\"Arquibancadas\",bytes:29973,timeoutMs:6000,pauseAfterMs:100,critical:!0,load:()=>pe(()=>import(\"./liveStands-5spIpqnH.js\").then(e=>e.x),[])},{id:\"groundLayer\",label:\"Gramado e entorno\",bytes:653264,timeoutMs:12000,pauseAfterMs:200,critical:!0,load:()=>pe(()=>import(\"./groundLayer-C38ku2UT.js\"),[])},{id:\"stagePlan\",label:\"Estrutura do estádio\",bytes:203461,timeoutMs:8000,pauseAfterMs:150,critical:!0,load:()=>pe(()=>import(\"./stagePlan-Csjhm8y9.js\"),[])},{id:\"cameraChunk\",label:\"Câmeras do estádio\",bytes:0,timeoutMs:6000,pauseAfterMs:100,critical:!0,load:()=>pe(()=>import(\"./cameraChunk-CmijhPTQ.js\").then(e=>e.y),[])},{id:\"stage\",label:\"Estádio 3D\",bytes:1255358,timeoutMs:15000,pauseAfterMs:250,critical:!0,load:()=>pe(()=>import(\"./stage-DzRMlpzf.js\"),[])}],finish(r){try{if(!x9e&&r?.stage&&r?.liveStands&&r?.cameraChunk)x9e=Promise.resolve([r.stage,r.liveStands,IBn,r.cameraChunk])}catch{}}};", 1]]


# === v12: camadas de engine (motor rapido) ===
# ENGINE_PATCHES - camadas de engine do WLF (v12), formato MAIN_PATCHES:
# lista de ([ancoras antigas], novo, ocorrencias), idempotente pelo
# mecanismo patch_main (se `new` ja esta no texto, pula; exige count==1).
#
# Gerado por extrair-e-compor.py a partir das substituicoes literais
# testadas (32 no total: recalibracao v2 = 8, tatica rodada1 = 12,
# tatica rodada2 = 11, superioridades = 1), compostas em 22 entradas
# liquidas ancora-original -> texto-final. A composicao e necessaria:
# 10 ancoras da tatica rodada2 so existem depois da rodada1, e a lista
# literal de 32 quebra a idempotencia do patch_main na 2a execucao
# (o `new` da rodada1 some ao ser substituido pela rodada2). Os bytes
# finais da composicao sao identicos aos da aplicacao literal sequencial
# e aos bundles testados (main-recalibrado/main-tatica2 byte a byte;
# main-superioridades difere so no ramo inerte gk LONG do termo counter,
# onde o fator de exposicao e 0 - ver RELATORIO.md).
#
# Ancoras verificadas com ocorrencia unica no bundle de debug original
# (~/workspace/wlf-debug/main.js) E no main servido em producao ja com
# os patches mobile v11 (assets/main-QO8AsoDG.js, baixado em
# producao-live/); nenhum `new` ocorre naturalmente nesses bundles nem
# e substring de outro `new`.
#
# Reverter uma camada: retire-a da soma ENGINE_PATCHES abaixo (as tres
# listas sao independentes; nenhuma ancora de uma camada toca regiao de
# outra). Acrescentar ao producao: MAIN_PATCHES = MAIN_PATCHES + ENGINE_PATCHES
# (depois dos patches mobile v11, como no patch-ios-save-v12.py).

# Camada 1 - recalibracao v2 do motor rapido (attack +22%,
# goalProb -24%, xgScale .68->.875, expoente visitante
# -1.02->-.48, onTarget .395->.335, disciplina).  [8 entradas]
ENGINE_PATCHES_RECALIBRACAO = [
    (['attack:{play:.0552,cross:.0092,counter:.0074,long:.0068}'],
     'attack:{play:.0671,cross:.0112,counter:.0090,long:.0082}', 1),
    (['goalProb:[.3317,.1543,.04456,.0237]'],
     'goalProb:[.2509,.1168,.0338,.0179]', 1),
    (['xgScale:.68'],
     'xgScale:.875', 1),
    (['onTarget:.395'],
     'onTarget:.335', 1),
    (['foulsPerTeamMinute:.101'],
     'foulsPerTeamMinute:.124', 1),
    (['yellowPerFoul:.124'],
     'yellowPerFoul:.215', 1),
    (['straightRedPerFoul:.0014'],
     'straightRedPerFoul:.0042', 1),
    (['Math.pow(1+D,-1.02)'],
     'Math.pow(1+D,-.48)', 1),
]

# Camada 2 - equilibrio tatico (lean/allow/chance/ball/finish/
# passAllow), composicao liquida das rodadas 1+2 de
# tatica/patch-tatica.mjs + patch-tatica2.mjs: cada ancora e o
# texto ORIGINAL da regiao e o novo e o texto final das duas
# rodadas (bytes finais identicos aos testados).  [13 entradas]
ENGINE_PATCHES_TATICA = [
    (['lean:{play:{dir:.03,wing:-.07,centre:.06,width:-.1,link:.02,ment:.24'],
     'lean:{play:{dir:.03,wing:-.07,centre:.06,width:-.1,link:-.08,ment:.18', 1),
    (['cross:{cross:.28,wing:.14,centre:-.24,width:.3,ment:.22'],
     'cross:{cross:.28,wing:.24,centre:-.24,width:.3,ment:.22', 1),
    (['counter:{run:.48,dir:.34,ment:.12,lh:-.12,cp:.08,deep:.42,link:-.2,high:-.1,long:.1,outlet:.42,wing:.04,press:.16,tempo:.14'],
     'counter:{run:.32,dir:.40,ment:.12,lh:-.12,cp:.08,deep:.50,link:-.2,high:-.1,long:.1,outlet:.32,wing:.04,press:.04,tempo:.14', 1),
    (['long:{dir:.46,link:-.24,deep:.14,ment:.06'],
     'long:{dir:.54,link:-.24,deep:.06,ment:.06', 1),
    (['allow:{play:{deep:.1,high:.02,press:-.02,ment:.14,risk:.06,long:-.04,dir:-.04,wing:-.02,cp:-.08,run:.02,outlet:.02,link:-.06,compact:-.06'],
     'allow:{play:{deep:.1,high:.02,press:-.07,ment:.10,risk:.06,long:-.04,dir:-.04,wing:-.02,cp:-.08,run:.02,outlet:.02,link:-.02,compact:-.13', 1),
    (['cross:{deep:.2,high:-.14,press:-.1,ment:.12,link:-.06,run:.04,long:.04,cp:.02,outlet:.04,dir:.04,wing:.02,compact:.1,roleCover:-.04'],
     'cross:{deep:.2,high:-.14,press:-.1,ment:.12,link:-.06,run:.04,long:.04,cp:.02,outlet:.04,dir:.04,wing:.02,compact:.26,roleCover:-.04', 1),
    (['counter:{high:.52,deep:-.45,ment:.24,dir:.04,link:.08,press:.36,cp:.18,long:.06,wing:.04,width:.16,run:.12,outlet:-.06,trap:.16'],
     'counter:{high:.28,deep:-.45,ment:.14,dir:.10,link:.08,press:.20,cp:.10,long:.06,wing:.04,width:.16,run:.12,outlet:-.06,trap:.16', 1),
    (['long:{deep:.08,high:-.1,ment:.1,dir:.06,cp:.04,link:-.02,press:.12,long:.06'],
     'long:{deep:-.04,high:-.1,ment:.1,dir:.06,cp:.04,link:-.02,press:.34,long:.06', 1),
    (['chance:{run:.06,dir:0,ment:-.01,tempo:-.02,deep:-.16,high:0,press:-.02'],
     'chance:{run:.06,dir:0,ment:-.01,tempo:-.02,deep:-.12,high:0,press:-.02', 1),
    (['chanceAgainst:{high:.12,deep:-.1,compact:-.03,dir:-.02,link:.04,run:0,press:.03'],
     'chanceAgainst:{high:.12,deep:-.14,compact:-.08,dir:-.02,link:.04,run:0,press:.05', 1),
    (['ball:{tempo:-.14,dir:-.18,risk:-.08,cross:-.04,press:.16,cp:.1,deep:-.55,wing:.02,centre:.06,width:-.1,high:.1,link:.14,run:-.12'],
     'ball:{tempo:-.14,dir:-.18,risk:-.08,cross:-.04,press:.16,cp:.1,deep:-.55,wing:.02,centre:.06,width:-.1,high:.1,link:.06,run:-.12', 1),
    (['finish:{play:.87,cross:1.06,counter:.84'],
     'finish:{play:.87,cross:1.10,counter:.84', 1),
    (['passAllow:{press:-.034,dir:.004'],
     'passAllow:{press:-.05,dir:.004', 1),
]

# Camada 3 - superioridade numerica na saida x frente de
# pressao no motor rapido (termo Sup no lean de Te).  [1 entradas]
ENGINE_PATCHES_SUPERIORIDADES = [
    (['const Te=()=>u.map(ye=>oS.map(ze=>Nu(Kt.lean[ze],ye.style)+Vqe(ye.tactics,ze,"lean")))'],
     'const Sup=(ye,ze)=>{const i=u.indexOf(ye),op=u[1-i],sh=ye.knobs.buildShape,gk=ye.knobs.keeperPlay;const pf=op.knobs.pressers+(op.knobs.pressKind==="MAN"?.5:0);const eff=(sh==="KEEPER_TWO"?3.3:sh==="BOX"?3.5:sh==="LAVOLPIANA"?3.5:sh==="ASYMMETRIC_THREE"?3.2:gk==="SHORT"?3:gk==="LONG"?pf:2.5);const mg=eff-pf;const ex=gk==="LONG"?0:Math.max(0,Math.min(1,1-ye.knobs.directness));const df=ye.squad.filter(p=>p.on&&(p.line==="GK"||p.line==="DF"));const q=df.length?df.reduce((a,p)=>a+(p.a.passing+p.a.technique+p.a.composure)/3,0)/df.length:.64;const pi=Math.max(0,Math.min(1,(pf-1)/2));if(ze==="play")return .16*Math.tanh(mg)*ex+.3*(q-.64)*pi*ex;if(ze==="counter"){const osh=op.knobs.buildShape,ogk=op.knobs.keeperPlay;const oeff=(osh==="KEEPER_TWO"?3.3:osh==="BOX"?3.5:osh==="LAVOLPIANA"?3.5:osh==="ASYMMETRIC_THREE"?3.2:ogk==="SHORT"?3:ogk==="LONG"?(ye.knobs.pressers+(ye.knobs.pressKind==="MAN"?.5:0)):2.5);const omg=oeff-(ye.knobs.pressers+(ye.knobs.pressKind==="MAN"?.5:0));const oex=ogk==="LONG"?0:Math.max(0,Math.min(1,1-op.knobs.directness));return .12*Math.tanh(-omg)*oex}return 0};const Te=()=>u.map(ye=>oS.map(ze=>Nu(Kt.lean[ze],ye.style)+Vqe(ye.tactics,ze,"lean")+Sup(ye,ze)))', 1),
]

# Camada 4 - motor completo (espacial): leitura de superioridade
# local / homem livre no laco PASS da utilidade do portador.
# Fator 1+.18*tanh(mates-opps)*pesoFase quando diff>=1 a <=12m do
# receptor e ele esta livre (adversario mais proximo >=4m); pesoFase
# 1 na 1a fase, .7 no meio, .45 no terco final. So valoriza o passe;
# nao consome RNG. Testado em copia: 15 partidas completas, 0 erros,
# determinismo preservado (completo-sup/relatorio.md).  [1 entrada]
ENGINE_PATCHES_COMPLETO_SUP = [
    (['$i=wr*Wi*Os*Va*br*xi*Rr*ni*Tl*Pr'],
     '$i=wr*Wi*Os*Va*br*xi*Rr*ni*Tl*Pr*(()=>{let _m=0,_o=0,_n=1e9;for(const _p of A){if(_p===a||_p.sentOff||_p.grounded)continue;const _dx=f(_p)-Bt,_dy=h(_p)-_a;_dx*_dx+_dy*_dy<=144&&_m++}for(const _p of k){if(_p.sentOff||_p.grounded)continue;const _dx=f(_p)-Bt,_dy=h(_p)-_a,_d=_dx*_dx+_dy*_dy;_d<=144&&_o++;_d<_n&&(_n=_d)}const _df=_m-_o;return _df>=1&&_n>=16?1+.18*Math.tanh(_df)*(S<40?1:S<65?.7:.45):1})()', 1),
]

ENGINE_PATCHES = (ENGINE_PATCHES_RECALIBRACAO + ENGINE_PATCHES_TATICA
                  + ENGINE_PATCHES_SUPERIORIDADES
                  + ENGINE_PATCHES_COMPLETO_SUP)

MAIN_PATCHES = MAIN_PATCHES + ENGINE_PATCHES


# === v13: camadas de desempenho/estabilidade ===
# === v13: camadas de desempenho/estabilidade (PERF_PATCHES_*) ===
# Cada camada e uma lista separada e pode ser revertida retirando-a da
# soma PERF_PATCHES (main) ou PERF_PATCHES_ENTRADA (entrada). Ordem:
# L1 modo leve 3D, L2 caches/memoria, L3 liberar world duplicado,
# L4 partida CPU. Nenhuma camada toca formato de save/serializacao,
# RNG da simulacao ou apresentacao do motor. Mod (fotos/escudos/
# uniformes) carrega normalmente; so sob demanda/cache com teto.
# Detalhes, ancoras e medicoes: RELATORIO-V13.md nesta pasta.

# L1 — modo leve 3D: chave wlf.lite3d ("1"/"0"; ausencia = padrao).
# Padrao ligado (so imagem) em paisagem touch de baixa altura
# (pointer coarse + max-height 560px, mesmo criterio do CSS mobile);
# desktop/iPad = desligado. Botao na tela do estadio alterna e grava.
PERF_PATCHES_3D_LEVE = [
    # helper global (leitura/gravacao da chave)
    (["/*v11 sem gate de workers: nativos, serializacao e a pre-carga no boot*/\n"],
     "/*v11 sem gate de workers: nativos, serializacao e a pre-carga no boot*/\n"
     "globalThis.__wlfLite3D=()=>{try{const v=localStorage.getItem(\"wlf.lite3d\");"
     "if(v===\"1\")return!0;if(v===\"0\")return!1}catch{}"
     "try{return!!globalThis.matchMedia?.(\"(pointer: coarse) and (max-height: 560px)\").matches}"
     "catch{return!1}};"
     "globalThis.__wlfSetLite3D=v=>{try{localStorage.setItem(\"wlf.lite3d\",v?\"1\":\"0\")}catch{}};\n", 1),
    # estado lite13 no StadiumPreview (aWe); compacto nunca e lite
    (["[te,ge]=J.useState(!1),[me,he]=J.useState(!1)"],
     "[te,ge]=J.useState(!1),[lite13,setLite13]=J.useState(()=>!s&&!!globalThis.__wlfLite3D?.()),"
     "[me,he]=J.useState(!1)", 1),
    # caminho so-imagem (compacto) tambem serve o modo leve: snapshot
    # do cache RAM/IDB ou gerado uma vez pelo pool compacto 560x315
    (["J.useEffect(()=>{if(!s||!F)return;let na=!1,Ze=0,Wa=null;"],
     "J.useEffect(()=>{if(!(s||lite13)||!F)return;let na=!1,Ze=0,Wa=null;", 1),
    (["},[s,F,Q,le,i,I,e.id,ee]),"],
     "},[s,lite13,F,Q,le,i,I,e.id,ee]),", 1),
    # gate que ligaria o Stage (te) nao roda em modo leve
    (["J.useEffect(()=>{if(s||!F||te)return;let na=!1;const Ze=e.id"],
     "J.useEffect(()=>{if(s||lite13||!F||te)return;let na=!1;const Ze=e.id", 1),
    (["},[F,Q,te,s,d,_e,r,e.id,ee]);const mt="],
     "},[F,Q,te,s,lite13,d,_e,r,e.id,ee]);const mt=", 1),
    # retry em modo leve repete o snapshot, nao monta o Stage
    (["onClick:()=>{Ge(null),ge(!0),T(na=>na+1)}"],
     "onClick:()=>{Ge(null),lite13?ve(!0):ge(!0),T(na=>na+1)}", 1),
    # botao visivel na tela do estadio: Abrir 3D / voltar ao leve.
    # Ligar o leve desliga te -> cleanup dos efeitos dispoe o Stage.
    (["!s&&m.jsx(\"div\",{className:\"wlf-stadprev__controls\",children:m.jsx(Pl,{label:w(\"stadiumView.camera\")"],
     "!s&&m.jsx(\"div\",{className:\"wlf-stadprev__controls\",children:m.jsx(\"button\","
     "{type:\"button\",className:\"wlf-stadprev__litebtn\","
     "style:{minHeight:44,padding:\"8px 14px\",borderRadius:10,cursor:\"pointer\"},"
     "onClick:()=>{const nv=!lite13;globalThis.__wlfSetLite3D?.(nv);setLite13(nv);"
     "if(nv){he(!1);ge(!1)}else{Ge(null);ve(!0);ge(!0)}},"
     "children:lite13?\"Abrir 3D\":\"Modo leve (só imagem)\"})}),"
     "!s&&m.jsx(\"div\",{className:\"wlf-stadprev__controls\",children:m.jsx(Pl,{label:w(\"stadiumView.camera\")", 1),
    # snapshot offscreen em tela cheia (far) nao constroi Stage no leve
    (["function far(e,a){const t=RMa(e,a);"],
     "function far(e,a){if(globalThis.__wlfLite3D?.())return Promise.resolve(null);"
     "const t=RMa(e,a);", 1),
    # endurecimento: pool compacto zera o canvas ao dispor
    (["function NJ(){eWe(),R5&&(R5.dispose(),R5=null),Kse=null}"],
     "function NJ(){eWe(),R5&&(R5.dispose(),R5=null),"
     "Kse&&(Kse.width=0,Kse.height=0),Kse=null}", 1),
    # endurecimento: erro no build nao segura contexto/GPU na tela
    (["he(!0),ve(!1),Le(!1),_show&&__wlfProg(4,\"Pronto\"),pa(Ke?2:3,!0,300)}"
      "catch($a){Ze||(ve(!1),Le(!1),Ge(String($a?.message??$a)))}"
      "finally{bt(),_show&&setTimeout(()=>__wlfProg(0),700)}};"
      "return Wa=requestAnimationFrame"],
     "he(!0),ve(!1),Le(!1),_show&&__wlfProg(4,\"Pronto\"),pa(Ke?2:3,!0,300)}"
     "catch($a){try{g.current?.dispose()}catch{}g.current=null;"
     "Ze||(ve(!1),Le(!1),Ge(String($a?.message??$a)))}"
     "finally{bt(),_show&&setTimeout(()=>__wlfProg(0),700)}};"
     "return Wa=requestAnimationFrame", 1),
]

# L1 (entrada) — pre-carga 3D do boot pulada em modo leve. No entrada
# o padrao sem chave e telefone (coarse + menor lado <=560): quem abre
# em pe e gira para paisagem ja esta no padrao leve do preview.
PERF_PATCHES_3D_LEVE_ENTRADA = [
    (["async function wlfPreload3D(aviso) {"],
     "function wlfLite3D() {\n"
     "  try {\n"
     "    const v = localStorage.getItem('wlf.lite3d');\n"
     "    if (v === '1') return true;\n"
     "    if (v === '0') return false;\n"
     "  } catch { /* sem localStorage: cai no padrao */ }\n"
     "  try {\n"
     "    const coarse = matchMedia('(pointer: coarse)').matches;\n"
     "    return Boolean(coarse && Math.min(innerWidth, innerHeight) <= 560);\n"
     "  } catch { return false; }\n"
     "}\n\n"
     "async function wlfPreload3D(aviso) {", 1),
    (["if (!wlfPreloadGate(window)) { aviso.remove(); return { state: 'gate-off' }; }"],
     "if (!wlfPreloadGate(window)) { aviso.remove(); return { state: 'gate-off' }; }\n"
     "    if (wlfLite3D()) { aviso.remove(); return { state: 'lite3d' }; }", 1),
]

# L2 — caches/memoria
PERF_PATCHES_MEMORIA = [
    # (a) indice de faces zG so sob demanda: foto do mod resolve antes
    (["function PUn(e){J.useSyncExternalStore(pSe,$v,$v);const[,a]=J.useState(0);"
      "J.useEffect(()=>{zG||sGe().then(()=>a(n=>n+1))},[]);const t=yh(\"faces\",e);"
      "if(t)return t;const o=zG?.get(e);return o?`/faces/${o}`:void 0}"],
     "function PUn(e){J.useSyncExternalStore(pSe,$v,$v);const[,a]=J.useState(0);"
     "const t=yh(\"faces\",e);J.useEffect(()=>{zG||t||sGe().then(()=>a(n=>n+1)).catch(()=>{})},[t]);"
     "if(t)return t;const o=zG?.get(e);return o?`/faces/${o}`:void 0}", 1),
    (["function BUn(){J.useSyncExternalStore(pSe,$v,$v);const[,e]=J.useState(0);"
      "return J.useEffect(()=>{zG||sGe().then(()=>e(a=>a+1))},[]),"
      "a=>{const t=zG?.get(a);return yh(\"faces\",a)??(t?`/faces/${t}`:void 0)}}"],
     "function BUn(){J.useSyncExternalStore(pSe,$v,$v);const[,e]=J.useState(0);"
     "return a=>{const m=yh(\"faces\",a);if(m)return m;const t=zG?.get(a);"
     "if(!t&&!zG)sGe().then(()=>e(n=>n+1)).catch(()=>{});"
     "return t?`/faces/${t}`:void 0}}", 1),
    # (b) cache de imagens de canvas v_ 40 -> 16 no mobile (no ponto
    # de uso cLn, p/ nao partir o new da v11 "lLn=bT()?40:160,..." e
    # manter a idempotencia da lista inteira)
    (["function cLn(){for(;v_.size>lLn;)"],
     "function cLn(){for(;v_.size>(bT()?16:lLn);)", 1),
    # (c) teto de audio decodificado por bytes (~24MiB) alem da contagem
    ([".then(n=>{if(n){this.decoded.set(a,n);const cap=bT()?16:256;"
      "while(this.decoded.size>cap){const k=this.decoded.keys().next().value;"
      "if(k===a)break;this.decoded.delete(k),this.cache.delete(k)}}return n})"],
     ".then(n=>{if(n){this.decoded.set(a,n);const cap=bT()?16:256;"
     "while(this.decoded.size>cap){const k=this.decoded.keys().next().value;"
     "if(k===a)break;this.decoded.delete(k),this.cache.delete(k)}"
     "if(bT()){const bytes13=()=>{let s=0;for(const b of this.decoded.values())"
     "s+=(b?.length||0)*(b?.numberOfChannels||1)*4;return s};"
     "while(this.decoded.size>1&&bytes13()>25165824){"
     "const k=this.decoded.keys().next().value;if(k===a)break;"
     "this.decoded.delete(k),this.cache.delete(k)}}}return n})", 1),
    # (d) tHe/KUe e shortlistMen/scoutedCache/feedDmsCache no evict
    # v14: alternativa = forma final pos-EVICT, p/ idempotencia
    (["this.reputationCache=null;for(let t=0;t<Eue.length;t++)",
      'this.reputationCache=null;try{this.bigClubs={day:"",by:new Map};this.state&&this.condLoanClubs.delete(this.state)}catch{}try{if(bT()&&this.state&&!this.placeholder&&!globalThis.__wlfSweep14){globalThis.__wlfSweep14=1;const s14=this.state,u14=s14.teams.find(t=>t.id===s14.userTeamId)?.leagueId,g14=new Set([s14.userTeamId]);for(const c14 of s14.cups||[])for(const f14 of c14.fixtures)X5e(f14,g14,new Set,!1);for(const f14 of s14.fixtures)f14.leagueId===u14?f14.round<=s14.currentRound-3&&X5e(f14,g14,new Set,!1):X5e(f14,g14,new Set(u14?[u14]:[]),!0);for(const f14 of[...s14.friendlies||[],...s14.divisionPlayoffs?.fixtures||[],...s14.clubWorld?.fixtures||[]])X5e(f14,g14,new Set,!1)}}catch{}try{tHe.clear();KUe.clear()}catch{}try{this.state&&(this.shortlistMen.delete(this.state),this.scoutedCache.delete(this.state),this.feedDmsCache.delete(this.state))}catch{}for(let t=0;t<Eue.length;t++)'],
     "this.reputationCache=null;try{tHe.clear();KUe.clear()}catch{}"
     "try{this.state&&(this.shortlistMen.delete(this.state),"
     "this.scoutedCache.delete(this.state),"
     "this.feedDmsCache.delete(this.state))}catch{}"
     "for(let t=0;t<Eue.length;t++)", 1),
    # (e) evict agendado ao sair do perfil se playerHistory carregado
    (["ut.useEffect(()=>{const Ie=()=>{Ne(cJe()),RKo()||LKo()},we=FKo(Ie);"
      "return Ie(),we},[])"],
     "ut.useEffect(()=>{const Ie=()=>{Ne(cJe()),RKo()||LKo()},we=FKo(Ie);"
     "globalThis.__wlfProf13=(globalThis.__wlfProf13||0)+1;"
     "return Ie(),()=>{we();"
     "globalThis.__wlfProf13=Math.max(0,(globalThis.__wlfProf13||1)-1);"
     "try{bT()&&Jk&&setTimeout(()=>{"
     "if(!globalThis.__wlfProf13&&Jk)fe.evictTransientCaches(!0)},1500)}catch{}}},[])", 1),
]

# L3 — liberar world.players duplicado (pack + merged, ~34MB medidos
# na auditoria v9) apos carreira aberta no mobile; clubs/leagues/
# structure/squads ficam (extratores e preview de estrutura seguem).
# players vira {} (nunca undefined: OEa/Gkn fazem Object.keys dele).
# Antes de NEW_GAME/setup/nova carreira/aplicar mod/alternar mod:
# persistir (flushSave) e location.reload() — padrao __wlfV9BaseFreed.
PERF_PATCHES_WORLD = [
    # helper: libera uma vez + reload persistindo antes
    (["function FSe(){const e=typeof navigator<\"u\"?navigator.hardwareConcurrency:void 0;"
      "return typeof e==\"number\"&&Number.isFinite(e)&&e>0?e:4}"],
     "globalThis.__wlfWorldFree13=store=>{try{"
     "if(globalThis.__wlfWorldFreed||!bT()||!store?.modPacks?.length)return;"
     "let n=0;try{const m=store.activeMods?.().merged;"
     "if(m?.world?.players&&typeof m.world.players===\"object\"&&"
     "Object.keys(m.world.players).length){m.world.players={};n++}}catch{}"
     "for(const p of store.modPacks){"
     "if(p?.world?.players&&typeof p.world.players===\"object\"&&"
     "Object.keys(p.world.players).length){p.world.players={};n++}}"
     "globalThis.__wlfWorldFreed=1;"
     "if(n)try{console.info(\"[wlf] world.players liberado (v13)\")}catch{}"
     "}catch{}};"
     "globalThis.__wlfWorldReload13=async store=>{"
     "try{await store?.flushSave?.()}catch{}"
     "try{location.reload()}catch{}};\n"
     "function FSe(){const e=typeof navigator<\"u\"?navigator.hardwareConcurrency:void 0;"
     "return typeof e==\"number\"&&Number.isFinite(e)&&e>0?e:4}", 1),
    # gatilho: evict com carreira aberta (nao menu/nova carreira)
    (["bT()&&(Jk=null),JYo(),"],
     "bT()&&this.state&&!this.placeholder&&"
     "!/^(MAIN_MENU|NEW_GAME)$/.test(this.state.currentView||\"\")&&"
     "globalThis.__wlfWorldFree13?.(this),bT()&&(Jk=null),JYo(),", 1),
    # guardas de reload
    # guarda depois do trecho v11 inteiro (preserva o new da v11)
    (["static setView(a){if(this.state){bT()&&"
      "(/^(OFFICE|STADIUM_FINANCE|TRANSFERS|DATA_ROOM)$/.test(a)?"
      "this.evictTransientCaches(!0):setTimeout(()=>"
      "this.evictTransientCaches(Date.now()-this.lastPressureEvictAt>2e4),350));"],
     "static setView(a){if(this.state){bT()&&"
     "(/^(OFFICE|STADIUM_FINANCE|TRANSFERS|DATA_ROOM)$/.test(a)?"
     "this.evictTransientCaches(!0):setTimeout(()=>"
     "this.evictTransientCaches(Date.now()-this.lastPressureEvictAt>2e4),350));"
     "if(globalThis.__wlfWorldFreed&&a===\"NEW_GAME\")"
     "{globalThis.__wlfWorldReload13?.(this);return}", 1),
    (["static beginSetup(){this.setupSeed=OM(),this.setupCoaches=void 0,"
      "this.ensureModWorldFiles()}"],
     "static beginSetup(){if(globalThis.__wlfWorldFreed)"
     "{globalThis.__wlfWorldReload13?.(this);return}"
     "this.setupSeed=OM(),this.setupCoaches=void 0,"
     "this.ensureModWorldFiles()}", 1),
    (["static async startNewCareer(a,t,o,n=\"WORLD_LEAGUE\",r=\"PRO\",i){"
      "if(await this.flushSave(),"],
     "static async startNewCareer(a,t,o,n=\"WORLD_LEAGUE\",r=\"PRO\",i){"
     "if(globalThis.__wlfWorldFreed){await this.flushSave().catch(()=>{});"
     "location.reload();return!1}if(await this.flushSave(),", 1),
    (["static async applyModsToCareer(){"
      "if(!this.state||this.placeholder)return ne(\"mods.applyCareer.none\");"],
     "static async applyModsToCareer(){"
     "if(!this.state||this.placeholder)return ne(\"mods.applyCareer.none\");"
     "if(globalThis.__wlfWorldFreed){await this.flushSave().catch(()=>{});"
     "location.reload();return ne(\"mods.applyCareer.none\")}", 1),
    (["static setEnabledMods(a){const wlfOld=JSON.stringify(this.enabledMods);"
      "this.enabledMods=[...new Set(a)];this.modWorldFilesGen++;"
      "this.modWorldFilesRead=null;this.modsChanged();"
      "this.state?.currentView===\"NEW_GAME\"&&this.ensureModWorldFiles();"
      "const wlfSaved=Xf(S6e,this.enabledMods)"
      ".catch(t=>console.warn(\"Mods setting not kept:\",t));"
      "globalThis.__wlfV9BaseFreed&&wlfOld!==JSON.stringify(this.enabledMods)"
      "&&wlfSaved.then(()=>location.reload())}"],
     "static setEnabledMods(a){const wlfOld=JSON.stringify(this.enabledMods);"
     "this.enabledMods=[...new Set(a)];this.modWorldFilesGen++;"
     "this.modWorldFilesRead=null;this.modsChanged();"
     "this.state?.currentView===\"NEW_GAME\"&&this.ensureModWorldFiles();"
     "const wlfSaved=Xf(S6e,this.enabledMods)"
     ".catch(t=>console.warn(\"Mods setting not kept:\",t));"
     "(globalThis.__wlfV9BaseFreed||globalThis.__wlfWorldFreed)"
     "&&wlfOld!==JSON.stringify(this.enabledMods)"
     "&&wlfSaved.then(()=>location.reload())}", 1),
]

# L4 — partida CPU (sem tocar simulacao/apresentacao do motor)
PERF_PATCHES_PARTIDA = [
    # recorder.sample a 15Hz no mobile (observador puro provado na
    # auditoria; escrita de frame segue 10Hz dentro do sample)
    (["this.recorder?.sample(),this.statWatch?.step(this)"],
     "((globalThis.__wlfMob13??=bT())&&this.stepCount%2===1||"
     "this.recorder?.sample()),this.statWatch?.step(this)", 1),
    # orcamento de fatia do scheduler de avanco (main) 7 -> 4ms no
    # mobile; so fatiamento do generator, sequencia de estados igual.
    # O orcamento do motor ao vivo (7,5ms) e o polling do feed (50ms)
    # moram no chunk LiveMatchView, fora do patch main+entrada+css.
    (["const Fea=7,qun=3,Oea=18,$un=50,"],
     "const Fea=bT()?4:7,qun=3,Oea=18,$un=50,", 1),
]

PERF_PATCHES = (PERF_PATCHES_3D_LEVE + PERF_PATCHES_MEMORIA
                + PERF_PATCHES_WORLD + PERF_PATCHES_PARTIDA)
PERF_PATCHES_ENTRADA = PERF_PATCHES_3D_LEVE_ENTRADA


# === v14 MEMORIA: crescimento ao avancar dias (PERF_PATCHES_DIAS_*) ===
# Camada pronta para o coordenador acrescentar DEPOIS de PERF_PATCHES
# (v13) na soma MAIN_PATCHES de tools/patch-ios-save.py:
#   MAIN_PATCHES = MAIN_PATCHES + PERF_PATCHES_DIAS
# Cada lista e revertivel sozinha (retirar da soma). Ancoras verificadas
# unicas no bundle servido v13 (md5 ffc75dafd158b34c70e1951e389b9217).
# Nenhuma camada toca RNG/simulacao, apresentacao da partida ou o mod
# (fotos/escudos/uniformes carregam normalmente). Formato de save: so
# reusa a compactacao X5e/LDe que o proprio jogo ja aplica a fixtures
# fora da liga do usuario (events->eventLog, apaga playerRatings/
# playerMinutes/homeStats/awayStats/paper/crowd); a forma gravada e a
# mesma dessas fixtures. Ver README.md desta pasta p/ medicoes/riscos.

# L1 — compactar na hora nos caminhos que nao compactavam.
# cupDayParts (todas as copas), divisionPlayoffsParts, localDue,
# summer playoffs e startDayParts jogavam+processavam e deixavam
# events/ratings/minutes/stats residentes a temporada toda; os outros
# caminhos (leagueDayParts, advanceCalendarToParts) ja compactavam
# via compactNonHumanFixtures/X5e. Fixture do time do usuario e
# fixture com air (studio) nunca sao compactadas (guarda do X5e).
PERF_PATCHES_DIAS_COPAS = [
    # cupDayParts: copa compacta logo apos processar (t=!1: sem liga
    # protegida, igual ao caminho de copa do advanceCalendarToParts)
    (["for(const b of p)b.date&&!b.played&&b.date>this.currentDate()&&"
      "(yield*l(this,b.date),yield),this.prepareKnockoutFixture(b,c.fixtures),"
      "b.played||this.playFixture(b),this.processFixture(b),yield;"],
     "for(const b of p)b.date&&!b.played&&b.date>this.currentDate()&&"
     "(yield*l(this,b.date),yield),this.prepareKnockoutFixture(b,c.fixtures),"
     "b.played||this.playFixture(b),this.processFixture(b),"
     "this.compactNonHumanFixtures([b],!1),yield;", 1),
    # divisionPlayoffsParts
    (["for(const n of a.fixtures.filter(r=>!r.played&&r.date===o.date))"
      "this.playFixture(n),this.processFixture(n),yield;"],
     "for(const n of a.fixtures.filter(r=>!r.played&&r.date===o.date))"
     "this.playFixture(n),this.processFixture(n),"
     "this.compactNonHumanFixtures([n],!1),yield;", 1),
    # localDue (temporada local): t=!0 protege a liga do usuario
    (["for(const d of l.filter(u=>u.date===c))d.leg===2&&"
      "this.prepareKnockoutFixture(d,t.fixtures),this.playFixture(d),"
      "this.processFixture(d),r(d)&&this.mirrorYouthFixture(d,!0),yield;"],
     "for(const d of l.filter(u=>u.date===c))d.leg===2&&"
     "this.prepareKnockoutFixture(d,t.fixtures),this.playFixture(d),"
     "this.processFixture(d),this.compactNonHumanFixtures([d],!0),"
     "r(d)&&this.mirrorYouthFixture(d,!0),yield;", 1),
    # summer playoffs (divisionPlayoffs fora da rodada)
    (["for(const l of i.filter(c=>c.date===s))this.playFixture(l),"
      "this.processFixture(l),n=!0;"],
     "for(const l of i.filter(c=>c.date===s))this.playFixture(l),"
     "this.processFixture(l),this.compactNonHumanFixtures([l],!1),n=!0;", 1),
    # startDayParts: fixtures da rodada no dia (t=!0 protege liga usuario)
    (["u.leg===2&&this.prepareKnockoutFixture(u,t.fixtures),"
      "this.playFixture(u),this.processFixture(u),(++c&63)===0&&(yield)"],
     "u.leg===2&&this.prepareKnockoutFixture(u,t.fixtures),"
     "this.playFixture(u),this.processFixture(u),"
     "this.compactNonHumanFixtures([u],!0),(++c&63)===0&&(yield)", 1),
]

# L2 — pico da rodada mundial + liga do usuario antiga.
# worldRoundParts jogava a rodada inteira (~1.351 fixtures) cheia e so
# compactava no fim; agora compacta fixture a fixture (mesmo conjunto
# X5e do fim, liga do usuario protegida). E, so no mobile, fixtures da
# liga do usuario SEM o time dele e com rodada <= atual-3 tambem
# compactam (paper/ratings/stats antigos de terceiros; placar, xg,
# artilheiros via eventLog e manOfMatch ficam). Time do usuario nunca.
PERF_PATCHES_DIAS_RODADA = [
    (["for(const y of n)y.played||(y.leg===2&&"
      "this.prepareKnockoutFixture(y,t.fixtures),this.playFixture(y)),"
      "this.processFixture(y),(!this.startJump||(++i&63)===0)&&(yield);"],
     "for(const y of n)y.played||(y.leg===2&&"
     "this.prepareKnockoutFixture(y,t.fixtures),this.playFixture(y)),"
     "this.processFixture(y),!this.sharedClock&&!this.startJump&&"
     "this.compactNonHumanFixtures([y],!0),"
     "(!this.startJump||(++i&63)===0)&&(yield);", 1),
    (["const y=t.userTeamId?Ye(t.teams,t.userTeamId)?.leagueId:void 0,"
      "g=new Set([t.userTeamId]),b=new Set(y?[y]:[]);"
      "for(const _ of n)X5e(_,g,b,!0)"],
     "const y=t.userTeamId?Ye(t.teams,t.userTeamId)?.leagueId:void 0,"
     "g=new Set([t.userTeamId]),b=new Set(y?[y]:[]);"
     "for(const _ of n)X5e(_,g,b,!0);"
     "if(y&&bT())for(const _ of t.fixtures)"
     "_.leagueId===y&&_.round<=o-3&&X5e(_,g,new Set,!1)", 1),
]

# L3 — varredura unica da carreira existente + evict forcado ao virar
# o dia. A carreira atual ja tem copas/liga antiga cheias residentes:
# no primeiro evict mobile varre 1x e compacta o mesmo conjunto das
# L1/L2. saveAfterStep: se a data do jogo mudou, evict forcado (sem o
# throttle de 3s) antes do flush, fora de partida ao vivo. Evict ganha
# bigClubs/condLoanClubs (caches por dia fora do evict da v13).
PERF_PATCHES_DIAS_EVICT = [
    (["this.reputationCache=null;try{tHe.clear();KUe.clear()}catch{}"],
     "this.reputationCache=null;"
     "try{this.bigClubs={day:\"\",by:new Map};"
     "this.state&&this.condLoanClubs.delete(this.state)}catch{}"
     "try{if(bT()&&this.state&&!this.placeholder&&"
     "!globalThis.__wlfSweep14){globalThis.__wlfSweep14=1;"
     "const s14=this.state,"
     "u14=s14.teams.find(t=>t.id===s14.userTeamId)?.leagueId,"
     "g14=new Set([s14.userTeamId]);"
     "for(const c14 of s14.cups||[])for(const f14 of c14.fixtures)"
     "X5e(f14,g14,new Set,!1);"
     "for(const f14 of s14.fixtures)"
     "f14.leagueId===u14?f14.round<=s14.currentRound-3&&"
     "X5e(f14,g14,new Set,!1):X5e(f14,g14,new Set(u14?[u14]:[]),!0);"
     "for(const f14 of[...s14.friendlies||[],"
     "...s14.divisionPlayoffs?.fixtures||[],"
     "...s14.clubWorld?.fixtures||[]])X5e(f14,g14,new Set,!1)}}catch{}"
     "try{tHe.clear();KUe.clear()}catch{}", 1),
    (["static saveAfterStep(){this===hl&&(this.evictTransientCaches(!1),"],
     "static saveAfterStep(){this===hl&&("
     "this.evictTransientCaches(bT()&&!this.liveOn&&this.state&&"
     "globalThis.__wlfEvictDay14!==this.state.calendarDate?"
     "(globalThis.__wlfEvictDay14=this.state.calendarDate,!0):!1),", 1),
]

# L4 — teto conservador do inbox lido (mobile, a cada evict).
# DEPENDE da L3 (ancora no trecho que ela cria; integrar depois dela).
# Mantem: nao lidas, HIGH, com acao pendente e as 500 lidas mais
# recentes. So apaga carta lida, sem acao, nao-HIGH, alem das 500.
# NEWS ja tem teto 15/60 no jogo. OPCIONAL/separada de proposito
# (perda visivel: carta lida antiga some do arquivo da temporada).
# Ganho medido pequeno (~0,35KB/carta); coordenador pode nao integrar.
PERF_PATCHES_DIAS_INBOX = [
    (["try{tHe.clear();KUe.clear()}catch{}"],
     "try{const m14=this.state?.inboxMessages;"
     "if(bT()&&Array.isArray(m14)&&m14.length>600){let k14=0;"
     "this.state.inboxMessages=m14.filter(x14=>"
     "!x14.read||x14.priority===\"HIGH\"||"
     "(x14.actions?.length&&!x14.resolvedActionId)||++k14<=500)}}catch{}"
     "try{tHe.clear();KUe.clear()}catch{}", 1),
]

# Soma recomendada (sem a L4 opcional):
PERF_PATCHES_DIAS = (PERF_PATCHES_DIAS_COPAS + PERF_PATCHES_DIAS_RODADA
                     + PERF_PATCHES_DIAS_EVICT)

# === v14: taticas/campinho — lista de substitutos + escalacao automatica ===
# Camada separada e revertivel (frente TATICAS/CAMPINHO da v14).
# Integracao pelo coordenador em tools/patch-ios-save.py:
#   1. MAIN_PATCHES = MAIN_PATCHES + TATICAS_PATCHES_MAIN
#      (depois das camadas v11/v12/v13; ancora unica no bundle v13)
#   2. MOBILE_CSS = MOBILE_CSS + TATICAS_CSS
#      (bloco aditivo no fim; marcador "WLF v14" garante idempotencia)
# Reversao: retirar as duas somas e redeployar. Nada aqui toca
# simulacao/RNG/save: a unica mutacao possivel e a de escalacao que o
# proprio jogo ja faz (Zn/_u/ci), pelos mesmos handlers da parte
# detalhada — a lista e os botoes sao os mesmos nos do DOM, so deixam
# de ser escondidos no campinho ampliado (.wlf-v8-big).
# Auditoria, geometria e testes: README.md nesta pasta.

# Tupla unica no main: quando um jogador esta selecionado (modo
# substituicao, kd.head), o cabecalho da squadplate troca e o autopick
# H4 (Melhor XI / XI descansado / XI jovem / Limpar) deixa de ser
# renderizado. Renderizamos o MESMO H4 tambem nesse ramo, dentro de
# um wrapper escondido por padrao (style inline cobre desktop/iPad);
# o CSS v14 so o revela no campinho ampliado. Os botoes continuam
# chamando _u("BEST"|"REST"|"YOUTH") e ci(...) — nenhuma logica nova.
# Fora da partida apenas (!a), igual ao ramo original.
TATICAS_PATCHES_MAIN = [
    (['const Bf=m.jsx(jt,{className:"wlf-tac__squadplate",children:'
      'T&&kd?.head?m.jsxs(m.Fragment,{children:[kd.head,'],
     'const Bf=m.jsx(jt,{className:"wlf-tac__squadplate",children:'
     'T&&kd?.head?m.jsxs(m.Fragment,{children:['
     'm.jsx("div",{className:"wlf-v14-autopick",'
     'style:{display:"none"},children:!a&&H4}),kd.head,', 1),
]

# CSS aditivo (fonte legivel: correcoes.css nesta pasta; manter os
# dois em sincronia — teste-aplicacao.py confere igualdade).
TATICAS_CSS = '''/* ============================================================================
   WLF v14 — TÁTICAS/CAMPINHO: lista de substitutos + escalação automática
   ----------------------------------------------------------------------------
   Bloco ADITIVO: anexar NO FIM do MOBILE_CSS (depois do bloco v8 da
   frente tática). Revertível sozinho: remover este bloco (e a tupla
   TATICAS_PATCHES_MAIN) devolve exatamente o comportamento da v13.

   Feedback do Patrick: no campinho (vista ampliada .wlf-v8-big, botão
   "Ampliar campinho") não dá para ver a lista de jogadores para
   substituir nem as opções de escalação automática (Melhor XI, XI
   jovem...), que só aparecem na parte detalhada (vista normal).

   Causa (v8): .wlf-v8-big escondia .wlf-tac__bar E .wlf-tac__squadplate
   com display:none. É na squadplate que moram, no MESMO nó do DOM:
   - o autopick H4 (botões BEST/REST/YOUTH -> _u(modo) + Limpar -> ci),
     no cabeçalho da placa quando nenhum jogador está selecionado;
   - a tabela do elenco agrupada (XI / banco / reservas / indisponíveis),
     linhas com toque (onOpen -> Va, seleciona) e arrasto (Z8/p9);
   - ao tocar num jogador do campo (token onClick -> Va), a placa troca
     para a lista de candidatos à substituição (kd), agrupada
     banco/XI/reservas ordenada por eficácia na posição, e tocar num
     candidato chama Rt(de,to) -> Zn(de,to), a mesma mutação de
     escalação da parte detalhada.

   Correção: NÃO clonar nem mover nós (clone perderia os handlers do
   React; mover nó do React é frágil). Em .wlf-v8-big a squadplate
   volta a ser exibida como coluna compacta de 288px à direita do
   campinho — mesmos nós, mesmos handlers, mesma mutação. Só a barra
   de instruções (.wlf-tac__bar) continua escondida até "Voltar".

   Geometria 844x390 (altura útil da grade ~294px): o board já era
   limitado pela ALTURA (max-width calc((100dvh - 110px) * 1.35)
   ~378px), não pela largura. Com a coluna de 288px + rail de 128px
   sobram ~396px para o pitch — o campinho ampliado não encolhe de
   forma perceptível e a ficha de 72px da v8 fica como está.

   A tabela do elenco já descarta colunas de baixa prioridade por
   largura (drop + ResizeObserver no componente ji): em 288px caem
   idade/pé/moral etc. e ficam #, posição, nome, força e condição —
   o que importa para escolher o substituto. Fotos/escudos do mod:
   a lista é a do próprio jogo (mesmas células), nada muda.

   Escopo: só landscape baixo, só .wlf-mobile, só .wlf-tacpage, só
   placa única sem painel (.has-panel não tem campinho no DOM e já
   mostra a squadplate ao lado do painel; vista dupla com/sem bola
   não tem botão Ampliar). Partida ao vivo: a lista aparece igual
   (substituição), mas o autopick continua ausente por desenho do
   jogo (!a) — escalação automática não existe no meio da partida.
   ============================================================================ */
@media (orientation:landscape) and (max-height:560px){

 /* autopick extra renderizado pela tupla TATICAS_PATCHES_MAIN quando
    um jogador está selecionado (modo substituição): escondido em
    toda vista, EXCETO no campinho ampliado (regra mais abaixo).
    O style inline display:none da tupla cobre desktop/iPad, onde
    este CSS mobile nem carrega. */
 .wlf-mobile .wlf-tacpage .wlf-tac__squadplate>.wlf-v14-autopick{
  display:none}

 /* ------------------------------------------------------------------ *
  * 1. Grade do campinho ampliado: campo | elenco (barra escondida)    *
  * ------------------------------------------------------------------ */
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big:not(.has-panel):not(:has(>.wlf-tac__plate~.wlf-tac__plate)){
  grid-template-columns:minmax(0,1fr) 288px!important;
  grid-template-rows:minmax(0,1fr)!important;
  column-gap:6px}
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big>.wlf-tac__bar{
  display:none!important}
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big:not(.has-panel):not(:has(>.wlf-tac__plate~.wlf-tac__plate))>.wlf-tac__plate{
  grid-column:1!important;grid-row:1/-1!important;
  /* rail volta aos 128px da vista normal (v8 usava 168px no ampliado
     porque a largura sobrava; agora ela vai para a lista) */
  grid-template-columns:minmax(0,1fr) 128px}
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big:not(.has-panel):not(:has(>.wlf-tac__plate~.wlf-tac__plate))>.wlf-tac__squadplate{
  display:flex!important;flex-direction:column;
  grid-column:2!important;grid-row:1/-1!important;
  align-self:stretch;min-height:0!important;max-height:100%!important;
  padding:6px;overflow:hidden!important}

 /* ------------------------------------------------------------------ *
  * 2. Cabeçalho compacto: título + autopick (Melhor XI / XI           *
  *    descansado / XI jovem / Limpar) sempre visível no campinho,     *
  *    com ou sem jogador selecionado                                  *
  * ------------------------------------------------------------------ */
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big>.wlf-tac__squadplate>.wlf-sechead{
  flex:none!important;flex-wrap:wrap;gap:4px 6px;
  min-height:0;padding-bottom:4px;margin-bottom:4px}
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big>.wlf-tac__squadplate>.wlf-v14-autopick{
  display:block!important;flex:none;
  padding-bottom:4px;margin-bottom:4px;
  border-bottom:1px solid var(--line)}
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big .wlf-tac__squadplate .wlf-autopick{
  width:100%;margin:0;gap:4px;flex-wrap:wrap}
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big .wlf-tac__squadplate .wlf-autopick>.t-small{
  display:none}
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big .wlf-tac__squadplate .wlf-autopick__btns{
  flex:1 1 100%;flex-wrap:wrap;gap:4px}
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big .wlf-tac__squadplate .wlf-autopick__btns>.wlf-btn{
  flex:1 1 auto;min-width:0;min-height:34px;
  padding:0 6px;font-size:11.5px;white-space:nowrap;
  touch-action:manipulation}
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big .wlf-tac__squadplate .wlf-autopick__btns>.wlf-dropdown{
  flex:0 1 auto;min-height:34px;padding:0 6px;font-size:11.5px}

 /* cabeçalho do modo substituição (nome + abas Trocar/Ordens/Traços)
    compacto, para a lista de candidatos ganhar altura */
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big>.wlf-tac__squadplate>:is(.wlf-swapside__head,.wlf-seg){
  flex:none!important}
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big>.wlf-tac__squadplate>.wlf-seg{
  margin-bottom:4px}
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big>.wlf-tac__squadplate>.wlf-seg .wlf-seg__item{
  min-height:32px;padding:0 6px;font-size:11.5px}

 /* ------------------------------------------------------------------ *
  * 3. Lista rolável livre, sem roubar o toque do campo: a coluna é    *
  *    separada do pitch; rolagem vertical contida nela                *
  *    (overscroll-behavior:contain), toque nas linhas intacto         *
  *    (handlers originais de toque/arrasto do jogo).                  *
  * ------------------------------------------------------------------ */
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big>.wlf-tac__squadplate>.wlf-panel__body{
  flex:1 1 0!important;min-height:0!important;
  overflow:auto!important;
  touch-action:pan-x pan-y;-webkit-overflow-scrolling:touch;
  overscroll-behavior:contain}
 /* linhas compactas mas tocáveis; nome não espreme as outras colunas
    (o descarte de colunas por largura é do próprio jogo) */
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big .wlf-table.wlf-tac__squad{
  --t-row-h:34px;--t-cell-x:4px}
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big .wlf-tac__squad td{
  font-size:11.5px}
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big .wlf-tac__squad :is(th,td).team{
  min-width:6.2rem!important;font-size:12px}
 .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big .wlf-tac__squad .wlf-posbadge{
  --posbadge-w:auto;padding:0 4px;font-size:10.5px}
}
'''

TATICAS_MARCADOR_CSS = "WLF v14 — TÁTICAS/CAMPINHO"


def aplicar_taticas(main_text, css_text):
    """Aplica a camada sobre textos (main servido v13 + MOBILE_CSS).

    Idempotente: aplicar de novo devolve os mesmos textos. Levanta
    ValueError se a ancora nao ocorrer exatamente 1x (bundle mudou).
    """
    for olds, new, want in TATICAS_PATCHES_MAIN:
        if new in main_text:
            if main_text.count(new) != want:
                raise ValueError(
                    f"patch v14 taticas ocorre {main_text.count(new)}x, "
                    f"esperado {want}")
            continue
        found = [old for old in olds if main_text.count(old) == want]
        if len(found) != 1:
            raise ValueError(
                f"ancora v14 taticas: contagens "
                f"{[main_text.count(old) for old in olds]}, esperado {want}")
        main_text = main_text.replace(found[0], new)
    if TATICAS_MARCADOR_CSS not in css_text:
        css_text = css_text + TATICAS_CSS
    elif css_text.count(TATICAS_MARCADOR_CSS) != 1:
        raise ValueError("marcador CSS v14 duplicado")
    return main_text, css_text

ELENCO_CSS = '/* ============================================================================\n   WLF v14 — FRENTE ELENCO (fragmento ADITIVO: colar no FIM do mobile.css v13)\n   Sem JS. Escopo restrito à tela Elenco (SquadView): a página é a única com\n   filho direto .wlf-squad__layout; painéis são .wlf-split__main.wlf-squad e\n   .wlf-split__side.wlf-squad__overview dentro desse layout. Nenhuma regra\n   genérica de página/painel/tabela fora desse escopo.\n\n   CAUSA-RAIZ (medida em harness 844x390 com os CSS reais, ver README):\n   a página do Elenco não tem rolagem própria e os dois painéis se\n   sobrepõem. Cadeia: shell mobile (flex coluna) > main.wlf-shell__content\n   (flex:1 1 0, overflow:hidden) > div[display:contents] (keep-alive) >\n   .wlf-page (item flex encolhido p/ ~330px, min-height:100%,\n   overflow:visible, scrollH ~937) > .wlf-split.wlf-squad__layout\n   (flex:1 1 0 do CSS original vence o flex:none genérico do mobile.css\n   porque o main.css é injetado DEPOIS do mobile.css; altura definida\n   ~290px) > grade de 1 coluna com 2 linhas auto que ENCOLHEM p/ caber\n   nos 290px: o painel da tabela (h~897) estoura a linha dele e o painel\n   "Visão geral do plantel" (h~603) é pintado por cima das linhas\n   (top~194, cobrindo da 3ª linha em diante no harness; no iPhone, da\n   1ª/2ª). O radar (top~238, h~230) é cortado pela strip/ticker+tabbar\n   estáticos (52px) e não há como rolar: o único scroller previsto\n   (.wlf-shell__content>*) é o div display:contents (caixa 0x0) e a rede\n   de segurança v7 não libera nada aqui (página overflow:visible;\n   content overflow:hidden mas o filho direto tem retângulo 0).\n\n   CORREÇÃO (modelo das outras telas mobile: a página rola):\n   1. a página do Elenco vira o scroller vertical, com altura definida;\n   2. o layout sai do flex:1 1 0 e volta a altura natural, então tabela\n      e visão geral empilham sem sobreposição, na ordem do DOM;\n   3. o tablewrap perde o clip (overflow visível) e o cabeçalho da tabela\n      fica sticky no topo da página (padrão que o mobile.css já usa);\n   4. radar um pouco menor e respiro no fim da página, p/ nada ficar\n      encostado/cortado sob strip+ticker/tabbar.\n   Reversível sozinha: remover este bloco restaura o comportamento v13.\n   ============================================================================ */\n@media (orientation:landscape) and (max-height:560px){\n\n /* 1. Página do Elenco = scroller vertical (altura definida da área útil:\n       390 - 52 de strip/tabbar - 8 de padding do content = ~330px) */\n .wlf-mobile .wlf-page:has(>.wlf-squad__layout){\n  flex:none!important;\n  height:100%!important;\n  min-height:0!important;\n  overflow-y:auto!important;\n  overflow-x:clip!important;\n  touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain;\n  padding-bottom:10px;\n }\n\n /* 2. Layout em altura natural: sem o flex:1 1 0 que definia ~290px e\n       fazia as linhas da grade encolherem e os painéis se sobreporem */\n .wlf-mobile .wlf-page>.wlf-squad__layout{\n  flex:none!important;\n  height:auto!important;\n  min-height:0!important;\n  max-height:none!important;\n  grid-template-rows:none!important;\n  align-content:start!important;\n  overflow:visible!important;\n }\n .wlf-mobile .wlf-squad__layout>:is(.wlf-split__main,.wlf-split__side){\n  min-height:0!important;\n  max-height:none!important;\n  overflow:visible!important;\n }\n\n /* 3. Tabela sem clip vertical; cabeçalho sticky no topo da página.\n       As colunas já comprimem (td.team max-width:0 + demais width:1%),\n       então a tabela cabe nos 844px sem rolagem horizontal própria. */\n .wlf-mobile .wlf-squad__layout .wlf-split__main>.wlf-panel__body.wlf-tablewrap{\n  overflow:visible!important;\n  height:auto!important;\n  max-height:none!important;\n }\n .wlf-mobile .wlf-squad__layout .wlf-squadlist>thead th{\n  position:sticky!important;\n  top:0;\n  z-index:3;\n  background:var(--plate);\n }\n\n /* 4. Visão geral: radar menor (320->240 de largura, ~230->~173 de altura)\n       p/ caber melhor na tela baixa; o resto rola com a página */\n .wlf-mobile .wlf-squad__layout .wlf-squad__overview .wlf-radar{\n  max-width:240px!important;\n }\n}\n'

MAIN_PATCHES = MAIN_PATCHES + PERF_PATCHES
MAIN_PATCHES = MAIN_PATCHES + PERF_PATCHES_DIAS + TATICAS_PATCHES_MAIN

# ===== WLF v15 enxuta (ver docstring) =====
ENXUTA_PATCHES_L1 = [[['/* WLF enxuta v15: atributo preguiçoso = atributo real.\n   Fora da região da carreira, abilityProfile vira marcador ref:1 (forma que o\n   próprio jogo já lê no load via J_n): delta exato contra o catálogo, ou\n   valores completos p/ quem não está no catálogo. Nada é apagado:\n   behaviour fica no objeto. Os funis leitores (aRe/m0/S_/ZSe/h_/fJ/fb/$Qe)\n   resolvem o marcador para o objeto completo idêntico antes de ler. */\nconst __wlfX=(()=>{let cache=new WeakMap();const ids=new WeakMap();\nlet tierMode="region",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p);if(hit)return hit}\n let full;try{full=J_n(id,p,md().abilityProfiles)}catch{}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192){cache=new WeakMap();cacheCount=0}\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker={ref:1,version:2,source:"wlf",rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweep(state){if(!state?.teams||!state?.playersMap||!gate())return null;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(compact(player))st.compacted++;\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n return st}\nfunction loadPlayers(state,catalogFn){\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,load:!0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){st.markers++;return}\n   let full;try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&compact(player))st.compacted++;\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile))st.markers++};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n if(mobile&&country){lastSweepAt=Date.now();lastCountry=country;lastStats=st}\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\nconst api={isRef,fullRef,expand,prof,profOf,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,\n clearCache(){cache=new WeakMap();cacheCount=0},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM', 'function ffa(){return bT()?{usedM'], '/* WLF enxuta v15: atributo preguiçoso = atributo real.\n   Fora da região da carreira, abilityProfile vira marcador ref:1 (forma que o\n   próprio jogo já lê no load via J_n): delta exato contra o catálogo, ou\n   valores completos p/ quem não está no catálogo. Nada é apagado:\n   behaviour fica no objeto. Os funis leitores (aRe/m0/S_/ZSe/h_/fJ/fb/$Qe)\n   resolvem o marcador para o objeto completo idêntico antes de ler. */\nconst __wlfX=(()=>{let cache=new WeakMap();const ids=new WeakMap();\nlet tierMode="country",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p);if(hit)return hit}\n let full;try{full=J_n(id,p,md().abilityProfiles)}catch{}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192){cache=new WeakMap();cacheCount=0}\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker={ref:1,version:2,source:"wlf",rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweep(state){if(!state?.teams||!state?.playersMap||!gate())return null;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(compact(player))st.compacted++;\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n return st}\nfunction loadPlayers(state,catalogFn){\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,load:!0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){st.markers++;return}\n   let full;try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&compact(player))st.compacted++;\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile))st.markers++};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n if(mobile&&country){lastSweepAt=Date.now();lastCountry=country;lastStats=st}\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\nconst api={isRef,fullRef,expand,prof,profOf,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,\n clearCache(){cache=new WeakMap();cacheCount=0},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM', 1], [['function fb(e){if(!pk(e)||typeof e.rating!="number"'], 'function fb(e){if(e&&e.ref===1&&e.version===2){const __x=__wlfX.profOf(e);if(__x)return fb(__x)}if(!pk(e)||typeof e.rating!="number"', 1], [['function aRe(e){if(!e.abilityProfile)return;'], 'function aRe(e){if(!e.abilityProfile)return;const __p=__wlfX.prof(e);if(__p!==e.abilityProfile)e={...e,abilityProfile:__p};', 1], [['function m0(e,a){if(a?.sourceProfile!==!1&&!e.temperShift){const E=e.abilityProfile;'], 'function m0(e,a){if(a?.sourceProfile!==!1&&!e.temperShift){const E=__wlfX.prof(e);', 1], [['const t=a?.sourceProfile===!1?void 0:fb(e.abilityProfile)'], 'const t=a?.sourceProfile===!1?void 0:fb(__wlfX.prof(e))', 1], [['function S_(e,a,t=0){const o=e.abilityProfile,n=o?.components?.[a];', 'function S_(e,a,t=0){const o=e.abilityProfile??(bT()?'], 'function S_(e,a,t=0){const o=__wlfX.prof(e)??(bT()?', 1], [['function ZSe(e,a=!0){const t={},o=e.tags??[],n=a?fb(e.abilityProfile):void 0;'], 'function ZSe(e,a=!0){const t={},o=e.tags??[],n=a?fb(__wlfX.prof(e)):void 0;', 1], [['function h_(e,a,t){return e.abilityProfile?.version===2&&e.abilityProfile.values[a]!==void 0?'], 'function h_(e,a,t){const __p=__wlfX.prof(e);return __p?.version===2&&__p.values[a]!==void 0?', 1], [['l=e.abilityProfile?.version===2?e.abilityProfile:void 0'], 'l=__wlfX.prof(e)?.version===2?__wlfX.prof(e):void 0', 1], [['o=e.abilityProfile?.version===2?e.abilityProfile.values:void 0'], 'o=__wlfX.prof(e)?.version===2?__wlfX.prof(e).values:void 0', 1], [['t=e.abilityProfile?.version===2?e.abilityProfile.values:void 0'], 't=__wlfX.prof(e)?.version===2?__wlfX.prof(e).values:void 0', 1], [['function $Qe(e,a,t){const o=e.abilityProfile;'], 'function $Qe(e,a,t){const o=__wlfX.prof(e);', 1], [['TBo(),Fte(),gte(),'], 'TBo(),__wlfX.clearCache(),Fte(),gte(),', 1]]
ENXUTA_PATCHES_L2 = [[['function J_n(e,a,t){if(!a)return;if(!hEa(a))return a;if(!t||!Object.prototype.hasOwnProperty.call(t.players,e))return;const o=t.players[e]?.abilityProfile;if(!o||o.version!==2||o.source!=="wlf")return;'], 'function J_n(e,a,t){if(!a)return;if(!hEa(a))return a;if(!t||!Object.prototype.hasOwnProperty.call(t.players,e))return __wlfX.fullRef(a);const o=t.players[e]?.abilityProfile;if(!o||o.version!==2||o.source!=="wlf")return __wlfX.fullRef(a);', 1], [['yield;if(bT()&&T?.national?.country&&(()=>{try{return AA()}catch{return!1}})()){const _l=new Set(k.filter(ae=>ae.national?.country===T.national.country).map(ae=>ae.id));for(const ae of u)if(ae.id!==a&&!_l.has(ae.leagueId))for(const ce of y[ae.id]||[])delete ce.abilityProfile,delete ce.behaviour;for(const ce of g)delete ce.abilityProfile,delete ce.behaviour}this.state={manager:H,', 'yield;this.state={manager:H,'], 'yield;__wlfX.sweep({teams:u,leagues:k,playersMap:y,freeAgents:g,userTeamId:a,manager:H});this.state={manager:H,', 1], [['static trimBackgroundYouthProfiles(a){const t=this.detailSet();if(!t)return;const o=U5(a);if(bT()&&(()=>{try{return AA()}catch{return!1}})()){for(const r of a.teams)if(!t.has(r.leagueId)&&!bo(a,r.id))for(const p of a.playersMap[r.id]||[])delete p.abilityProfile,delete p.behaviour;for(const p of a.freeAgents||[])delete p.abilityProfile,delete p.behaviour}', 'static trimBackgroundYouthProfiles(a){const t=this.detailSet();if(!t)return;const o=U5(a);'], 'static trimBackgroundYouthProfiles(a){const t=this.detailSet();if(!t)return;const o=U5(a);__wlfX.sweep(a);', 1], [['n&&this.trimBackgroundYouthProfiles(o),t&&(this.saveGame(),this.notify())'], '(n?this.trimBackgroundYouthProfiles(o):__wlfX.sweep(o)),t&&(this.saveGame(),this.notify())', 1], [['for(const f of[...Object.values(this.state.playersMap).flat(),...this.state.freeAgents])if(Tx(f),f.careerHistory?.length&&(f.careerHistory=jFe(f.careerHistory)),hEa(f.abilityProfile)){const h=J_n(f.id,f.abilityProfile,u());h?f.abilityProfile=h:delete f.abilityProfile}'], '__wlfX.loadPlayers(this.state,u);', 1]]
ENXUTA_PATCHES_L3 = [[['let tierMode="country",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;'], 'let tierMode="region",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;', 1], [['return H9n(),!0}static saveAfterStep'], 'return __wlfX.maybeRetier(this.state,this.placeholder),H9n(),!0}static saveAfterStep', 1], [['n.push(a),OK(t,o,"follow")'], 'n.push(a),__wlfX.promote(o),OK(t,o,"follow")', 1]]
MAIN_PATCHES = (MAIN_PATCHES + ENXUTA_PATCHES_L1
                + ENXUTA_PATCHES_L2 + ENXUTA_PATCHES_L3)
# alternativas pos-enxuta p/ idempotencia (ver gerar-v15.py)
MAIN_PATCHES[34][0].append('bT()&&(Jk=null),JYo(),TBo(),__wlfX.clearCache(),Fte(),gte(),Mge(),Bge(!1),WQo(),F2n(),xna(),V0e(),this.tableCache.clear()')
MAIN_PATCHES[54][0].append('const t=a?.sourceProfile===!1?void 0:fb(__wlfX.prof(e))??(bT()?(()=>{try{const c=fb(dya(e.id)?.abilityProfile);c&&c.referenceAge===void 0&&(c.referenceAge=e.age);return c}catch{return}})():void 0)')
MAIN_PATCHES[55][0].append('function S_(e,a,t=0){const o=__wlfX.prof(e)??(bT()?(()=>{try{return dya(e.id)?.abilityProfile}catch{return}})():void 0),n=o?.components?.[a];')
MAIN_PATCHES[56][0].append('yield;__wlfX.sweep({teams:u,leagues:k,playersMap:y,freeAgents:g,userTeamId:a,manager:H});this.state={manager:H,')
MAIN_PATCHES[58][0].append('static trimBackgroundYouthProfiles(a){const t=this.detailSet();if(!t)return;const o=U5(a);__wlfX.sweep(a);')

ENTRADA_OLD = 'const r=await fetch("/packs.json");\nif(!r.ok)throw Error("Oficina indisponível");\nconst packs=await r.json();\nglobalThis.wlfMods={packs,scanning:false,downloading:[],rescan:async()=>({packs,downloading:[]})};'

ENTRADA_NEW = '// WLF v9 Frente A: packs enxuto no mobile + print p/ cache de validação\n// Mod carrega sempre na abertura. API globalThis.wlfMods igual.\nconst wlfMobile=matchMedia("(pointer: coarse)").matches;\nasync function wlfLoadPacks(){\n const r=await fetch("/packs.json");\n if(!r.ok)throw Error("Oficina indisponível");\n const buf=await r.arrayBuffer();\n let print=null;\n try{\n  const d=await crypto.subtle.digest("SHA-256",buf);\n  print=[...new Uint8Array(d)].map(b=>b.toString(16).padStart(2,"0")).join("");\n }catch{}\n const packs=JSON.parse(new TextDecoder().decode(buf));\n const worldPacks=packs.filter(e=>e?.pack?.world);\n for(const e of packs){\n  // print: h4e() registra em JEa; checkMod pula u4e/KDe/lY quando o\n  // print já validou (localStorage wlf.mods.sound). Só p/ o único pack\n  // com world, p/ dois packs nunca partilharem o mesmo print.\n  if(print&&worldPacks.length===1&&e===worldPacks[0])e.print=print;\n  const p=e?.pack;\n  if(!wlfMobile||p?.manifest?.id!=="tribun-atlasi.2026"||!Array.isArray(p.pictures))continue;\n  // faces p_xxxxxxxx: viram índice Uint32 (mobile-artwork.mjs já lê\n  // entry.faces e apaga o campo); as entries saem de pictures.\n  const faces=[],keep=[];\n  for(const pic of p.pictures){\n   if(pic.kind==="faces"&&/^p_[a-f0-9]{8}$/.test(pic.id)&&pic.path==="faces/"+pic.id+".webp")\n    faces.push(parseInt(pic.id.slice(2),16));\n   else keep.push(pic);\n  }\n  if(faces.length){faces.sort((a,b)=>a-b);e.faces=faces;p.pictures=keep}\n }\n return packs;\n}\nconst packs=await wlfLoadPacks();\nglobalThis.wlfMods={packs,scanning:false,downloading:[],rescan:async()=>({packs,downloading:[]})};'

PAGER_MARKER = "const landscape=matchMedia('(orientation:landscape)"

ENTRADA_UX = 'const landscape = matchMedia(\n  \'(orientation:landscape) and (max-height:560px) and (max-width:1200px)\');\nfunction adjust() {\n  document.documentElement.classList.toggle(\'wlf-land\', landscape.matches);\n  for (const bar of document.querySelectorAll(\'.mobile-pager\')) bar.remove();\n}\nlet handle;\nfunction schedule() {\n  clearTimeout(handle);\n  handle = setTimeout(adjust, 240);\n}\nlandscape.addEventListener(\'change\', schedule);\nwindow.addEventListener(\'resize\', schedule);\nwindow.addEventListener(\'orientationchange\', schedule);\nwindow.visualViewport?.addEventListener(\'resize\', schedule);\n// Pagers legados só podem existir de uma versão anterior na mesma\n// sessão; duas limpezas tardias bastam, sem observar o DOM para sempre.\nadjust();\nsetTimeout(adjust, 1500);\nsetTimeout(adjust, 5000);\n// WLF v7 — Frente A: rede de segurança de rolagem (entrada.js).\n//\n// Por que JS se já há correcoes.css? O CSS corrige os contêineres\n// conhecidos (classes verificadas no main-*.css). Mas várias telas vivem\n// em chunks lazy que não estão nos assets auditados (busca de jogadores,\n// mensagens, fixtures, desenvolvimento...), e o padrão de armadilha do\n// jogo — max-height:100% + overflow:clip/hidden + filho flex:0 1 auto —\n// pode aparecer em qualquer caixa nova. Este script detecta a armadilha\n// em runtime: elemento com conteúdo real além da altura/largura visível\n// e overflow hidden/clip ganha a classe .wlf-v7-scroll(-x) do CSS, que\n// libera overflow:auto + touch-action:pan-y + overscroll contain.\n//\n// O que ele NÃO faz, de propósito:\n// - não mexe em campinho/tokens/palcos/canvas/cards de altura fixa\n//   (lista EXCLUIR): ali o clip é o desenho, e liberar rolagem\n//   quebraria arrasto, desenho e layouts posicionados por JS;\n// - não muda alturas nem layout: só troca overflow hidden/clip por auto\n//   onde já existe conteúdo clipado. Se o conteúdo couber, a classe é\n//   inofensiva (sem faixa de rolagem);\n// - não observa atributos (só childList), então adicionar a classe não\n//   dispara nova varredura: sem loop. Varredura com debounce + idle,\n//   leituras em lote antes das escritas, teto de elementos por passada.\n(function () {\n  \'use strict\';\n  if (window.__wlfV7ScrollerFix) return;\n\n  var paisagemBaixa = window.matchMedia(\n    \'(orientation:landscape) and (max-height:560px)\');\n  var RAIZES = \'.wlf-shell.wlf-mobile .wlf-shell__content,\' +\n    \'.wlf-modal,.wlf-sheetlayer,.wlf-dialoglayer,.wlf-droplayer,\' +\n    \'.wlf-layer,.wlf-entry,.wlf-matchmgr\';\n  // Clip por desenho: campo, palcos, arte, cards "fit" e células.\n  var EXCLUIR = \'.wlf-board,.wlf-token,.wlf-tac__pitch,.wlf-tac__board,\' +\n    \'.wlf-splan__half,.wlf-draw__half,.wlf-draw__field,.wlf-depthboard,\' +\n    \'.wlf-office-stage,.wlf-office-stage__viewport,.wlf-office-room__scene,\' +\n    \'.wlf-stadprev__stage,.wlf-facpage__campus,.wlf-box,.wlf-box__ground,\' +\n    \'.wlf-fitlist,.wlf-fitrows,.wlf-nextcard,.wlf-moneycard,.wlf-nm,\' +\n    \'.wlf-daygrid,.wlf-daygrid__day,.wlf-cal__day,.wlf-drawscene,\' +\n    \'.wlf-graphic,.wlf-travelmap,.wlf-entry,.wlf-live,.wlf-droom,\' +\n    \'.wlf-phone__screen,.wlf-progresscal__window,.wlf-knockout__body,\' +\n    \'canvas,svg,img,video,[aria-hidden="true"]\';\n  var MAX_ELEMENTOS = 6000;   // teto por passada (DOM típico: bem menos)\n  var FOLGA = 24;             // px além da caixa para valer a liberação\n  var timer = 0;\n  var varrendo = false;\n\n  function filhoEstoura(el, eixo) {\n    // Só libera se um filho em fluxo realmente passa da borda: evita\n    // falsos positivos de arte/badge absoluto decorativo.\n    var caixa = el.getBoundingClientRect();\n    var filhos = el.children;\n    var n = Math.min(filhos.length, 40);\n    for (var i = 0; i < n; i++) {\n      var f = filhos[i];\n      if (f.hidden) continue;\n      var pos = window.getComputedStyle(f).position;\n      if (pos === \'absolute\' || pos === \'fixed\') continue;\n      var r = f.getBoundingClientRect();\n      if (r.height === 0 && r.width === 0) continue;\n      if (eixo === \'y\' && r.bottom > caixa.bottom + FOLGA) return true;\n      if (eixo === \'x\' && r.right > caixa.right + FOLGA) return true;\n    }\n    return false;\n  }\n\n  function varrer() {\n    if (varrendo || !paisagemBaixa.matches || !document.body) return;\n    varrendo = true;\n    try {\n      var raizes = document.querySelectorAll(RAIZES);\n      var candidatos = [];\n      var vistos = 0;\n      // Fase 1 (só leituras baratas): quem tem conteúdo além da caixa?\n      for (var a = 0; a < raizes.length && vistos < MAX_ELEMENTOS; a++) {\n        var els = raizes[a].querySelectorAll(\'*\');\n        for (var b = 0; b < els.length && vistos < MAX_ELEMENTOS; b++, vistos++) {\n          var el = els[b];\n          if (el.classList.contains(\'wlf-v7-scroll\') &&\n              el.classList.contains(\'wlf-v7-scrollx\')) continue;\n          var estouraY = el.clientHeight >= 72 && el.clientWidth >= 110 &&\n            el.scrollHeight > el.clientHeight + FOLGA;\n          var estouraX = el.clientWidth >= 110 && el.clientHeight >= 40 &&\n            el.scrollWidth > el.clientWidth + FOLGA;\n          if (estouraY || estouraX) candidatos.push([el, estouraY, estouraX]);\n        }\n      }\n      // Fase 2: confirma overflow clipado, posição e filho em fluxo.\n      var liberar = [];\n      for (var c = 0; c < candidatos.length; c++) {\n        var item = candidatos[c];\n        var alvo = item[0];\n        if (!alvo.isConnected || alvo.closest(EXCLUIR)) continue;\n        var estilo = window.getComputedStyle(alvo);\n        if (estilo.position === \'absolute\' || estilo.position === \'fixed\') {\n          continue;\n        }\n        var y = item[1] &&\n          (estilo.overflowY === \'hidden\' || estilo.overflowY === \'clip\') &&\n          filhoEstoura(alvo, \'y\');\n        var x = item[2] &&\n          (estilo.overflowX === \'hidden\' || estilo.overflowX === \'clip\') &&\n          filhoEstoura(alvo, \'x\');\n        if (y || x) liberar.push([alvo, y, x]);\n      }\n      // Fase 3 (só escritas): classes do correcoes.css.\n      for (var d = 0; d < liberar.length; d++) {\n        if (liberar[d][1]) liberar[d][0].classList.add(\'wlf-v7-scroll\');\n        if (liberar[d][2]) liberar[d][0].classList.add(\'wlf-v7-scrollx\');\n      }\n    } catch (erro) {\n      // Rede de segurança nunca pode quebrar o jogo.\n      if (window.console && console.warn) {\n        console.warn(\'[wlf-v7] scroller-fix:\', erro);\n      }\n    } finally {\n      varrendo = false;\n    }\n  }\n\n  function agendar() {\n    window.clearTimeout(timer);\n    timer = window.setTimeout(function () {\n      if (window.requestIdleCallback) {\n        window.requestIdleCallback(varrer, { timeout: 800 });\n      } else {\n        varrer();\n      }\n    }, 300);\n  }\n\n  function ligar() {\n    if (!document.body) return;\n    // childList apenas: trocar classe não redispara (sem loop);\n    // telas lazy montando e re-renders do React redisparam com debounce.\n    var observador = new MutationObserver(agendar);\n    observador.observe(document.body, { childList: true, subtree: true });\n    window.addEventListener(\'resize\', agendar);\n    window.addEventListener(\'orientationchange\', agendar);\n    if (window.visualViewport) {\n      window.visualViewport.addEventListener(\'resize\', agendar);\n    }\n    if (paisagemBaixa.addEventListener) {\n      paisagemBaixa.addEventListener(\'change\', agendar);\n    }\n    agendar();\n  }\n\n  if (document.readyState === \'loading\') {\n    document.addEventListener(\'DOMContentLoaded\', ligar);\n  } else {\n    ligar();\n  }\n\n  // Para teste manual no console / roteiro de integração.\n  window.__wlfV7ScrollerFix = { scan: varrer, version: 7 };\n})();\n// === WLF v8: autosave nas Configuracoes/Menu (inicio) ===\ntry{const s=document.createElement(\'style\');s.textContent="/* WLF v8 \\u2014 autosave dentro das Configura\\u00e7\\u00f5es (substitui o ui.css da v7).\\n   SEM bot\\u00e3o flutuante: o acesso mora em itens injetados nas\\n   Configura\\u00e7\\u00f5es do jogo e no Menu mobile (ver entrada-autosave.js).\\n   O painel de op\\u00e7\\u00f5es \\u00e9 o mesmo da v7; o overlay \\"Salvando\\u2026\\" vira uma\\n   pill pequena no canto superior direito, tempor\\u00e1ria, sem cobrir o\\n   campinho nem a tabbar. Cores do jogo: fundo #0d171f, texto #e7f7fa;\\n   nos itens injetados, vari\\u00e1veis do pr\\u00f3prio jogo (--ink/--raised/--line)\\n   com fallback, para acompanhar tema claro/escuro. */\\n\\n/* ---------- itens injetados (Configura\\u00e7\\u00f5es / Menu) ---------- */\\n\\n/* Bot\\u00e3o-valor dentro da linha de configura\\u00e7\\u00e3o (.wlf-setrow do jogo)\\n   e da linha r\\u00e1pida do cog desktop (.wlf-qsrow). */\\n.wlf-autosave-open{\\n  display:inline-flex;align-items:center;gap:8px;min-height:44px;\\n  padding:8px 12px;border:1px solid var(--line,rgba(231,247,250,.25));\\n  border-radius:10px;background:var(--raised,rgba(231,247,250,.08));\\n  color:var(--ink,#e7f7fa);font:600 14px/1.25 system-ui,sans-serif;\\n  text-align:left;-webkit-tap-highlight-color:transparent;\\n  touch-action:manipulation;cursor:pointer}\\n.wlf-autosave-open:active{opacity:.75}\\n.wlf-autosave-chev{opacity:.55;font-size:18px;line-height:1}\\n\\n/* Painel pr\\u00f3prio \\"Salvamento\\" dentro de .wlf-setq__col / .wlf-setd__groups:\\n   a estrutura \\u00e9 a do jogo (.wlf-panel > .wlf-sechead + .wlf-setrow),\\n   aqui s\\u00f3 respiro para n\\u00e3o colar no painel anterior. */\\n.wlf-autosave-panel{margin-top:var(--gap-section,12px)}\\n.wlf-setq__col>.wlf-autosave-panel:first-child,\\n.wlf-setd__groups>.wlf-autosave-panel:first-child{margin-top:0}\\n\\n/* Tile no Menu mobile: mesma classe dos itens do jogo\\n   (.wlf-phonemenu__item, grade de tiles \\u00edcone+r\\u00f3tulo); s\\u00f3 o valor\\n   atual embaixo, menor e apagado. */\\n.wlf-autosave-tile .wlf-ic{width:24px;height:24px;color:var(--ink-muted,#9fb6bd)}\\n.wlf-autosave-tile-name{line-height:1.15}\\n.wlf-autosave-tile-value{\\n  font-size:11.5px;line-height:1.15;color:var(--ink-muted,#9fb6bd)}\\n\\n/* ---------- painel de op\\u00e7\\u00f5es (igual ao da v7) ---------- */\\n\\n.wlf-autosave-backdrop{\\n  position:fixed;inset:0;z-index:2147483001;display:grid;place-items:center;\\n  padding:12px;background:rgba(4,10,14,.62)}\\n.wlf-autosave-card{\\n  width:min(420px,100%);max-height:92dvh;overflow:auto;box-sizing:border-box;\\n  background:#0d171f;color:#e7f7fa;border:1px solid rgba(231,247,250,.18);\\n  border-radius:14px;padding:16px 16px 12px;\\n  font:400 14px/1.45 system-ui,sans-serif;\\n  box-shadow:0 18px 48px rgba(0,0,0,.55)}\\n.wlf-autosave-head{display:flex;align-items:center;justify-content:space-between;gap:12px}\\n.wlf-autosave-head h2{margin:0;font-size:17px;font-weight:700}\\n.wlf-autosave-close{\\n  width:36px;height:36px;flex:none;border:0;border-radius:18px;\\n  background:rgba(231,247,250,.1);color:#e7f7fa;font-size:20px;line-height:1;\\n  -webkit-tap-highlight-color:transparent}\\n.wlf-autosave-sub{margin:6px 0 12px;color:rgba(231,247,250,.78)}\\n.wlf-autosave-options{display:grid;gap:8px}\\n.wlf-autosave-option{\\n  display:flex;align-items:center;gap:10px;width:100%;min-height:44px;\\n  box-sizing:border-box;padding:10px 12px;text-align:left;\\n  border:1px solid rgba(231,247,250,.2);border-radius:10px;\\n  background:rgba(231,247,250,.05);color:#e7f7fa;\\n  font:600 14px/1.3 system-ui,sans-serif;\\n  -webkit-tap-highlight-color:transparent;touch-action:manipulation}\\n.wlf-autosave-option.is-on{\\n  border-color:#35d0ba;background:rgba(53,208,186,.14)}\\n.wlf-autosave-dot{\\n  width:14px;height:14px;flex:none;border-radius:50%;\\n  border:2px solid rgba(231,247,250,.55);box-sizing:border-box}\\n.wlf-autosave-option.is-on .wlf-autosave-dot{\\n  border-color:#35d0ba;background:#35d0ba;\\n  box-shadow:inset 0 0 0 3px #0d171f}\\n.wlf-autosave-option-txt{flex:1}\\n.wlf-autosave-hint{font-size:12px;font-weight:400;color:rgba(231,247,250,.65)}\\n.wlf-autosave-warn{\\n  margin:12px 0 0;padding:10px 12px;border-radius:10px;\\n  background:rgba(255,176,66,.13);color:#ffd9a0;font-size:13px}\\n.wlf-autosave-last{margin:10px 0 0;font-size:13px;color:rgba(231,247,250,.8)}\\n.wlf-autosave-note{margin:10px 0 4px;font-size:12.5px;color:rgba(231,247,250,.62)}\\n\\n/* ---------- overlay de salvamento: pill discreta no topo ----------\\n   Reusa .wlf-savestate do jogo (visual do save de slot); aqui s\\u00f3\\n   posi\\u00e7\\u00e3o/tamanho: canto superior direito, abaixo do safe-area,\\n   longe do campinho (centro) e da tabbar. Tempor\\u00e1ria e sem toque. */\\n.wlf-savestate.wlf-autosave-state{\\n  top:calc(8px + env(safe-area-inset-top,0px));\\n  right:calc(8px + env(safe-area-inset-right,0px));\\n  bottom:auto;left:auto;z-index:2147483000;pointer-events:none;\\n  max-width:min(92vw,360px);padding:6px 10px 8px;\\n  font-size:12px;line-height:1.3;border-radius:999px}\\n.wlf-savestate.wlf-autosave-state .wlf-savestate__label{\\n  white-space:normal}\\n";document.head.appendChild(s)}catch(e){}\n// WLF v8 — UI do autosave por dias de jogo (entrada.js).\n//\n// Substitui o bloco de UI da v7 (Frente B): o botão flutuante\n// "Autosave · Nd" some de todas as páginas. O acesso passa a morar\n// onde o Patrick pediu — dentro das Configurações do jogo — com um\n// item também no Menu mobile como rede de segurança. O painel de\n// opções e o overlay de salvamento são os mesmos da v7; só muda\n// onde mora o acesso (e a pill do overlay vai para o topo).\n//\n// Âncoras DOM verificadas no código (main.orig.js + chunks\n// SettingsPage-Dr24O1pM.js / SettingsWindow-CZGYWp08.js baixados de\n// trickzoli.github.io/assets/ em 2026-12-27; detalhe na nota.md):\n//   Configurações (janela, aba rápida):  .wlf-setq > .wlf-setq__col\n//   Configurações (janela, aba detalhada): .wlf-setd__groups\n//   Configurações rápidas do cog (desktop): .wlf-setq__rows\n//   Menu mobile (folha do botão Menu da tabbar): .wlf-phonemenu\n// Textos NÃO servem de âncora: o pt-BR é i18n carregada à parte\n// ("Configurações"/"Salvamento" = 0 ocorrências no main); as classes\n// acima são estáveis e independem de idioma.\n//\n// Sem MutationObserver permanente (memória, lição da v7): um listener\n// passivo de clique/input com debounce dispara varreduras baratas\n// (4 querySelector + checagem de existência) e, ao clicar em algo que\n// abre Menu/Configurações, algumas retentativas espaçadas cobrem o\n// carregamento lazy do chunk de configurações. Se o React remover o\n// item injetado num re-render (troca de aba/seção/busca), o próximo\n// clique dentro da janela reinjeta — a varredura é idempotente.\n//\n// Contrato com o main patchado (intacto desde a v7):\n//   localStorage "wlf.settings.autosaveDays": "5"|"7"|"14"|"30"|"0"\n//     (0 = só manual; ausente/inválido = 7, o padrão)\n//   localStorage "wlf.autosave.last": {"seed":..., "date":"AAAA-MM-DD"}\n//     gravado pelo main após cada escrita ativa bem-sucedida (âncora).\n//   window "wlf:save" {phase:"start"|"saved"|"end", forced?:bool}\n//   window "wlf:autosave-config" disparado aqui ao trocar a opção, para o\n//     main reagendar um save pendente que já venceu o novo intervalo.\n(function () {\n  \'use strict\';\n  if (typeof window !== \'undefined\' && window.__wlfV8AutosaveUI) return;\n  var KEY_DAYS = \'wlf.settings.autosaveDays\';\n  var KEY_LAST = \'wlf.autosave.last\';\n  var OPTIONS = [\n    { days: 5, label: \'A cada 5 dias de jogo\' },\n    { days: 7, label: \'A cada 1 semana de jogo\', hint: \'padrão\' },\n    { days: 14, label: \'A cada 2 semanas de jogo\' },\n    { days: 30, label: \'A cada 1 mês de jogo\' },\n    { days: 0, label: \'Só manual\', hint: \'sem salvamento automático\' }\n  ];\n  var SAVE_ICON =\n    \'<svg class="wlf-ic" width="24" height="24" viewBox="0 0 24 24" \' +\n    \'fill="none" stroke="currentColor" stroke-width="2" \' +\n    \'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">\' +\n    \'<path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"/>\' +\n    \'<path d="M17 21v-8H7v8M7 3v5h8"/></svg>\';\n\n  function getDays() {\n    try {\n      var v = localStorage.getItem(KEY_DAYS);\n      return OPTIONS.some(function (o) { return String(o.days) === v; }) ? Number(v) : 7;\n    } catch (e) { return 7; }\n  }\n  function setDays(days) {\n    try { localStorage.setItem(KEY_DAYS, String(days)); } catch (e) {}\n    try { window.dispatchEvent(new CustomEvent(\'wlf:autosave-config\', { detail: { days: days } })); } catch (e) {}\n    paintItems();\n  }\n  function valueLabel(days) {\n    var o = OPTIONS.filter(function (x) { return x.days === days; })[0];\n    return o ? o.label : OPTIONS[1].label;\n  }\n  function shortLabel(days) {\n    return days === 0 ? \'só manual\' : \'a cada \' + days + \' dias\';\n  }\n  function lastSavedDate() {\n    try {\n      var o = JSON.parse(localStorage.getItem(KEY_LAST) || \'null\');\n      if (o && /^\\d{4}-\\d{2}-\\d{2}$/.test(o.date || \'\')) {\n        return o.date.slice(8, 10) + \'/\' + o.date.slice(5, 7) + \'/\' + o.date.slice(0, 4);\n      }\n    } catch (e) {}\n    return null;\n  }\n  // Expõe para teste/integração; não é usado pelo jogo.\n  try {\n    globalThis.wlfAutosaveUI = {\n      getDays: getDays, setDays: setDays, OPTIONS: OPTIONS,\n      openPanel: function () { openPanel(null); },\n      scan: function () { scan(); }\n    };\n  } catch (e) {}\n  if (typeof document === \'undefined\' || !document.body) return;\n  try { window.__wlfV8AutosaveUI = true; } catch (e) {}\n\n  function el(tag, cls, text) {\n    var n = document.createElement(tag);\n    if (cls) n.className = cls;\n    if (text != null) n.textContent = text;\n    return n;\n  }\n\n  // ---------- painel de opções (o mesmo da v7) ----------\n  var backdrop = null;\n  var lastOpener = null;\n  function closePanel() {\n    if (backdrop) { backdrop.remove(); backdrop = null; }\n    document.removeEventListener(\'keydown\', onKey, true);\n    if (lastOpener && lastOpener.isConnected && lastOpener.focus) {\n      lastOpener.focus();\n    }\n    lastOpener = null;\n  }\n  function onKey(e) { if (e.key === \'Escape\') { e.stopPropagation(); closePanel(); } }\n  function openPanel(opener) {\n    if (backdrop) return;\n    lastOpener = opener || null;\n    backdrop = el(\'div\', \'wlf-autosave-backdrop\');\n    var card = el(\'div\', \'wlf-autosave-card\');\n    card.setAttribute(\'role\', \'dialog\');\n    card.setAttribute(\'aria-modal\', \'true\');\n    card.setAttribute(\'aria-label\', \'Salvamento automático\');\n\n    var head = el(\'div\', \'wlf-autosave-head\');\n    head.appendChild(el(\'h2\', null, \'Salvamento automático\'));\n    var close = el(\'button\', \'wlf-autosave-close\', \'×\');\n    close.type = \'button\';\n    close.setAttribute(\'aria-label\', \'Fechar\');\n    close.addEventListener(\'click\', closePanel);\n    head.appendChild(close);\n    card.appendChild(head);\n\n    card.appendChild(el(\'p\', \'wlf-autosave-sub\',\n      \'De quanto em quanto tempo de jogo o WLF grava sozinho? \' +\n      \'Salvar menos vezes deixa o jogo mais leve no celular.\'));\n\n    var list = el(\'div\', \'wlf-autosave-options\');\n    list.setAttribute(\'role\', \'radiogroup\');\n    var warn = el(\'p\', \'wlf-autosave-warn\');\n    var last = el(\'p\', \'wlf-autosave-last\');\n\n    function paint() {\n      var cur = getDays();\n      Array.prototype.forEach.call(list.children, function (row) {\n        var on = Number(row.dataset.days) === cur;\n        row.classList.toggle(\'is-on\', on);\n        row.setAttribute(\'aria-checked\', on ? \'true\' : \'false\');\n      });\n      warn.textContent = cur === 0\n        ? \'Atenção: sem salvamento automático, se o jogo fechar sozinho \' +\n          \'(memória do celular) você perde tudo desde o último salvamento manual.\'\n        : \'Se o jogo fechar sozinho (memória do celular), você pode perder \' +\n          \'até \' + cur + \' dias de jogo desde o último salvamento.\';\n      var d = lastSavedDate();\n      last.textContent = d ? \'Último salvamento gravado: \' + d + \' (data do jogo).\' : \'\';\n      last.style.display = d ? \'\' : \'none\';\n      paintItems();\n    }\n\n    OPTIONS.forEach(function (o) {\n      var row = el(\'button\', \'wlf-autosave-option\');\n      row.type = \'button\';\n      row.dataset.days = String(o.days);\n      row.setAttribute(\'role\', \'radio\');\n      var dot = el(\'span\', \'wlf-autosave-dot\');\n      var txt = el(\'span\', \'wlf-autosave-option-txt\', o.label);\n      row.appendChild(dot);\n      row.appendChild(txt);\n      if (o.hint) row.appendChild(el(\'span\', \'wlf-autosave-hint\', o.hint));\n      row.addEventListener(\'click\', function () { setDays(o.days); paint(); });\n      list.appendChild(row);\n    });\n    card.appendChild(list);\n    card.appendChild(warn);\n    card.appendChild(last);\n    card.appendChild(el(\'p\', \'wlf-autosave-note\',\n      \'Fechar ou minimizar o jogo, salvar num slot e começar uma partida \' +\n      \'ao vivo continuam salvando na hora, em qualquer opção.\'));\n\n    backdrop.appendChild(card);\n    backdrop.addEventListener(\'click\', function (e) { if (e.target === backdrop) closePanel(); });\n    document.addEventListener(\'keydown\', onKey, true);\n    document.body.appendChild(backdrop);\n    paint();\n    var on = list.querySelector(\'.is-on\') || close;\n    on.focus();\n  }\n\n  // ---------- itens injetados ----------\n  // Botão-valor que abre o painel; o texto acompanha a config atual.\n  function openButton() {\n    var b = el(\'button\', \'wlf-autosave-open\');\n    b.type = \'button\';\n    b.setAttribute(\'aria-haspopup\', \'dialog\');\n    var val = el(\'span\', null, valueLabel(getDays()));\n    val.setAttribute(\'data-wlf-autosave-value\', \'\');\n    var chev = el(\'span\', \'wlf-autosave-chev\', \'›\');\n    chev.setAttribute(\'aria-hidden\', \'true\');\n    b.appendChild(val);\n    b.appendChild(chev);\n    b.addEventListener(\'click\', function () { openPanel(b); });\n    return b;\n  }\n\n  // Linha nativa das Configurações: mesma estrutura do componente de\n  // linha do jogo (div.wlf-setrow > .wlf-setrow__text(b+hint) +\n  // .wlf-setrow__control), então herda o visual/tema sem CSS novo.\n  function settingsRow() {\n    var row = el(\'div\', \'wlf-setrow wlf-autosave-row\');\n    var text = el(\'div\', \'wlf-setrow__text\');\n    text.appendChild(el(\'b\', null, \'Salvamento automático\'));\n    text.appendChild(el(\'span\', \'t-small c-muted\',\n      \'De quanto em quanto tempo de jogo o WLF grava sozinho.\'));\n    var ctl = el(\'div\', \'wlf-setrow__control\');\n    ctl.appendChild(openButton());\n    row.appendChild(text);\n    row.appendChild(ctl);\n    return row;\n  }\n\n  // Painel "Salvamento" com a linha dentro (estrutura .wlf-panel do jogo).\n  function settingsPanel(kind) {\n    var panel = el(\'section\', \'wlf-panel wlf-autosave-panel\');\n    panel.setAttribute(\'data-wlf-autosave-item\', kind);\n    var head = el(\'div\', \'wlf-sechead\');\n    head.appendChild(el(\'h2\', \'t-section\', \'Salvamento\'));\n    panel.appendChild(head);\n    panel.appendChild(settingsRow());\n    return panel;\n  }\n\n  // Linha rápida do cog (desktop): estrutura .wlf-qsrow do jogo.\n  function quickRow() {\n    var row = el(\'div\', \'wlf-qsrow wlf-autosave-qsrow\');\n    row.setAttribute(\'data-wlf-autosave-item\', \'cog\');\n    row.setAttribute(\'role\', \'group\');\n    row.setAttribute(\'aria-label\', \'Salvamento automático\');\n    var icon = el(\'span\', \'wlf-qsrow__icon\');\n    icon.setAttribute(\'aria-hidden\', \'true\');\n    icon.innerHTML = SAVE_ICON;\n    var words = el(\'span\', \'wlf-qsrow__words\');\n    words.appendChild(el(\'b\', null, \'Salvamento automático\'));\n    words.appendChild(el(\'span\', null, \'Intervalo do autosave\'));\n    var rule = el(\'span\', \'wlf-qsrow__rule\');\n    rule.setAttribute(\'aria-hidden\', \'true\');\n    var ctl = el(\'div\', \'wlf-qsrow__ctl\');\n    ctl.appendChild(openButton());\n    row.appendChild(icon);\n    row.appendChild(words);\n    row.appendChild(rule);\n    row.appendChild(ctl);\n    return row;\n  }\n\n  // Tile do Menu mobile: mesma classe dos itens do jogo\n  // (button.wlf-phonemenu__item, grade ícone+rótulo), no fim da grade,\n  // logo depois de "Configurações" (último item que o jogo monta).\n  function menuTile() {\n    var tile = el(\'button\', \'wlf-phonemenu__item wlf-autosave-tile\');\n    tile.type = \'button\';\n    tile.setAttribute(\'data-wlf-autosave-item\', \'menu\');\n    tile.setAttribute(\'aria-haspopup\', \'dialog\');\n    var icon = el(\'span\');\n    icon.setAttribute(\'aria-hidden\', \'true\');\n    icon.innerHTML = SAVE_ICON;\n    var name = el(\'span\', \'wlf-autosave-tile-name\', \'Salvamento automático\');\n    var val = el(\'span\', \'wlf-autosave-tile-value\', shortLabel(getDays()));\n    val.setAttribute(\'data-wlf-autosave-short\', \'\');\n    tile.appendChild(icon);\n    tile.appendChild(name);\n    tile.appendChild(val);\n    tile.addEventListener(\'click\', function () { openPanel(tile); });\n    return tile;\n  }\n\n  // Atualiza o valor mostrado em todos os itens já injetados.\n  function paintItems() {\n    if (typeof document === \'undefined\' || !document.querySelectorAll) return;\n    var days = getDays();\n    var vals = document.querySelectorAll(\'[data-wlf-autosave-value]\');\n    Array.prototype.forEach.call(vals, function (n) {\n      n.textContent = valueLabel(days);\n    });\n    var shorts = document.querySelectorAll(\'[data-wlf-autosave-short]\');\n    Array.prototype.forEach.call(shorts, function (n) {\n      n.textContent = shortLabel(days);\n    });\n    var opens = document.querySelectorAll(\'.wlf-autosave-open,.wlf-autosave-tile\');\n    Array.prototype.forEach.call(opens, function (n) {\n      n.setAttribute(\'aria-label\', \'Salvamento automático: \' +\n        valueLabel(days).toLowerCase() + \'. Toque para mudar.\');\n    });\n  }\n\n  // Varredura idempotente: injeta onde a âncora existe e o item ainda\n  // não está. Barata o bastante para rodar a cada clique (debounce).\n  function scan() {\n    try {\n      // Resíduo da v7 na mesma sessão (hot-swap): botão flutuante fora.\n      var legacy = document.getElementsByClassName(\'wlf-autosave-btn\');\n      while (legacy.length) legacy[0].remove();\n\n      var quick = document.querySelector(\'.wlf-setq\');\n      var groups = document.querySelector(\'.wlf-setd__groups\');\n      var rows = document.querySelector(\'.wlf-setq__rows\');\n      var menu = document.querySelector(\'.wlf-phonemenu\');\n      // Fora de Menu/Configurações (o caso comum, ex. partida ao vivo):\n      // nada a fazer — custo da varredura fica em 4 querySelector.\n      if (!quick && !groups && !rows && !menu) return;\n\n      // 1) Configurações, aba rápida (a que abre por padrão):\n      //    painel "Salvamento" no fim da 1ª coluna — a mais curta\n      //    (idioma/moeda/salário), visível sem rolar a coluna.\n      if (quick && !quick.querySelector(\'[data-wlf-autosave-item="quick"]\')) {\n        var col = quick.querySelector(\'.wlf-setq__col\');\n        if (col) col.appendChild(settingsPanel(\'quick\'));\n      }\n\n      // 2) Configurações, aba detalhada: painel no fim dos grupos.\n      //    Trocar de seção/buscar pode fazer o React descartar o nó;\n      //    o clique que trocou dispara nova varredura e reinjeta.\n      if (groups && !groups.querySelector(\'[data-wlf-autosave-item="detailed"]\')) {\n        groups.appendChild(settingsPanel(\'detailed\'));\n      }\n\n      // 3) Cog do desktop (configurações rápidas ao lado do menu do jogo).\n      if (rows && !rows.querySelector(\'[data-wlf-autosave-item="cog"]\')) {\n        rows.appendChild(quickRow());\n      }\n\n      // 4) Menu mobile (rede de segurança + atalho de 2 toques):\n      //    tile no fim da grade, depois de "Configurações".\n      if (menu && !menu.querySelector(\'[data-wlf-autosave-item="menu"]\')) {\n        menu.appendChild(menuTile());\n      }\n\n      paintItems();\n    } catch (e) {\n      // Acesso ao autosave nunca pode quebrar o jogo.\n      if (window.console && console.warn) {\n        console.warn(\'[wlf-v8] autosave scan:\', e);\n      }\n    }\n  }\n\n  // Gatilhos sem observer: clique/input com debounce. Cliques que\n  // abrem Menu/Configurações ganham retentativas espaçadas para cobrir\n  // a montagem da folha e o chunk lazy das Configurações (Suspense).\n  var scanTimer = 0;\n  var retryTimers = [];\n  function scheduleScan(withRetries) {\n    window.clearTimeout(scanTimer);\n    scanTimer = window.setTimeout(scan, 90);\n    if (!withRetries) return;\n    retryTimers.forEach(function (t) { window.clearTimeout(t); });\n    retryTimers = [350, 900, 1800].map(function (ms) {\n      return window.setTimeout(scan, ms);\n    });\n  }\n  var OPENERS = \'.wlf-tabbar,.wlf-phonemenu,.wlf-topnav__set,\' +\n    \'.wlf-setq,.wlf-setd,.wlf-setq__rows,.wlf-mpanel\';\n  document.addEventListener(\'click\', function (e) {\n    var t = e.target;\n    var opener = t && t.closest && t.closest(OPENERS);\n    scheduleScan(!!opener);\n  }, true);\n  // Busca da aba detalhada re-renderiza os grupos a cada tecla.\n  document.addEventListener(\'input\', function (e) {\n    var t = e.target;\n    if (t && t.closest && t.closest(\'.wlf-setd\')) scheduleScan(false);\n  }, true);\n  scan();\n  window.setTimeout(scan, 1500);\n\n  // ---------- overlay "Salvando automaticamente…" ----------\n  // Igual ao da v7 (reusa .wlf-savestate do jogo, atraso anti-piscada,\n  // mínimo 650ms, "Salvo" só com confirmação do main), mas a pill fica\n  // no canto superior direito (CSS), pequena e temporária — nada\n  // permanente sobre o conteúdo, sem cobrir campinho nem tabbar.\n  var pill = null, active = 0, savedOk = false, showTimer = 0, hideTimer = 0, shownAt = 0;\n  function buildPill() {\n    pill = el(\'div\', \'wlf-savestate is-busy wlf-autosave-state\');\n    pill.setAttribute(\'role\', \'status\');\n    pill.setAttribute(\'aria-live\', \'polite\');\n    pill.setAttribute(\'aria-atomic\', \'true\');\n    var icon = el(\'span\', \'wlf-savestate__icon\', \'●\');\n    icon.setAttribute(\'aria-hidden\', \'true\');\n    var label = el(\'span\', \'wlf-savestate__label wlf-autosave-label\', \'Salvando automaticamente…\');\n    var bar = el(\'span\', \'wlf-savestate__bar\');\n    bar.setAttribute(\'aria-hidden\', \'true\');\n    bar.appendChild(el(\'i\'));\n    pill.appendChild(icon);\n    pill.appendChild(label);\n    pill.appendChild(bar);\n    pill.style.display = \'none\';\n    document.body.appendChild(pill);\n    return pill;\n  }\n  function showPill(forced) {\n    if (!pill) buildPill();\n    // O overlay de slot do jogo já está na tela: não duplicar.\n    if (document.querySelector(\'.wlf-savestate:not(.wlf-autosave-state)\')) return;\n    pill.classList.remove(\'is-done\');\n    pill.classList.add(\'is-busy\');\n    pill.querySelector(\'.wlf-autosave-label\').textContent =\n      forced ? \'Salvando…\' : \'Salvando automaticamente… não feche o jogo\';\n    pill.style.display = \'\';\n    shownAt = performance.now();\n  }\n  function hidePill() {\n    if (!pill || pill.style.display === \'none\') return;\n    var wait = Math.max(0, 650 - (performance.now() - shownAt));\n    clearTimeout(hideTimer);\n    hideTimer = setTimeout(function () {\n      if (active > 0) return; // outra escrita começou\n      if (savedOk) {\n        pill.classList.remove(\'is-busy\');\n        pill.classList.add(\'is-done\');\n        pill.querySelector(\'.wlf-autosave-label\').textContent = \'Salvo\';\n        hideTimer = setTimeout(function () { pill.style.display = \'none\'; }, 900);\n      } else {\n        pill.style.display = \'none\';\n      }\n    }, wait);\n  }\n  window.addEventListener(\'wlf:save\', function (e) {\n    var phase = e.detail && e.detail.phase;\n    if (phase === \'start\') {\n      if (active === 0) savedOk = false;\n      active++;\n      clearTimeout(hideTimer);\n      clearTimeout(showTimer);\n      var delay = e.detail.forced ? 700 : 200;\n      showTimer = setTimeout(function () { if (active > 0) showPill(!!e.detail.forced); }, delay);\n    } else if (phase === \'saved\') {\n      savedOk = true;\n    } else if (phase === \'end\') {\n      active = Math.max(0, active - 1);\n      if (active === 0) { clearTimeout(showTimer); hidePill(); }\n    }\n  });\n})();\n// === WLF v8: autosave nas Configuracoes/Menu (fim) ===\n\n// === WLF v8: tatica/campinho FM Touch ===\n// WLF v8 — Frente tática/campinho (entrada.js, bloco aditivo).\n//\n// O que faz, só na página de tática (.wlf-tacpage) em landscape baixo:\n// 1. Encurta o nome da ficha para o sobrenome ("Douglas Luiz" -> "Luiz",\n//    "D. Silva" -> "Silva", partículas ficam: "João de Souza" ->\n//    "de Souza"), guardando o texto original em data-wlf-v8-nome e no\n//    title. Só troca o texto do nó de nome (.wlf-token__nametxt ou\n//    .wlf-token__name-action); clique no nome, arrasto e dropdown de\n//    função continuam sendo os handlers originais do jogo.\n//    Limite honesto: o DOM da ficha traz name=yr(player.name) (nome\n//    curto do jogo) e o nome completo só vai para tooltip interno —\n//    se yr() já entregar só o primeiro nome, não há sobrenome para\n//    extrair aqui e o JS mantém o texto (a ficha maior do CSS mostra\n//    o nome inteiro mesmo assim). Sobrenome garantido exige rebuild\n//    expondo fullName na ficha.\n// 2. Selo de posição (.wlf-v8-pos): na ficha gauge o jogo não renderiza\n//    a posição; o JS lê o texto do .wlf-posbadge da linha do mesmo\n//    jogador no elenco (.wlf-tac__squadplate tr[data-player-id]) e\n//    pendura o selo no token. Sem linha correspondente, sem selo.\n// 3. Classe de borda (wlf-v8-edge-l/r) para ala colado na lateral a\n//    ficha deslocar para dentro em vez de clipar (ver correcoes.css).\n// 4. Botão "Ampliar campinho"/"Voltar" no rail da placa (placa única):\n//    alterna .wlf-v8-big na grade da tática. Nada é removido do DOM;\n//    barra de instruções e elenco só escondem até voltar.\n//\n// Segurança de runtime (mesmo padrão do scroller-fix v7): IIFE com\n// trava de instalação dupla, MutationObserver só childList com\n// debounce + idle, varredura restrita à .wlf-tacpage, try/catch por\n// passada, nenhuma leitura de layout (sem getBoundingClientRect) —\n// posição da ficha vem do style.left inline em % que o jogo escreve.\n// As escritas são idempotentes (texto/classe/selo só mudam se\n// diferirem), então a própria mutação não gera loop útil: a passada\n// seguinte não encontra nada para mudar.\n(function () {\n  \'use strict\';\n  if (window.__wlfV8Tatica) return;\n\n  var paisagemBaixa = window.matchMedia(\n    \'(orientation:landscape) and (max-height:560px)\');\n  var PARTICULAS = { de: 1, da: 1, do: 1, das: 1, dos: 1, del: 1, di: 1, la: 1, le: 1, van: 1, von: 1 };\n\n  function sobrenome(texto) {\n    var limpo = String(texto || \'\').replace(/\\s+/g, \' \').trim();\n    if (!limpo) return limpo;\n    var partes = limpo.split(\' \');\n    if (partes.length === 1) return limpo;\n    var ultimo = partes[partes.length - 1];\n    var penultimo = partes[partes.length - 2].toLowerCase().replace(/\\.$/, \'\');\n    if (PARTICULAS[penultimo] && partes.length >= 3) {\n      return partes[partes.length - 2] + \' \' + ultimo;\n    }\n    return ultimo;\n  }\n\n  function posicoesDoElenco(pagina) {\n    var mapa = {};\n    var linhas = pagina.querySelectorAll(\n      \'.wlf-tac__squadplate [data-player-id]\');\n    for (var i = 0; i < linhas.length; i++) {\n      var id = linhas[i].getAttribute(\'data-player-id\');\n      var selo = linhas[i].querySelector(\'.wlf-posbadge\');\n      if (id && selo && !(id in mapa)) {\n        mapa[id] = selo.textContent.replace(/\\s+/g, \' \').trim();\n      }\n    }\n    return mapa;\n  }\n\n  function tratarToken(token, posicoes) {\n    // 1. sobrenome legível\n    var nomeEl = token.querySelector(\n      \'.wlf-token__nm .wlf-token__nametxt,\' +\n      \'.wlf-token__nm .wlf-token__name-action\');\n    if (nomeEl) {\n      var atual = nomeEl.textContent;\n      var original = nomeEl.getAttribute(\'data-wlf-v8-nome\');\n      // React re-renderizou com outro jogador: texto novo manda.\n      if (!original || (atual !== original && atual !== sobrenome(original))) {\n        original = atual;\n        nomeEl.setAttribute(\'data-wlf-v8-nome\', original);\n      }\n      var curto = sobrenome(original);\n      if (atual !== curto) nomeEl.textContent = curto;\n      var caixa = token.querySelector(\'.wlf-token__nm\');\n      if (caixa) {\n        if (caixa.getAttribute(\'title\') !== original) {\n          caixa.setAttribute(\'title\', original);\n        }\n        var numero = caixa.querySelector(\'.wlf-token__no\');\n        var total = curto.length + (numero ? numero.textContent.length + 1 : 0);\n        caixa.classList.toggle(\'wlf-v8-long\', total > 11);\n      }\n    }\n    // 2. selo de posição\n    var id = token.getAttribute(\'data-player-id\');\n    var pos = id ? posicoes[id] : null;\n    var selo = token.querySelector(\':scope > .wlf-v8-pos\');\n    if (pos) {\n      if (!selo) {\n        selo = document.createElement(\'span\');\n        selo.className = \'wlf-v8-pos\';\n        selo.setAttribute(\'aria-hidden\', \'true\');\n        token.appendChild(selo);\n      }\n      if (selo.textContent !== pos) selo.textContent = pos;\n    } else if (selo) {\n      selo.remove();\n    }\n    // 3. borda lateral (style.left inline em % escrito pelo jogo)\n    var esquerda = parseFloat(token.style.left);\n    if (!isNaN(esquerda)) {\n      token.classList.toggle(\'wlf-v8-edge-l\', esquerda <= 12);\n      token.classList.toggle(\'wlf-v8-edge-r\', esquerda >= 88);\n    }\n  }\n\n  function garantirBotao(tatica) {\n    var placas = tatica.querySelectorAll(\':scope > .wlf-tac__plate\');\n    if (placas.length !== 1 || tatica.classList.contains(\'has-panel\')) return;\n    var placa = placas[0];\n    var botao = placa.querySelector(\':scope > .wlf-v8-expand\');\n    if (!botao) {\n      botao = document.createElement(\'button\');\n      botao.type = \'button\';\n      botao.className = \'wlf-v8-expand\';\n      botao.addEventListener(\'click\', function (ev) {\n        ev.stopPropagation();\n        tatica.classList.toggle(\'wlf-v8-big\');\n        sincronizarBotao(tatica, botao);\n      });\n      placa.appendChild(botao);\n    }\n    sincronizarBotao(tatica, botao);\n  }\n\n  function sincronizarBotao(tatica, botao) {\n    var texto = tatica.classList.contains(\'wlf-v8-big\')\n      ? \'Voltar\' : \'Ampliar campinho\';\n    if (botao.textContent !== texto) botao.textContent = texto;\n  }\n\n  function varrer() {\n    if (!paisagemBaixa.matches) return;\n    try {\n      var paginas = document.querySelectorAll(\'.wlf-mobile .wlf-tacpage\');\n      for (var p = 0; p < paginas.length; p++) {\n        var posicoes = posicoesDoElenco(paginas[p]);\n        var tokens = paginas[p].querySelectorAll(\n          \'.wlf-tac__board .wlf-token.is-card.is-gauge\');\n        for (var i = 0; i < tokens.length; i++) tratarToken(tokens[i], posicoes);\n        var grades = paginas[p].querySelectorAll(\'.wlf-tac\');\n        for (var g = 0; g < grades.length; g++) garantirBotao(grades[g]);\n      }\n    } catch (e) { /* nunca quebrar o jogo por causa da ficha */ }\n  }\n\n  var timer = 0;\n  function agendar() {\n    if (timer) return;\n    timer = setTimeout(function () {\n      timer = 0;\n      if (window.requestIdleCallback) {\n        window.requestIdleCallback(varrer, { timeout: 400 });\n      } else {\n        varrer();\n      }\n    }, 120);\n  }\n\n  function ligar() {\n    varrer();\n    var observador = new MutationObserver(agendar);\n    observador.observe(document.body, { childList: true, subtree: true });\n    paisagemBaixa.addEventListener(\'change\', agendar);\n  }\n\n  if (document.readyState === \'loading\') {\n    document.addEventListener(\'DOMContentLoaded\', ligar);\n  } else {\n    ligar();\n  }\n\n  window.__wlfV8Tatica = { scan: varrer, sobrenome: sobrenome, version: 8 };\n})();\n'

MOBILE_CSS = "/* ============================================================================\n   WLF — mobile.css v3 (Frente 2: UX mobile horizontal)\n   Substitui o mobile.css atual via patch de deploy. Sem rebuild.\n   ----------------------------------------------------------------------------\n   Diagnóstico que guia esta camada (verificado no build, ver ux-mobile.md):\n   o shell é escolhido por largura (min-width:768px => .wlf-desktop).\n   Um iPhone em horizontal (~800-900 x ~390-430) cai no shell DESKTOP:\n   tokens de desktop (botão 32px, campo 30px, linha de tabela 24px,\n   fonte de seção 9px), topnav de 68px que quebra em 2 linhas abaixo de\n   960px, sidebar de 232/284px nas skins laterais e grades com mínimos\n   maiores que a tela (ex.: .wlf-tac com coluna de 448px).\n   A v2 encolhia ainda mais (ctl-lg 36px, fonte 13px, topnav 43px).\n   A v3 faz o contrário: devolve tamanhos de telefone (alvo ~44px,\n   fonte essencial >=12px) e gasta a altura curta com rolagem de\n   conteúdo, não com chrome apertado.\n   Só seletores verificados no main-*.css / main-*.js / chunk de setup.\n   !important é usado onde o CSS principal (injetado depois no <head>\n   pelo preload do Vite) venceria por ordem com a mesma especificidade.\n   ============================================================================ */\n\nhtml{background:#0d1013;-webkit-text-size-adjust:100%}\nbody{overscroll-behavior:none}\nbutton,a{touch-action:manipulation;-webkit-tap-highlight-color:transparent}\n\n/* ---------- retrato estreito (legado v2, mantido) ---------- */\n@media(max-width:767px){\n .ntv{padding-inline:5px!important}\n .ntv section>div:first-of-type{background-size:100% 100%,auto 100%!important}\n .ntv section>div:first-of-type>div:nth-child(2){width:65%!important}\n .ntv section>div:nth-of-type(2){grid-template-columns:1fr!important}\n .ntv section>div{overflow-wrap:anywhere}\n .ntv .r{gap:5px!important}\n}\n\n/* ============================================================================\n   1. TOKENS DE TELEFONE EM HORIZONTAL\n   Vale para o shell desktop (>=768px de largura) e para o shell mobile\n   (iPhone menor em horizontal, <768px). Altura curta é a restrição.\n   ============================================================================ */\n@media (orientation:landscape) and (max-height:560px) and (max-width:1200px){\n html,body,#root{max-width:100%;overflow-x:clip!important;overscroll-behavior-x:none}\n body{margin:0}\n html:root,.wlf-app,.wlf-shell,.wlf-setup,.wlf-main-menu{\n  /* respiro */\n  --gutter:12px!important;--gap-section:10px!important;--gap-block:8px!important;\n  --pad-panel:12px!important;--pad-read:12px!important;\n  --space-12:32px;--space-8:20px;--space-6:16px;--space-4:12px;\n  --space-3:10px;--space-2:8px;--space-1:4px;\n  /* fontes: nada essencial abaixo de 12px */\n  --fs-title:20px;--lh-title:24px;--fs-figure:24px;--lh-figure:28px;\n  --fs-body:14px;--lh-body:20px;--fs-small:12.5px;--lh-small:17px;\n  --fs-nav:13.5px;--fs-button:14px;--fs-number:14px;--lh-number:18px;\n  --fs-section:12px;--lh-section:15px;--fs-reading:15px;--fs-stat:17px;\n  --type-9:12px;--type-9-lh:15px;--type-11:12.5px;--type-11-lh:16px;\n  --type-12:13px;--type-12-lh:16px;--type-13:14px;--type-13-lh:19px;\n  --role-section:12px;--role-colhead:12px;--role-secondary:12.5px;\n  --role-small:13px;--role-button:14px;--role-body:14px;--role-strong:14px;\n  --role-number:14px;--role-nav:14px;--role-subhead:15px;--role-reading:15px;\n  /* alvos de toque ~44px (primário 48px) */\n  --ctl-sm:40px;--ctl-md:44px;--ctl-lg:48px;\n  --h-button:48px;--px-button:18px;--h-iconbutton:44px;--ic:20px;\n  --h-choice:44px;--px-choice:14px;--h-tab:44px;--h-field:48px;\n  --h-row:52px;--h-trow:40px;--size-row:40px;--size-row-head:40px;\n  --size-row-two:48px;--size-list:44px;--size-list-two:52px;\n  --touch-target:44px;--row-touch:52px;--row-compact:44px;\n  /* chrome do shell */\n  --h-topnav:54px!important;--h-secrow:44px!important;--h-ticker:24px!important;\n  --h-nav:56px!important;--h-strip:24px!important;\n  --w-sidebar:176px!important;--w-siderail:68px!important;--w-sidepanel:168px!important;\n  /* colunas/grades internas */\n  --col-s:240px;--col-m:300px;--col-l:380px;\n  --boxes-cell-w:284px;--boxes-cell-h:184px;\n  --scroll-bar:6px;\n  --dvh100:100dvh!important;--dvw100:100vw!important}\n\n /* ==========================================================================\n    2. SHELL DESKTOP EM HORIZONTAL (o caso do Patrick: 800-900px)\n    Topnav em 2 linhas (comportamento <960px do próprio jogo), mas com\n    alvos de 44px: linha 1 = voltar/avançar, escudo, busca, sino, menu,\n    data, atalho e o botão primário (Continuar) no canto do polegar\n    direito; linha 2 = todas as seções, sem esconder nada em \"Mais\".\n    ========================================================================== */\n .wlf-desktop.wlf-shell{height:100dvh!important;min-height:0!important;overflow:hidden!important}\n .wlf-desktop .wlf-topnav{\n  flex-wrap:wrap!important;height:auto!important;min-height:54px;\n  row-gap:4px!important;column-gap:6px!important;\n  padding:4px max(10px,env(safe-area-inset-right)) 4px max(10px,env(safe-area-inset-left))!important;\n  --h-bar:44px;--b-h:44px;--h-button:48px;--h-iconbutton:44px;--h-field:44px;\n  --fs-button:14px;--fs-body:14px;--fs-small:12.5px}\n .wlf-desktop .wlf-topnav .wlf-b{min-height:44px}\n .wlf-desktop .wlf-topnav__arrows .wlf-b--icon,\n .wlf-desktop .wlf-topnav__end .wlf-b--icon{min-width:44px!important;width:44px!important;height:44px!important}\n .wlf-desktop .wlf-topnav__crest{min-width:44px!important;height:44px!important;padding-inline:4px!important}\n .wlf-desktop .wlf-gsearch{min-width:44px!important;height:44px!important}\n .wlf-desktop .wlf-gsearch__field{height:44px!important}\n .wlf-desktop .wlf-gsearch__field input{font-size:16px!important} /* sem zoom do iOS */\n .wlf-desktop .wlf-topnav__date{min-height:44px;padding-inline:8px!important}\n .wlf-desktop .wlf-topnav__date b{font-size:13px!important}\n .wlf-desktop .wlf-topnav__date>span{font-size:12px!important}\n .wlf-desktop .wlf-topnav__quick{min-height:44px;padding-inline:12px!important;font-size:13.5px!important}\n /* botão primário: grande, canto direito, alcançável */\n .wlf-desktop .wlf-topnav__go .wlf-b{\n  min-height:48px!important;min-width:118px!important;padding-inline:18px!important;\n  font-size:15px!important}\n .wlf-desktop .wlf-topnav__golines small{font-size:12px!important}\n /* linha 2: seções */\n .wlf-desktop .wlf-topnav__tabs{\n  order:3;flex:1 1 100%!important;justify-content:space-between;gap:4px!important;\n  min-width:0}\n .wlf-desktop .wlf-topnav__tab{\n  flex:1 1 0!important;justify-content:center;height:44px!important;min-height:44px;\n  padding-inline:8px!important;font-size:13.5px!important;white-space:nowrap;\n  overflow:hidden;text-overflow:ellipsis}\n /* skins com sidebar: sem abas, topnav volta a 1 linha */\n .wlf-desktop[data-side] .wlf-topnav{flex-wrap:nowrap!important;height:54px!important;padding-block:5px!important}\n .wlf-sidebar{\n  top:54px!important;bottom:24px!important;width:var(--w-side)!important;\n  padding-left:env(safe-area-inset-left)}\n .wlf-desktop:not(:has(>footer.wlf-topnav__foot))>.wlf-sidebar{bottom:0!important}\n .wlf-sidebar__list,.wlf-sidebar__panel{padding:8px!important;gap:4px!important}\n .wlf-sidebar__head,.wlf-sidebar__row,.wlf-sidebar__foot{\n  min-height:44px!important;--b-h:44px;font-size:13.5px!important}\n .wlf-sidebar__row.is-sub{min-height:40px!important;--b-h:40px;font-size:12.5px!important}\n .wlf-sidebar__rail{width:var(--w-siderail)!important}\n .wlf-sidebar[data-thin] .wlf-sidebar__head{min-height:48px!important}\n /* subpáginas da seção: faixa rolável com alvos de 44px */\n .wlf-secrow{\n  height:44px!important;gap:8px!important;\n  padding-inline:max(12px,env(safe-area-inset-left)) max(12px,env(safe-area-inset-right))!important}\n .wlf-desktop[data-side]>.wlf-secrow{padding-left:calc(var(--w-side) + 12px)!important}\n .wlf-secrow__pages{overflow-x:auto!important;scrollbar-width:none;-webkit-overflow-scrolling:touch}\n .wlf-secrow__pages::-webkit-scrollbar{display:none}\n .wlf-secrow__item{height:44px!important;padding-inline:12px!important;font-size:13px!important}\n .wlf-secrow__pins{max-width:34%!important}\n /* ticker: faixa fina no rodapé, respeitando a safe-area */\n .wlf-topnav__foot{\n  height:calc(24px + env(safe-area-inset-bottom))!important;\n  padding-bottom:env(safe-area-inset-bottom);font-size:12.5px}\n .wlf-desktop[data-side]>.wlf-topnav__foot.is-top{padding-left:var(--w-side)!important}\n /* conteúdo: rolagem vertical da página; painéis rolam por dentro */\n .wlf-desktop .wlf-shell__content{\n  flex:1 1 0;min-height:0;min-width:0;\n  padding:10px max(12px,env(safe-area-inset-right)) 10px max(12px,env(safe-area-inset-left))!important}\n .wlf-desktop .wlf-shell__content.has-sidebar{padding-left:calc(var(--w-side) + 12px)!important}\n .wlf-desktop .wlf-page{\n  flex:1 1 0;min-height:0;gap:10px!important;\n  overflow-x:hidden!important;overflow-y:auto!important;\n  overscroll-behavior:contain;-webkit-overflow-scrolling:touch;\n  padding-bottom:max(6px,env(safe-area-inset-bottom))}\n .wlf-desktop .wlf-page>*{flex:none;min-width:0}\n /* telas que precisam de altura fixa (campo, palco, partida) mantêm flex */\n .wlf-desktop .wlf-page>:is(.wlf-boxes,.wlf-pp__body,.wlf-searchpage,.wlf-talkpage,.wlf-fx,.wlf-mx,.wlf-tac){\n  flex:1 1 0;min-height:0}\n .wlf-pagehead{gap:6px 10px!important;padding-block:2px!important}\n .wlf-pagehead h1{font-size:19px!important;line-height:1.15!important}\n .wlf-trail{top:0!important;padding-block:6px!important}\n .wlf-panel{padding:12px!important}\n .wlf-sechead{min-height:36px!important;margin-bottom:8px!important;gap:8px!important}\n .wlf-desktop .wlf-page .wlf-panel>.wlf-panel__body{\n  overflow-x:hidden;overflow-y:auto;overscroll-behavior:contain;\n  -webkit-overflow-scrolling:touch;max-height:min(68dvh,560px)}\n .wlf-desktop .wlf-page .wlf-panel>.wlf-panel__body.wlf-tablewrap{overflow-x:auto!important}\n\n /* grades: empilhar/rolar em vez de apertar */\n .wlf-desktop .wlf-page :is(.wlf-split,.wlf-grid2,.wlf-mailpage,.wlf-office__talks,.wlf-social){\n  overflow:visible!important;grid-template-rows:none!important;align-items:start}\n .wlf-desktop .wlf-page :is(.wlf-split,.wlf-grid2,.wlf-mailpage,.wlf-office__talks,.wlf-social)>*{\n  min-height:0;max-height:none!important;overflow:visible!important}\n .wlf-split,.wlf-grid2,.wlf-office__talks,.wlf-mailpage,.wlf-social{gap:10px!important}\n .wlf-grid2{grid-template-columns:repeat(2,minmax(0,1fr))!important}\n .wlf-split{grid-template-columns:minmax(0,1fr)!important}\n .wlf-desktop .wlf-social{grid-template-columns:minmax(0,1fr) 248px!important}\n .wlf-fx{grid-template-columns:minmax(0,1fr) 224px!important;gap:10px!important}\n .wlf-mx{grid-template-columns:176px minmax(0,1fr) 216px!important;gap:10px!important}\n .wlf-talkpage{grid-template-columns:minmax(180px,1fr) minmax(0,3fr) minmax(190px,1.1fr)!important;gap:8px!important}\n .wlf-searchpage{grid-template-columns:minmax(0,1fr) minmax(272px,320px)!important;gap:10px!important}\n /* grades com mínimo maior que a tela: rolagem horizontal com encaixe,\n    em vez de espremer colunas até quebrar (táticas 448px, perfil 296+290px) */\n .wlf-tac{\n  overflow-x:auto!important;overflow-y:hidden!important;\n  -webkit-overflow-scrolling:touch;scroll-snap-type:x proximity;\n  grid-template-columns:300px 300px 344px!important;gap:10px!important;\n  padding-bottom:6px}\n .wlf-tac:not(.is-single):not(.is-one){grid-template-columns:300px 300px 344px!important}\n .wlf-tac>.wlf-panel{scroll-snap-align:start}\n .wlf-pp__body{\n  overflow-x:auto!important;-webkit-overflow-scrolling:touch;\n  scroll-snap-type:x proximity;\n  grid-template-columns:272px minmax(352px,1fr) 272px!important;gap:10px!important;\n  padding-bottom:6px}\n .wlf-pp__body>*{scroll-snap-align:start;min-height:0}\n /* elenco: campo menor + lista ao lado, página rola */\n .wlf-squad__main{\n  --board-w:264px!important;\n  grid-template-columns:auto minmax(300px,1fr)!important;gap:10px!important}\n .wlf-squad__pitch{width:calc(var(--board-w) + 24px)!important}\n /* dashboard (boxes posicionados por JS): palco rola, cabeçalhos tocáveis */\n .wlf-boxes__stage{overflow-y:auto!important;-webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-boxes__chooser{margin-bottom:8px!important}\n .wlf-box__head{min-height:40px!important}\n .wlf-box__body{overflow-y:auto;-webkit-overflow-scrolling:touch}\n\n /* ==========================================================================\n    3. SHELL MOBILE EM HORIZONTAL (largura <768px: iPhones menores)\n    Já tem tabbar inferior; só compactar a altura e garantir os alvos.\n    ========================================================================== */\n .wlf-mobile .wlf-shell__content{\n  padding:8px max(12px,env(safe-area-inset-right))\n    calc(56px + 24px + 10px + env(safe-area-inset-bottom))\n    max(12px,env(safe-area-inset-left))!important}\n .wlf-tabbar{padding-inline:env(safe-area-inset-left) env(safe-area-inset-right)}\n .wlf-tabbar__strip{height:24px!important;font-size:12.5px}\n .wlf-tabbar__items{min-height:56px}\n .wlf-tab-item{min-height:56px!important;font-size:12px!important;padding-block:4px}\n .wlf-tab-go{min-height:56px!important;font-size:12.5px!important}\n .wlf-phonemenu{grid-template-columns:repeat(4,minmax(0,1fr))!important;gap:8px!important}\n .wlf-phonemenu__item{min-height:56px!important;font-size:13.5px!important}\n\n /* ==========================================================================\n    4. BOTÕES, CONTROLES E FORMULÁRIOS\n    ========================================================================== */\n .wlf-btn{min-height:48px!important;height:auto!important;padding:10px 18px!important;font-size:14px!important}\n .wlf-b{min-height:44px}\n .wlf-b--sm{min-height:40px!important;--b-h:40px;padding-inline:12px!important;font-size:13px!important}\n .wlf-b--main{min-height:48px!important;font-size:15px!important;padding-inline:20px!important}\n .wlf-choice{min-height:44px!important;height:auto!important;padding:10px 14px!important;font-size:14px!important}\n .wlf-seg{overflow-x:auto!important;-webkit-overflow-scrolling:touch;scrollbar-width:none}\n .wlf-seg::-webkit-scrollbar{display:none}\n .wlf-seg__item{min-height:44px!important;height:auto!important;padding:10px 14px!important;font-size:13.5px!important;flex:none}\n .wlf-panel .wlf-seg__item,.wlf-seg--sm .wlf-seg__item{min-height:40px!important;font-size:13px!important}\n .wlf-field{min-height:48px!important;height:auto!important;padding-block:6px!important}\n .wlf-field input{font-size:16px!important} /* evita zoom automático do iOS */\n .wlf-input input,.wlf-input select,.wlf-input textarea,\n .wlf-app input[type=text],.wlf-app input[type=search],.wlf-app input[type=number],\n .wlf-app input[type=email],.wlf-app input[type=password],.wlf-app input[type=tel],\n .wlf-app input[type=url],.wlf-app select,.wlf-app textarea{font-size:16px!important}\n .wlf-app select,.wlf-dropdown{min-height:48px!important;height:auto!important;font-size:14px!important}\n .wlf-app textarea{min-height:72px}\n .wlf-filters{gap:8px!important;padding-block:6px 10px!important}\n .wlf-choices{gap:8px!important}\n .wlf-check{min-width:44px!important;min-height:44px!important;font-size:14px!important}\n .wlf-switch{min-width:52px;min-height:44px;align-items:center}\n .wlf-switchrow,.wlf-setrow{min-height:52px!important;gap:10px!important;padding-block:8px!important}\n .wlf-range{min-height:44px}\n .wlf-stepper{gap:8px!important}\n .wlf-stepper .wlf-b,.wlf-valstep button{min-width:44px!important;min-height:44px!important}\n .wlf-row{min-height:52px!important}\n .wlf-task{min-height:52px!important}\n .wlf-prow{min-height:48px}\n .wlf-benchrow{min-height:48px!important}\n .wlf-actstack .wlf-btn,.wlf-actstack .wlf-b--main{width:100%}\n\n /* ==========================================================================\n    5. TABELAS (elenco, classificação, transferências, calendário)\n    Rolagem dentro do painel, cabeçalho fixo, 1ª coluna fixa,\n    sombra nas bordas indicando que há mais colunas.\n    ========================================================================== */\n .wlf-tablewrap{\n  overflow:auto!important;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain;scrollbar-width:thin;\n  background:\n   linear-gradient(to right,var(--plate) 30%,transparent) left center/28px 100% no-repeat local,\n   linear-gradient(to left,var(--plate) 30%,transparent) right center/28px 100% no-repeat local,\n   radial-gradient(farthest-side at 0 50%,rgba(0,0,0,.38),transparent) left center/14px 100% no-repeat scroll,\n   radial-gradient(farthest-side at 100% 50%,rgba(0,0,0,.38),transparent) right center/14px 100% no-repeat scroll}\n .wlf-table{--t-cell-x:8px;--t-head-h:40px;--t-row-h:40px;--t-group-gap:18px}\n .wlf-panel .wlf-table{--t-cell-x:8px}\n .wlf-table th{height:40px!important;font-size:12px!important;padding-inline:8px!important}\n .wlf-table td{height:40px!important;font-size:14px!important;padding-inline:8px!important}\n .wlf-table td.team{font-size:14px!important;min-width:132px}\n .wlf-table th.pos,.wlf-table td.pos{width:40px!important;min-width:40px!important}\n .wlf-tablewrap .wlf-table>thead th,\n .wlf-panel__body>.wlf-table>thead th{\n  position:sticky!important;top:0;z-index:3;background:var(--plate)}\n .wlf-tablewrap .wlf-table :is(th,td):first-child{\n  position:sticky;left:0;z-index:2;background:var(--plate);\n  box-shadow:6px 0 8px -6px rgba(0,0,0,.45)}\n .wlf-tablewrap .wlf-table>thead th:first-child{z-index:4}\n .wlf-table tr.me>td:first-child{background:color-mix(in srgb,var(--foot) 14%,var(--plate))}\n .wlf-sortbtn{min-height:40px!important;padding-block:8px!important}\n .wlf-namecell{font-size:14px!important}\n .wlf-posbadge{min-width:36px;min-height:28px;font-size:12px!important}\n .mobile-pager{\n  display:flex;position:sticky;top:0;z-index:5;align-items:center;\n  justify-content:space-between;gap:8px;background:var(--plate,#171b20);\n  padding:4px 6px;font-size:12.5px}\n .mobile-pager button{\n  min-height:44px!important;min-width:104px;padding:8px 14px;\n  background:#264468;color:#fff;border:0;border-radius:8px;font-size:14px}\n .mobile-pager button:disabled{opacity:.38}\n .mobile-pager__track{flex:1;height:4px;border-radius:2px;background:rgba(255,255,255,.16);overflow:hidden}\n .mobile-pager__fill{display:block;height:100%;background:var(--foot,#00e676)}\n\n /* ==========================================================================\n    6. MODAIS, DIÁLOGOS, MENUS E FOLHAS\n    Quase tela cheia em horizontal, corpo rolável, ações grandes no rodapé.\n    ========================================================================== */\n .wlf-modal,.wlf-sheetlayer,.wlf-dialoglayer{\n  padding:8px max(10px,env(safe-area-inset-right))\n    max(8px,env(safe-area-inset-bottom)) max(10px,env(safe-area-inset-left))!important;\n  align-items:center!important}\n .wlf-modal__box{\n  width:min(100%,980px)!important;max-width:100%!important;\n  max-height:calc(100dvh - 16px)!important}\n .wlf-modal__box--sm{max-width:min(560px,100%)!important}\n .wlf-modal__box--md{max-width:min(720px,100%)!important}\n .wlf-sheet{\n  width:min(100%,860px);max-height:calc(100dvh - 16px)!important;\n  padding-bottom:env(safe-area-inset-bottom)}\n .wlf-sheet__body,.wlf-modal__body{\n  overflow-y:auto!important;-webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-modal__head,.wlf-sheet__head{padding:12px 14px 8px!important}\n .wlf-modal__foot{\n  padding:10px 14px max(12px,env(safe-area-inset-bottom))!important;gap:10px!important}\n .wlf-modal__foot>.wlf-btn,.wlf-dialog__actions>.wlf-btn{\n  flex:1 1 160px;min-height:52px!important;font-size:15px!important}\n .wlf-dialog{\n  width:min(560px,100%)!important;max-height:calc(100dvh - 16px);\n  overflow-y:auto;-webkit-overflow-scrolling:touch;\n  padding:18px!important;gap:14px!important}\n .wlf-layer [role=dialog],dialog{\n  max-height:calc(100dvh - 16px)!important;max-width:calc(100vw - 20px)!important;\n  overflow-y:auto;-webkit-overflow-scrolling:touch}\n .wlf-menu{max-width:calc(100vw - 16px)!important;max-height:calc(100dvh - 16px);overflow-y:auto;-webkit-overflow-scrolling:touch}\n .wlf-menu__row{min-height:48px!important;padding-inline:14px!important;font-size:14px!important}\n .wlf-menu__row.is-sub{min-height:44px!important;font-size:13px!important}\n .wlf-menu__search .wlf-field{min-height:44px!important}\n .wlf-droplayer{max-height:calc(100dvh - 16px)}\n .wlf-toasthost{bottom:calc(34px + env(safe-area-inset-bottom))!important;padding-inline:max(16px,env(safe-area-inset-left)) max(16px,env(safe-area-inset-right))!important}\n .wlf-toast{min-height:48px;font-size:14px!important}\n .wlf-tip__bubble{font-size:13px!important;max-width:min(340px,calc(100vw - 24px))}\n\n /* ==========================================================================\n    7. PARTIDA AO VIVO / ENTRADA / TELEFONE DO JOGO\n    ========================================================================== */\n .wlf-entry{padding:8px max(12px,env(safe-area-inset-right)) max(8px,env(safe-area-inset-bottom)) max(12px,env(safe-area-inset-left))!important}\n .wlf-entry__sheet{width:min(100%,1240px)!important;max-height:100%!important}\n .wlf-entry__pbtn{min-height:48px!important;padding-inline:16px!important;font-size:14px!important}\n .wlf-entry__oppclear.wlf-entry__pbtn{min-height:44px!important}\n .wlf-matchmgr__scroll{\n  padding:10px max(12px,env(safe-area-inset-right)) max(14px,env(safe-area-inset-bottom)) max(12px,env(safe-area-inset-left))!important;\n  -webkit-overflow-scrolling:touch}\n .wlf-matchmgr__page{padding-inline:max(12px,env(safe-area-inset-left)) max(12px,env(safe-area-inset-right))!important}\n .wlf-phone__backdrop{\n  padding:8px max(10px,env(safe-area-inset-right)) max(8px,env(safe-area-inset-bottom)) max(10px,env(safe-area-inset-left))!important;\n  align-items:center!important}\n .wlf-phone__device{width:min(430px,100%)!important;height:min(100%,calc(100dvh - 16px))!important}\n .ntv{padding:6px 8px!important}\n .ntv section>div{overflow-wrap:anywhere}\n .ntv section>div:first-of-type{min-height:104px!important}\n\n /* ==========================================================================\n    8. MENU PRINCIPAL, ESCOLHA DE MODO E CRIAÇÃO DE CARREIRA\n    (estrutura da v2 mantida; alvos e fontes corrigidos para cima)\n    ========================================================================== */\n .wlf-main-menu{box-sizing:border-box!important;width:100%;height:100dvh!important;min-height:0!important;display:grid!important;grid-template-columns:minmax(250px,43%) minmax(0,1fr)!important;grid-template-rows:minmax(0,1fr)!important;gap:12px!important;padding:10px max(16px,env(safe-area-inset-right)) max(10px,env(safe-area-inset-bottom)) max(16px,env(safe-area-inset-left))!important}\n .wlf-main-menu__col{display:flex!important;grid-area:1/1!important;min-height:0;flex-direction:column;justify-content:safe center;gap:clamp(6px,2vh,12px)!important;padding:0!important;min-width:0;overflow:auto}\n .wlf-main-menu__header{display:flex!important;flex-direction:row!important;align-items:center;gap:10px!important}\n .wlf-main-menu__logo{height:clamp(34px,13vh,62px)!important;width:auto!important}\n .wlf-main-menu__name{align-items:flex-start!important;font-size:clamp(17px,5.3vh,24px)!important}\n .wlf-main-menu__nav{order:1!important;gap:6px!important;width:100%;overflow-y:auto;min-height:0;flex-shrink:0}\n .wlf-main-menu__item{height:clamp(44px,11dvh,52px)!important;min-height:44px!important;padding-inline:14px!important;font-size:15px!important;flex-shrink:0}\n .wlf-main-menu__label{font-size:15px!important}\n .wlf-mm-card{display:block!important;grid-area:1/2!important;align-self:center!important;max-height:calc(100dvh - 20px);overflow:auto;-webkit-overflow-scrolling:touch;width:min(96%,420px)!important;max-width:100%;margin:0!important}\n .wlf-mm-card__body,.wlf-mm-card__band{padding:12px!important}\n .wlf-mm-welcome__trophy{max-height:26vh;max-width:96px}\n .wlf-mm-community{margin:0!important;padding:0!important;justify-content:flex-start!important;gap:4px!important;flex-wrap:wrap!important;order:3;flex-shrink:0}\n .wlf-mm-community button{font-size:12px!important;padding-inline:10px!important;min-height:36px!important;height:36px!important}\n .wlf-mm-ver{font-size:12px!important;bottom:4px!important}\n .wlf-modegate{height:100dvh!important;min-height:0!important;overflow:hidden!important}\n .wlf-modegate__stage{flex-direction:row!important;min-height:0;overflow:hidden!important}\n .wlf-modegate__stage .wlf-modegate__half{flex:1 1 0!important;min-height:0;min-width:0;overflow:auto;-webkit-overflow-scrolling:touch;align-items:safe center}\n .wlf-modegate__seam{width:2px!important;height:100%!important}\n .wlf-modegate__bar,.wlf-modegate__common{padding:6px 12px!important}\n .wlf-modegate__commonbox{padding:4px!important;gap:4px!important;font-size:12px!important}\n .wlf-modegate__inner{padding:8px 12px!important;gap:6px!important;box-sizing:border-box}\n .wlf-modegate__copy{gap:4px!important}\n .wlf-modegate__title{font-size:clamp(18px,5.4dvh,26px)!important;margin:0!important}\n .wlf-modegate__sub,.wlf-modegate__list li{font-size:13px!important;line-height:1.25!important}\n .wlf-modegate__list{padding:6px 10px!important;margin:0!important;gap:4px!important;max-height:26dvh;overflow-y:auto}\n .wlf-modegate__trophies{height:clamp(34px,13dvh,72px)!important}\n .wlf-modegate__cta{min-height:48px!important;height:48px!important;font-size:15px!important}\n .wlf-setup,.wlf-shell{min-width:0!important;max-width:100vw;box-sizing:border-box}\n .wlf-setup{height:100dvh!important;min-height:0!important;overflow-y:auto;-webkit-overflow-scrolling:touch}\n .wlf-setup__bar{padding:6px max(12px,env(safe-area-inset-right)) 6px max(12px,env(safe-area-inset-left))!important;gap:8px;min-height:52px;flex-wrap:wrap}\n .wlf-setup__center{padding:8px 12px!important;align-items:safe center!important;min-height:0}\n .wlf-setup__main,.wlf-shell__content,.wlf-page,.wlf-panel,.wlf-panel__body,.wlf-stack,.wlf-setup__grid>*{min-width:0!important;max-width:100%;box-sizing:border-box}\n .wlf-setup__grid{--body-min:0px;gap:8px!important}\n .wlf-setup__grid:has(>.wlf-setup__detail){grid-template-columns:minmax(0,1.25fr) minmax(0,1fr)!important;align-items:stretch!important;min-height:0}\n .wlf-setup .wlf-setup__grid:has(>.wlf-setup__filters):has(>.wlf-setup__detail){grid-template-columns:minmax(0,.76fr) minmax(0,1.18fr) minmax(0,1.1fr)!important;grid-template-rows:minmax(0,1fr)!important}\n .wlf-setup__filters{grid-column:auto!important}\n .wlf-setup__scroll,.wlf-setup__detail{max-height:none!important;overflow-y:auto;-webkit-overflow-scrolling:touch;min-height:0}\n .wlf-setup__grid .wlf-panel__body,.wlf-setup__grid .wlf-countries,.wlf-setup__grid .wlf-setup__scroll{min-height:0!important;overflow-y:auto;overscroll-behavior:contain}\n .wlf-setup__grid .wlf-filters{flex-wrap:wrap;gap:6px}\n .wlf-setup__grid .wlf-row{min-height:48px!important;padding-inline:8px!important;gap:6px!important}\n .wlf-setup__grid .wlf-row__main,.wlf-setup__grid .wlf-filters>*{min-width:0!important}\n .wlf-setup__grid .wlf-panel__head{padding:8px 10px!important;min-height:40px!important}\n .wlf-setup__grid .wlf-panel__title{font-size:14px!important}\n .wlf-setup__form--self{width:min(920px,100%)!important}\n .wlf-setup__self{grid-template-columns:minmax(0,1fr) minmax(0,1fr)!important}\n .wlf-setup__modegrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:8px!important}\n .wlf-setup__modegrid>*{min-width:0!important;min-height:52px}\n .wlf-setup__modsbox{padding:8px!important}\n .wlf-setup__actions,.wlf-setup__start{\n  position:sticky;bottom:0;z-index:5;background:var(--plate);\n  padding-block:8px!important;margin-block:0!important}\n .wlf-setup__actions .wlf-btn,.wlf-setup__start .wlf-btn{min-height:52px!important;font-size:15px!important}\n .wlf-setup__stage{max-height:48dvh}\n .wlf-setup__stage canvas{max-height:38dvh!important;max-width:100%}\n .wlf-social,.wlf-squad__layout,.wlf-split{min-width:0!important;max-width:100%!important}\n .wlf-panel__body{overflow-wrap:anywhere}\n}\n\n/* telas bem baixas (ex.: 667x375) */\n@media(orientation:landscape) and (max-height:340px){\n .wlf-modegate__trophies{height:32px!important}\n .wlf-mm-community{padding:0!important}\n .wlf-main-menu__item{height:44px!important}\n}\n\n/* seletor de clube estreito: países + lista (legado v2) */\n@media (orientation:landscape) and (max-height:560px) and (min-width:600px){\n .wlf-setup__grid:has(>.wlf-countries):has(>.wlf-setup__list){\n  grid-template-columns:minmax(150px,30%) minmax(0,1fr)!important;\n  grid-template-rows:minmax(220px,1fr)!important}\n .wlf-setup__grid>.wlf-countries{max-height:max(220px,calc(100dvh - 140px))}\n}\n\n/* barra privada do Netlify fora do jogo em horizontal */\n@media (orientation:landscape){iframe#nl-hud-frame{display:none!important}}\n\n/* cabeçalho de liga injetado pela camada mobile (legado v2) */\n.mobile-league-heading{display:inline-flex;align-items:center;gap:7px;max-width:100%;vertical-align:middle}\n.mobile-league-heading>img,.mobile-league-heading>svg{object-fit:contain;flex:none}\n.mobile-league-heading>span{min-width:0;white-space:normal;line-height:1.15}\n.wlf-newdetail .mobile-league-heading img,.wlf-newdetail .mobile-league-heading svg{width:22px;height:24px}\n.mobile-league-heading .mobile-league-cup{height:32px;width:26px;max-height:32px}\n.wlf-newdetail .wlf-gauges>.wlf-gauge{\n display:flex;flex-direction:column;align-items:stretch;justify-content:start;\n width:auto;height:auto;min-width:0;gap:4px}\n.wlf-newdetail .wlf-gauge__top{gap:4px;flex-wrap:wrap}\n\n/* ============================================================================\n   v4 — CORREÇÃO PÓS-TESTE NO IPHONE (prints 27/12 22:36)\n   A v3 gastou altura demais com chrome (topnav 2 linhas 44-48px + secrow\n   44 + ticker 24 = ~164px de 390) e manteve alturas de desktop dentro do\n   conteúdo: escritório .wlf-office-stage min-height calc(64px*7)=448px,\n   tática linhas min 420px e grade 300+300+344=964px, painéis com\n   max-height 68dvh clipados. Resultado: conteúdo cortado sem rolagem.\n   v4: chrome compacto em 1 linha (48+36+18=102px), conteúdo com o resto\n   (~288px em 390) rolando de verdade na .wlf-page, layouts de 2 colunas\n   empilhados. Este bloco vem DEPOIS da v3 e vence por ordem/!important.\n   ============================================================================ */\n@media (orientation:landscape) and (max-height:560px) and (max-width:1200px){\n html:root,.wlf-app,.wlf-shell,.wlf-setup,.wlf-main-menu{\n  --gutter:10px!important;--gap-section:8px!important;--gap-block:6px!important;\n  --pad-panel:10px!important;--pad-read:10px!important;\n  --fs-body:13.5px;--lh-body:18px;--fs-small:12px;--lh-small:16px;\n  --fs-nav:12.5px;--fs-button:13px;--fs-title:17px;--lh-title:20px;\n  --ctl-sm:36px;--ctl-md:40px;--ctl-lg:44px;\n  --h-button:44px;--px-button:14px;--h-iconbutton:36px;--ic:18px;\n  --h-choice:40px;--h-tab:40px;--h-field:44px;\n  --h-row:46px;--h-trow:36px;--size-row:36px;--size-row-head:36px;\n  --size-row-two:44px;--size-list:40px;--size-list-two:46px;\n  --touch-target:40px;--row-touch:46px;--row-compact:40px;\n  --h-topnav:48px!important;--h-secrow:36px!important;--h-ticker:18px!important;\n  --h-nav:48px!important;--h-strip:18px!important;\n  --w-sidebar:160px!important;--w-sidepanel:152px!important}\n\n /* --- barra superior: UMA linha, 48px --- */\n .wlf-desktop .wlf-topnav{\n  flex-wrap:nowrap!important;height:48px!important;min-height:48px!important;\n  gap:4px!important;padding:4px max(8px,env(safe-area-inset-right)) 4px max(8px,env(safe-area-inset-left))!important;\n  --h-bar:40px;--b-h:40px;--h-button:40px;--h-iconbutton:36px;--h-field:36px;\n  --fs-button:13px;--fs-body:13px;--fs-small:12px}\n .wlf-desktop .wlf-topnav__arrows{display:none!important}\n .wlf-desktop .wlf-topnav .wlf-b{min-height:40px}\n .wlf-desktop .wlf-topnav__end .wlf-b--icon,\n .wlf-desktop .wlf-topnav__crest,\n .wlf-desktop .wlf-gsearch{min-width:36px!important;width:36px!important;height:36px!important;padding-inline:2px!important}\n .wlf-desktop .wlf-gsearch__field{height:36px!important}\n .wlf-desktop .wlf-topnav__date{min-height:36px;padding-inline:4px!important}\n .wlf-desktop .wlf-topnav__date b{font-size:12.5px!important}\n .wlf-desktop .wlf-topnav__date>span{display:none!important}\n .wlf-desktop .wlf-topnav__quick{min-height:36px;padding-inline:8px!important;font-size:12px!important}\n .wlf-desktop .wlf-topnav__go .wlf-b{\n  min-height:40px!important;min-width:0!important;padding-inline:12px!important;font-size:13.5px!important}\n .wlf-desktop .wlf-topnav__tabs{\n  order:0;flex:1 1 auto!important;min-width:0;justify-content:flex-start;gap:2px!important;\n  overflow-x:auto!important;scrollbar-width:none;-webkit-overflow-scrolling:touch}\n .wlf-desktop .wlf-topnav__tabs::-webkit-scrollbar{display:none}\n .wlf-desktop .wlf-topnav__tab{\n  flex:none!important;height:40px!important;min-height:40px;\n  padding-inline:9px!important;font-size:12.5px!important}\n .wlf-desktop[data-side] .wlf-topnav{height:48px!important;padding-block:4px!important}\n .wlf-sidebar{top:48px!important;bottom:18px!important}\n .wlf-sidebar__head,.wlf-sidebar__row,.wlf-sidebar__foot{min-height:40px!important;--b-h:40px;font-size:13px!important}\n .wlf-sidebar__row.is-sub{min-height:36px!important;--b-h:36px;font-size:12px!important}\n\n /* --- faixa de subpáginas e ticker finos --- */\n .wlf-secrow{height:36px!important;gap:6px!important;\n  padding-inline:max(10px,env(safe-area-inset-left)) max(10px,env(safe-area-inset-right))!important}\n .wlf-secrow__item{height:36px!important;padding-inline:10px!important;font-size:12.5px!important}\n .wlf-secrow__stop{font-size:12px!important}\n .wlf-topnav__foot{height:calc(18px + env(safe-area-inset-bottom))!important;font-size:11.5px!important}\n .wlf-tabbar__strip{height:18px!important;font-size:11.5px}\n .wlf-tabbar__items{min-height:48px}\n .wlf-tab-item,.wlf-tab-go{min-height:48px!important}\n .wlf-mobile .wlf-shell__content{\n  padding:6px max(10px,env(safe-area-inset-right))\n    calc(48px + 18px + 8px + env(safe-area-inset-bottom))\n    max(10px,env(safe-area-inset-left))!important}\n\n /* --- conteúdo: a página rola, nada clipado --- */\n .wlf-desktop .wlf-shell__content{\n  padding:6px max(10px,env(safe-area-inset-right)) 6px max(10px,env(safe-area-inset-left))!important}\n .wlf-desktop .wlf-shell__content.has-sidebar{padding-left:calc(var(--w-side) + 10px)!important}\n .wlf-desktop .wlf-page{\n  flex:1 1 0!important;min-height:0!important;gap:8px!important;\n  overflow-x:hidden!important;overflow-y:auto!important;\n  overscroll-behavior:contain;-webkit-overflow-scrolling:touch}\n .wlf-desktop .wlf-page>*{flex:none!important;min-height:0!important;max-height:none!important}\n .wlf-desktop .wlf-page .wlf-panel{flex:none!important;max-height:none!important;overflow:visible!important}\n .wlf-desktop .wlf-page .wlf-panel>.wlf-panel__body{\n  max-height:none!important;overflow:visible!important}\n .wlf-desktop .wlf-page .wlf-panel>.wlf-panel__body.wlf-tablewrap{overflow-x:auto!important;overflow-y:visible!important}\n .wlf-panel{padding:10px!important}\n .wlf-pagehead h1{font-size:17px!important}\n .wlf-sechead{min-height:32px!important;margin-bottom:6px!important}\n\n /* --- grades de 2 colunas empilham (mensagens, escritório, etc.) --- */\n .wlf-desktop .wlf-page :is(.wlf-split,.wlf-grid2,.wlf-mailpage,.wlf-office__talks,.wlf-social,.wlf-fx,.wlf-mx,.wlf-talkpage,.wlf-searchpage){\n  grid-template-columns:minmax(0,1fr)!important;grid-template-rows:none!important;\n  overflow:visible!important;align-items:start!important;gap:8px!important}\n .wlf-desktop .wlf-page :is(.wlf-split,.wlf-grid2,.wlf-mailpage,.wlf-office__talks,.wlf-social,.wlf-fx,.wlf-mx,.wlf-talkpage,.wlf-searchpage)>*{\n  min-height:0!important;max-height:none!important;overflow:visible!important}\n .wlf-split__side{position:static!important}\n /* mensagens: lista rolável curta + conteúdo inteiro abaixo */\n .wlf-mailpage__list .wlf-panel__body{max-height:168px!important;overflow-y:auto!important;-webkit-overflow-scrolling:touch}\n .wlf-msgrow{min-height:44px!important}\n .wlf-readpane{padding-inline:4px!important}\n .wlf-maildoc{padding:12px!important}\n .wlf-maildoc--compact{padding:10px 12px!important}\n\n /* --- escritório: palco 3D com altura de telefone, abas visíveis --- */\n .wlf-desktop .wlf-office--room>.wlf-office-stage,\n .wlf-office-stage{\n  flex:none!important;height:236px!important;min-height:0!important;max-height:236px!important}\n .wlf-office-room,.wlf-office-room.is-open{grid-template-columns:minmax(0,1fr)!important;overflow:visible!important}\n .wlf-office-room__scene{height:236px!important;min-height:0!important}\n .wlf-office-room.is-open>.wlf-office-room__scene{aspect-ratio:auto!important}\n .wlf-room-detail{overflow:visible!important}\n .wlf-room-detail__page{overflow:visible!important;flex:none!important}\n .wlf-room-detail__switch .wlf-b{min-height:40px}\n\n /* --- tática: empilhado, sem grade de 964px nem linhas de 420px --- */\n .wlf-tac,.wlf-tac:not(.is-single):not(.is-one),.wlf-tac.is-single,.wlf-tac.is-one{\n  grid-template-columns:minmax(0,1fr)!important;grid-template-rows:none!important;\n  overflow:visible!important;gap:8px!important;padding-bottom:0!important}\n .wlf-tac>.wlf-panel,.wlf-tac__squadplate,.wlf-tac__panel,.wlf-tac__bar{\n  grid-column:1!important;grid-row:auto!important;max-height:none!important;min-width:0!important}\n .wlf-tac__pitch{height:252px!important;flex:none!important}\n .wlf-tac__man{grid-template-columns:minmax(0,1fr)!important;gap:8px!important}\n .wlf-tac__strips{grid-template-columns:minmax(0,1fr)!important}\n .wlf-pp__body{grid-template-columns:minmax(0,1fr)!important;overflow:visible!important}\n\n /* --- elenco: campo em cima, lista inteira abaixo --- */\n .wlf-squad__main,.wlf-squad__main.has-play{\n  --board-w:272px!important;grid-template-columns:minmax(0,1fr)!important;gap:8px!important}\n .wlf-squad__pitch{width:min(100%,calc(var(--board-w) + 20px))!important;margin-inline:auto}\n .wlf-squad__play{grid-template-columns:minmax(0,1fr)!important}\n /* dashboard boxes: palco com altura útil e rolagem própria */\n .wlf-boxes{flex:none!important;height:min(300px,calc(100dvh - 132px))!important;min-height:220px!important}\n .wlf-box__head{min-height:36px!important}\n\n /* --- controles compactos mas tocáveis --- */\n .wlf-btn{min-height:44px!important;padding:8px 14px!important;font-size:13.5px!important}\n .wlf-b{min-height:40px}\n .wlf-b--sm{min-height:36px!important;--b-h:36px;font-size:12.5px!important}\n .wlf-b--main{min-height:44px!important;font-size:14px!important}\n .wlf-choice,.wlf-seg__item{min-height:40px!important;padding:8px 12px!important;font-size:13px!important}\n .wlf-panel .wlf-seg__item,.wlf-seg--sm .wlf-seg__item{min-height:36px!important}\n .wlf-field{min-height:44px!important}\n .wlf-app select,.wlf-dropdown{min-height:44px!important}\n .wlf-check{min-width:40px!important;min-height:40px!important}\n .wlf-switchrow,.wlf-setrow{min-height:46px!important}\n .wlf-stepper .wlf-b,.wlf-valstep button{min-width:40px!important;min-height:40px!important}\n .wlf-row,.wlf-task{min-height:46px!important}\n .wlf-prow,.wlf-benchrow{min-height:44px!important}\n .wlf-table th{height:36px!important;font-size:11.5px!important}\n .wlf-table td{height:36px!important;font-size:13px!important}\n .wlf-sortbtn{min-height:36px!important}\n .mobile-pager{padding:2px 4px;font-size:12px}\n .mobile-pager button{min-height:38px!important;min-width:92px;padding:6px 10px;font-size:13px}\n .wlf-modal__foot>.wlf-btn,.wlf-dialog__actions>.wlf-btn{min-height:48px!important;font-size:14px!important}\n .wlf-menu__row{min-height:44px!important}\n .wlf-entry__pbtn{min-height:44px!important}\n .wlf-main-menu__item{height:clamp(42px,11dvh,48px)!important;min-height:42px!important;font-size:14px!important}\n .wlf-setup__bar{min-height:46px}\n .wlf-setup__actions .wlf-btn,.wlf-setup__start .wlf-btn{min-height:48px!important;font-size:14px!important}\n}\n\n/* ============================================================================\n   v5 — SHELL MOBILE EM LANDSCAPE (FM Touch)\n   O patch no main (GX/m5o/oe) entrega .wlf-mobile + tabbar no iPhone\n   horizontal; este bloco, depois da v4, projeta esse shell para 844x390:\n   densidade ~87%, tabbar no fluxo (sobreposicao impossivel), um unico\n   scroller de conteudo, tatica com campinho fixo a esquerda e o resto\n   rolando a direita. Contas: chrome strip 18 + items 44 = 62px;\n   conteudo 328px; largura util 824px (750 com safe-area lateral).\n   ============================================================================ */\n@media (orientation:landscape) and (max-height:560px){\n html,body{overflow-x:clip!important;overscroll-behavior:none}\n button,a{touch-action:manipulation;-webkit-tap-highlight-color:transparent}\n .wlf-shell.wlf-mobile{\n  --fs-title:17px;--lh-title:20px;--fs-figure:20px;--lh-figure:24px;\n  --fs-body:13px;--lh-body:17px;--fs-small:11.5px;--lh-small:15px;\n  --fs-section:11px;--lh-section:14px;--fs-nav:11px;--fs-button:12.5px;\n  --fs-number:13px;--lh-number:16px;--fs-reading:13px;--fs-stat:15px;--fs-calnum:16px;\n  --type-9:10.5px;--type-11:11px;--type-12:12px;--type-13:13px;\n  --ctl-sm:32px;--ctl-md:36px;--ctl-lg:40px;--ic:18px;--ic-lg:20px;\n  --h-button:40px;--px-button:14px;--h-iconbutton:36px;--h-choice:36px;\n  --h-tab:36px;--h-field:40px;--h-row:44px;--h-trow:34px;--h-readrow:44px;\n  --h-nav:44px!important;--h-strip:18px!important;--h-secrow:30px!important;\n  --gutter:10px!important;--gap-section:10px!important;--gap-block:8px!important;--gap-group:12px;\n  --pad-panel:10px!important;--pad-read:12px!important;\n  --space-1:4px;--space-2:6px;--space-3:9px;--space-4:12px;\n  --space-6:16px;--space-8:20px;--space-12:28px;--space-16:36px;\n  --body-min:0px;--scroll-bar:0px}\n .wlf-mobile input,.wlf-mobile select,.wlf-mobile textarea{font-size:16px}\n .wlf-mobile [hidden]{display:none!important}\n .wlf-mobile img{max-width:100%}\n .wlf-shell.wlf-mobile:not(.wlf-standalone){\n  height:100dvh!important;min-height:0!important;overflow:hidden!important}\n .wlf-shell.wlf-mobile:not(.wlf-standalone)>.wlf-shell__content{\n  flex:1 1 0!important;min-height:0!important;width:100%;max-width:none;\n  display:flex;flex-direction:column;overflow:hidden!important;\n  padding:6px max(10px,env(safe-area-inset-right)) 8px max(10px,env(safe-area-inset-left))!important}\n .wlf-shell.wlf-mobile:not(.wlf-standalone)>.wlf-shell__content>*{\n  flex:1 1 0;min-height:0;min-width:0;width:100%;\n  overflow-y:auto;overflow-x:clip;overscroll-behavior:contain;\n  -webkit-overflow-scrolling:touch;scroll-padding-top:38px}\n .wlf-mobile .wlf-tabbar{position:static!important;flex:none;\n  padding:0 env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)!important}\n .wlf-mobile .wlf-tabbar__strip{height:18px!important;gap:8px;\n  padding-left:max(10px,env(safe-area-inset-left))}\n .wlf-mobile .wlf-tabbar__day,.wlf-mobile .wlf-tabbar__stop{font-size:11px}\n .wlf-mobile .wlf-tabbar__items{height:44px!important;min-height:44px!important;\n  grid-template-columns:repeat(2,minmax(0,1fr)) 76px repeat(2,minmax(0,1fr))!important}\n .wlf-mobile .wlf-tab-item{gap:1px;font-size:11px;line-height:1.1;min-height:44px!important}\n .wlf-mobile .wlf-tab-item>span:last-child{white-space:nowrap;text-overflow:ellipsis;-webkit-line-clamp:1}\n .wlf-mobile .wlf-tab-item__icon{width:34px;height:20px}\n .wlf-mobile .wlf-tab-item__icon .wlf-ic{width:18px;height:18px}\n .wlf-mobile .wlf-tab-go{gap:1px;padding-bottom:4px;font-size:11px;min-height:44px!important}\n .wlf-mobile .wlf-tab-go__plate{width:38px;height:38px;margin-top:-11px}\n .wlf-mobile .wlf-tab-go__plate .wlf-ic{width:20px;height:20px}\n .wlf-mobile .wlf-tab-go>span:last-child{max-width:76px}\n .wlf-mobile .wlf-phonemenu{grid-template-columns:repeat(5,minmax(0,1fr))!important;gap:8px!important}\n .wlf-mobile .wlf-phonemenu__item{min-height:52px!important;font-size:13px!important}\n .wlf-mobile .wlf-page{gap:10px;min-height:100%;min-width:0;max-width:100%}\n .wlf-mobile .wlf-page>*{flex:none;min-width:0;max-width:100%}\n .wlf-mobile .wlf-panel{max-height:none;min-width:0;padding:10px!important}\n .wlf-mobile .wlf-panel__body{flex:none;height:auto;min-height:0;overflow:visible}\n .wlf-mobile .wlf-tablewrap{overflow-x:auto;overflow-y:hidden;-webkit-overflow-scrolling:touch}\n .wlf-mobile .wlf-grid2{grid-template-columns:repeat(2,minmax(0,1fr))!important;\n  grid-template-rows:none!important;align-items:start}\n .wlf-mobile .wlf-split,.wlf-mobile .wlf-office__talks,.wlf-mobile .wlf-social,\n .wlf-mobile .wlf-talkpage,.wlf-mobile .wlf-fx,.wlf-mobile .wlf-mx{\n  grid-template-columns:minmax(0,1fr)!important;\n  grid-template-rows:none!important;align-items:start}\n .wlf-mobile :is(.wlf-split,.wlf-grid2,.wlf-office__talks,.wlf-social,.wlf-fx,.wlf-mx,.wlf-talkpage)>*{\n  min-height:0;max-height:none;min-width:0}\n .wlf-mobile .wlf-pagehead{gap:4px 10px}\n .wlf-mobile .wlf-pagehead h1{font-size:17px!important}\n .wlf-mobile .wlf-pagehead__title{white-space:normal;overflow-wrap:anywhere}\n .wlf-mobile .wlf-pagehead__aside{max-width:100%;flex-wrap:wrap}\n .wlf-mobile .wlf-trail{top:-6px;z-index:6;margin:0 -10px 8px;padding:4px 10px}\n .wlf-mobile .wlf-secrow{position:sticky;top:-6px;z-index:5;height:30px!important;\n  gap:6px;padding:0 10px;margin:0 -10px;background:var(--ground)}\n .wlf-mobile .wlf-secrow__item{height:30px!important;padding:0 10px;font-size:12px}\n .wlf-mobile .wlf-secrow__pages{overflow:hidden}\n .wlf-mobile .wlf-secrow__pins{max-width:34%}\n .wlf-mobile .wlf-secrow__menu{max-height:calc(100dvh - 110px);overflow-y:auto}\n .wlf-mobile .wlf-page:has(>.wlf-tac,>.wlf-boxes,>.wlf-searchpage,\n  >.wlf-listpeek,>.wlf-office-stage,>.wlf-office-room){\n  height:100%;min-height:0;overflow:hidden}\n .wlf-mobile .wlf-page>:is(.wlf-tac,.wlf-boxes,.wlf-searchpage,.wlf-listpeek,\n  .wlf-office-stage,.wlf-office-room){flex:1 1 0!important;min-height:0!important}\n /* tatica: campinho fixo a esquerda, resto rola a direita */\n .wlf-mobile .wlf-tac{display:grid!important;gap:8px;height:100%;min-height:0;\n  grid-template-columns:248px minmax(0,1fr)!important;\n  grid-template-rows:auto minmax(0,1fr)!important;overflow:hidden!important}\n .wlf-mobile .wlf-tac>.wlf-tac__bar{grid-column:2!important;grid-row:1!important;\n  min-height:0;padding:6px 8px;overflow:visible}\n .wlf-mobile .wlf-tac__barrow{flex-wrap:wrap;gap:4px 8px}\n .wlf-mobile .wlf-tac__strips{max-height:44px;overflow-y:auto}\n .wlf-mobile .wlf-tac>.wlf-tac__plate{grid-column:1!important;grid-row:1/-1!important;\n  display:flex;flex-direction:column;min-height:0;max-height:100%;\n  padding:8px;overflow:hidden}\n .wlf-mobile .wlf-tac__plate>.wlf-sechead{flex:none;min-height:26px;\n  padding-bottom:4px;margin-bottom:4px;flex-wrap:wrap}\n .wlf-mobile .wlf-tac__plate .wlf-tac__pitch{flex:1 1 0!important;min-height:0!important;\n  height:auto!important;display:grid!important;justify-items:center;align-content:center;\n  container-type:size!important}\n .wlf-mobile .wlf-tac__board{width:min(100cqw,calc(100cqh * 460 / 560))!important;margin:0 auto}\n .wlf-mobile .wlf-tac__board>.wlf-board{aspect-ratio:460/560!important;width:100%}\n .wlf-mobile .wlf-tac__plate>.wlf-panel__foot{flex:none;max-height:44px;\n  overflow-y:auto;padding-top:4px}\n .wlf-mobile .wlf-tac>.wlf-tac__squadplate{grid-column:2!important;grid-row:2!important;\n  align-self:stretch;min-height:0;max-height:100%;padding:8px;\n  display:flex;flex-direction:column;overflow:hidden}\n .wlf-mobile .wlf-tac>.wlf-panel>.wlf-panel__body{\n  flex:1 1 0!important;min-height:0;overflow:auto!important;overscroll-behavior:contain}\n .wlf-mobile .wlf-tac:has(>.wlf-tac__plate~.wlf-tac__plate){\n  grid-template-columns:200px 200px minmax(0,1fr)!important}\n .wlf-mobile .wlf-tac>.wlf-tac__plate~.wlf-tac__plate{grid-column:2!important}\n .wlf-mobile .wlf-tac:has(>.wlf-tac__plate~.wlf-tac__plate)>.wlf-tac__bar,\n .wlf-mobile .wlf-tac:has(>.wlf-tac__plate~.wlf-tac__plate)>.wlf-tac__squadplate{\n  grid-column:3!important}\n .wlf-mobile .wlf-tac.has-panel{grid-template-columns:minmax(0,1fr) 300px!important;\n  grid-template-rows:minmax(0,1fr)!important}\n .wlf-mobile .wlf-tac>.wlf-tac__panel{grid-column:1!important;grid-row:1/-1!important;\n  min-height:0;max-height:100%;padding:8px;overflow-y:auto;overscroll-behavior:contain}\n .wlf-mobile .wlf-tac.has-panel>.wlf-tac__squadplate{grid-column:2!important;grid-row:1/-1!important}\n .wlf-mobile .wlf-ipanel{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:10px}\n .wlf-mobile .wlf-visual{grid-template-columns:minmax(0,1fr) 220px!important;gap:8px}\n .wlf-mobile .wlf-ipanel__pitch .wlf-diag{max-height:min(52dvh,240px)}\n /* mensagens: lista rolavel -> detalhe inteiro abaixo */\n .wlf-mobile .wlf-mailpage{grid-template-columns:minmax(0,1fr)!important;\n  grid-template-rows:none!important;gap:10px;align-items:start}\n .wlf-mobile .wlf-mailpage>*{min-height:0;max-height:none;min-width:0}\n .wlf-mobile .wlf-mailpage>.wlf-panel:first-child>.wlf-panel__body{\n  max-height:148px;overflow-y:auto!important;overscroll-behavior:contain}\n .wlf-mobile .wlf-msgrow{min-height:44px;padding:5px 8px 5px 12px;gap:8px}\n .wlf-mobile .wlf-readpane{padding-inline:12px}\n .wlf-mobile .wlf-readpane__head{padding-bottom:8px;margin-bottom:8px}\n .wlf-mobile .wlf-readpane__body{gap:10px;padding-bottom:12px}\n /* escritorio */\n .wlf-mobile .wlf-office-stage{min-height:0!important;height:auto!important;max-height:none!important}\n .wlf-mobile .wlf-office-room__drawing{width:min(100cqw,calc(100cqh * 21 / 9))!important}\n .wlf-mobile .wlf-office-stage__chrome{gap:4px;padding:4px 8px 6px}\n .wlf-mobile .wlf-office-stage__status{font-size:11px;padding:2px 8px}\n .wlf-mobile .wlf-office-dock{gap:2px;padding:3px 4px;max-width:100%}\n .wlf-mobile .wlf-office-dock__btn{min-height:36px;padding:4px 9px;font-size:12px}\n .wlf-mobile .wlf-office-overlay{padding:6px!important}\n .wlf-mobile .wlf-office-overlay__plate{width:100%!important}\n .wlf-mobile .wlf-office-overlay__plate .wlf-room-detail__head{padding:6px 10px}\n .wlf-mobile .wlf-office-overlay__plate .wlf-room-detail__page{padding:8px;gap:10px}\n .wlf-mobile .wlf-office-room.is-open{grid-template-columns:minmax(0,1fr)!important}\n /* dashboard boxes */\n .wlf-mobile .wlf-boxes{overflow:hidden;height:auto!important;min-height:0!important}\n .wlf-mobile .wlf-boxes__chooser{margin:0 0 4px}\n .wlf-mobile .wlf-boxes__hint{margin:0 0 6px;padding:5px 8px;font-size:11.5px}\n .wlf-mobile .wlf-boxes__stage{flex:1 1 0;min-height:0;overflow-y:auto!important;\n  overflow-x:hidden;overscroll-behavior:contain;-webkit-overflow-scrolling:touch}\n .wlf-mobile .wlf-box__body{overflow-y:auto;overscroll-behavior:contain}\n .wlf-mobile .wlf-box__head{margin:-10px -10px 6px;padding:10px 10px 0}\n /* mercado/busca */\n .wlf-mobile .wlf-searchpage{grid-template-columns:minmax(0,1fr) 288px!important;\n  grid-template-rows:auto minmax(0,1fr)!important;gap:8px;min-height:0}\n .wlf-mobile .wlf-searchpage.is-alone{grid-template-columns:minmax(0,1fr)!important}\n .wlf-mobile .wlf-searchpage>.wlf-searchpage__strip{padding:6px 8px}\n .wlf-mobile .wlf-searchpage__list{height:auto;min-height:0}\n .wlf-mobile .wlf-searchpage__side{height:auto;min-height:0;overflow-y:auto;\n  overscroll-behavior:contain}\n .wlf-mobile .wlf-searchpage>.wlf-panel{max-height:100%;overflow:hidden}\n .wlf-mobile .wlf-searchpage__list .wlf-tablewrap{flex:1 1 0;min-height:0;overflow:auto}\n .wlf-mobile .wlf-listpeek{grid-template-columns:minmax(0,1fr) 272px!important;\n  grid-template-rows:minmax(0,1fr)!important;gap:8px;min-height:0}\n .wlf-mobile .wlf-listpeek.is-alone{grid-template-columns:minmax(0,1fr)!important}\n .wlf-mobile .wlf-listpeek>.wlf-panel{max-height:100%;overflow-y:auto;overscroll-behavior:contain}\n .wlf-mobile .wlf-listpeek__list{overflow-y:auto;min-height:0}\n /* elenco: campo + lista lado a lado cabem em 844 */\n .wlf-mobile .wlf-squad__main,.wlf-mobile .wlf-squad__main.has-play{\n  --board-w:240px!important;grid-template-columns:auto minmax(0,1fr)!important;gap:8px!important}\n .wlf-mobile .wlf-squad__pitch{width:calc(var(--board-w) + 20px)!important;margin-inline:0}\n /* sheets/modais */\n .wlf-mobile .wlf-sheetlayer.is-phone{align-items:center;padding:8px}\n .wlf-mobile .wlf-sheetlayer.is-phone .wlf-sheet{\n  width:min(720px,100%);max-height:calc(100dvh - 16px);overflow-y:auto}\n .wlf-mobile .wlf-btn{min-height:40px!important;font-size:13px!important}\n .wlf-mobile .wlf-b{min-height:36px}\n .wlf-mobile .wlf-b--main{min-height:40px!important}\n .wlf-mobile .wlf-choice,.wlf-mobile .wlf-seg__item{min-height:36px!important;font-size:12.5px!important}\n .wlf-mobile .wlf-table th{height:32px!important;font-size:11px!important}\n .wlf-mobile .wlf-table td{height:34px!important;font-size:12.5px!important}\n .wlf-mobile .wlf-row,.wlf-mobile .wlf-task{min-height:44px!important}\n}\n\n/* ============================================================================\n   v6 — ROLAGEM LIVRE + BARRA INFERIOR FINA (prints 27/12 23:04)\n   Causas: paginas de palco (tatica/busca/boxes) com height:100% +\n   overflow:hidden prendiam o dedo; strip+ticker+tabbar+safe-area somavam\n   ~25% dos 390px; pager de colunas (38px) sobreposto a lista; filtros\n   com campos de 40px em 3 linhas comendo a lista de resultados.\n   Contas 844x390: strip 14 + tabbar 38 + safe-area <=4 = chrome inferior\n   56px; conteudo 334px; secrow 26px dentro do conteudo.\n   ============================================================================ */\n@media (orientation:landscape) and (max-height:560px){\n /* densidade FM Touch: menor em tudo, sem botao gigante */\n .wlf-shell.wlf-mobile{\n  --fs-title:15px;--lh-title:18px;--fs-body:12px;--lh-body:15px;\n  --fs-small:10.5px;--lh-small:13px;--fs-section:10px;--fs-nav:10px;\n  --fs-button:11.5px;--fs-number:12px;--fs-reading:12px;--fs-stat:13px;\n  --ctl-sm:26px;--ctl-md:30px;--ctl-lg:34px;--ic:16px;--ic-lg:18px;\n  --h-button:32px;--px-button:10px;--h-iconbutton:30px;--h-choice:30px;\n  --h-tab:30px;--h-field:30px;--h-row:36px;--h-trow:28px;--h-readrow:36px;\n  --h-nav:38px!important;--h-strip:14px!important;--h-secrow:26px!important;\n  --gutter:8px!important;--gap-section:6px!important;--gap-block:6px!important;\n  --pad-panel:8px!important;--pad-read:10px!important}\n .wlf-mobile .wlf-btn{min-height:32px!important;font-size:12px!important;padding-inline:10px}\n .wlf-mobile .wlf-b{min-height:28px;font-size:11.5px}\n .wlf-mobile .wlf-b--main{min-height:34px!important}\n .wlf-mobile .wlf-choice,.wlf-mobile .wlf-seg__item{min-height:30px!important;font-size:11.5px!important;padding-inline:8px}\n .wlf-mobile .wlf-field{height:30px;padding-inline:8px;gap:6px}\n .wlf-mobile .wlf-field input{font-size:12.5px}\n .wlf-mobile input,.wlf-mobile select,.wlf-mobile textarea{font-size:13px}\n .wlf-mobile .wlf-table th{height:26px!important;font-size:10.5px!important}\n .wlf-mobile .wlf-table td{height:28px!important;font-size:11.5px!important}\n .wlf-mobile .wlf-row,.wlf-mobile .wlf-task,.wlf-mobile .wlf-msgrow{min-height:36px!important}\n .wlf-mobile .wlf-panel{padding:8px!important}\n .wlf-mobile .wlf-page{gap:6px}\n .wlf-mobile .wlf-pagehead h1{font-size:15px!important}\n .wlf-mobile .wlf-phonemenu__item{min-height:44px!important;font-size:12px!important}\n .mobile-pager{display:none!important}\n /* barra inferior fina: strip 14 + items 38 + safe-area capado = 56px */\n .wlf-mobile .wlf-tabbar{padding-bottom:min(env(safe-area-inset-bottom,0px),4px)!important}\n .wlf-mobile .wlf-tabbar__strip{height:14px!important;gap:6px}\n .wlf-mobile .wlf-tabbar__day,.wlf-mobile .wlf-tabbar__stop,\n .wlf-mobile .wlf-tabbar__strip .wlf-ticker{font-size:10px!important;line-height:14px}\n .wlf-mobile .wlf-tabbar__items{height:38px!important;min-height:38px!important;\n  grid-template-columns:repeat(2,minmax(0,1fr)) 64px repeat(2,minmax(0,1fr))!important}\n .wlf-mobile .wlf-tab-item{gap:0;font-size:10px;line-height:1.05;min-height:38px!important;padding:2px 0}\n .wlf-mobile .wlf-tab-item__icon{width:26px;height:16px}\n .wlf-mobile .wlf-tab-item__icon .wlf-ic{width:16px;height:16px}\n .wlf-mobile .wlf-tab-go{gap:0;padding-bottom:2px;font-size:10px;min-height:38px!important}\n .wlf-mobile .wlf-tab-go__plate{width:28px;height:28px;margin-top:0}\n .wlf-mobile .wlf-tab-go__plate .wlf-ic{width:16px;height:16px}\n .wlf-mobile .wlf-tab-go>span:last-child{max-width:64px}\n /* rolagem livre: dedo manda em tudo */\n .wlf-shell.wlf-mobile:not(.wlf-standalone)>.wlf-shell__content{\n  padding:4px max(8px,env(safe-area-inset-right)) 4px max(8px,env(safe-area-inset-left))!important}\n .wlf-shell.wlf-mobile:not(.wlf-standalone)>.wlf-shell__content>*{\n  overflow-y:auto!important;overflow-x:clip;touch-action:pan-x pan-y;\n  overscroll-behavior:contain;-webkit-overflow-scrolling:touch;scroll-padding-top:30px}\n .wlf-mobile :is(.wlf-panel__body,.wlf-tablewrap,.wlf-boxes__stage,.wlf-box__body,\n  .wlf-searchpage__side,.wlf-listpeek__list,.wlf-tac__panel,.wlf-tac__squadplate,\n  .wlf-tac__plate,.wlf-sheet,.wlf-secrow__menu){touch-action:pan-x pan-y;\n  -webkit-overflow-scrolling:touch}\n .wlf-mobile .wlf-secrow{height:26px!important;top:-4px}\n .wlf-mobile .wlf-secrow__item{height:26px!important;padding:0 8px;font-size:11.5px;flex:none}\n .wlf-mobile .wlf-secrow__pages{overflow-x:auto!important;overflow-y:hidden;\n  touch-action:pan-x pan-y;scrollbar-width:none;-webkit-overflow-scrolling:touch}\n .wlf-mobile .wlf-secrow__pages::-webkit-scrollbar{display:none}\n .wlf-mobile .wlf-secrow__pins{flex:none;max-width:none;overflow-x:auto;scrollbar-width:none}\n /* paginas de palco: so a tatica fica presa a altura (campinho fixo);\n    busca/boxes/lista/escritorio rolam na pagina, nada inalcancavel */\n .wlf-mobile .wlf-page:has(>.wlf-searchpage,>.wlf-listpeek,>.wlf-office-stage,\n  >.wlf-office-room){height:auto;min-height:100%;overflow:visible}\n .wlf-mobile .wlf-page>:is(.wlf-searchpage,.wlf-listpeek,.wlf-office-stage,\n  .wlf-office-room){flex:none!important}\n /* busca de jogadores: filtros compactos, lista visivel e rolavel */\n .wlf-mobile .wlf-searchpage{grid-template-rows:auto auto!important;gap:6px}\n .wlf-mobile .wlf-searchpage>.wlf-searchpage__strip{padding:6px}\n .wlf-mobile .wlf-searchpage__strip :is(.wlf-btn,.wlf-choice,.wlf-field){min-height:30px!important}\n .wlf-mobile .wlf-searchpage>.wlf-panel{max-height:none;overflow:visible}\n .wlf-mobile .wlf-searchpage__list{height:auto;display:flex;flex-direction:column}\n .wlf-mobile .wlf-searchpage__list .wlf-tablewrap{flex:none;height:44dvh;min-height:120px;\n  overflow:auto!important;touch-action:pan-x pan-y}\n .wlf-mobile .wlf-searchpage__side{max-height:44dvh;overflow-y:auto}\n .wlf-mobile .wlf-listpeek>.wlf-panel{max-height:none;overflow:visible}\n .wlf-mobile .wlf-listpeek__list{max-height:52dvh;overflow-y:auto}\n /* tatica: campinho inteiro na altura util, colunas com rolagem propria */\n .wlf-mobile .wlf-tac{grid-template-columns:232px minmax(0,1fr)!important;gap:6px}\n .wlf-mobile .wlf-tac>.wlf-tac__plate{overflow-y:auto!important;touch-action:pan-y;padding:6px}\n .wlf-mobile .wlf-tac__plate>.wlf-sechead{min-height:22px;padding-bottom:2px;margin-bottom:2px}\n .wlf-mobile .wlf-tac__plate .wlf-tac__pitch{flex:1 1 0!important;min-height:0!important;\n  display:flex!important;align-items:center;justify-content:center;overflow:hidden}\n .wlf-mobile .wlf-tac__board{height:100%!important;max-height:100%;width:auto!important;\n  aspect-ratio:460/560;max-width:100%;margin:0 auto}\n .wlf-mobile .wlf-tac__board>.wlf-board{height:100%;width:100%}\n .wlf-mobile .wlf-tac__plate>.wlf-panel__foot{max-height:38px}\n .wlf-mobile .wlf-tac>.wlf-tac__bar{max-height:34dvh;overflow-y:auto!important;touch-action:pan-y;padding:5px 6px}\n .wlf-mobile .wlf-tac__strips{max-height:none;overflow:visible}\n .wlf-mobile .wlf-tac>.wlf-tac__squadplate{overflow:hidden;padding:6px}\n .wlf-mobile .wlf-tac.has-panel{grid-template-columns:minmax(0,1fr) 280px!important}\n .wlf-mobile .wlf-squad__main,.wlf-mobile .wlf-squad__main.has-play{--board-w:220px!important}\n .wlf-mobile .wlf-office-dock__btn{min-height:30px;font-size:11px}\n .wlf-mobile .wlf-mailpage>.wlf-panel:first-child>.wlf-panel__body{max-height:132px}\n}\n/* ============================================================================\n   WLF v7 — FRENTE A: rolagem de todas as caixas (bloco ADICIONAL)\n   ----------------------------------------------------------------------------\n   Colar NO FIM do mobile.css, depois do bloco v6 (ver integracao.md).\n   Não substitui a v6: corrige o que ela deixou preso.\n\n   Diagnóstico resumido (detalhe em auditoria.md):\n   1. A tática continua com altura automática: `.wlf-tacpage>.wlf-tac.is-phone`\n      (especificidade 0,3,0 no CSS original) vence `.wlf-mobile .wlf-tac`\n      (0,2,0) da v5/v6, então a grade cresce com o elenco/instruções e é\n      clipada pela página `height:100%;overflow:hidden`. Nenhum scroller\n      interno tem faixa de rolagem — o dedo não rola nada.\n   2. O escritório foi \"solto\" na v6, mas o palco só tem filhos absolutos:\n      sem altura definida ele colapsa; e a v4 deixou\n      `.wlf-room-detail__page{overflow:visible!important}` clipado pelo\n      overlay `overflow:hidden`.\n   3. Linhas arrastáveis (`.wlf-benchrow`, `.wlf-sqline`, `.wlf-sqcard`) e o\n      cabeçalho dos boxes têm `touch-action:none` no CSS original: o dedo\n      começando neles nunca rola, mesmo com scroller certo em volta.\n   4. Vários contêineres de desktop (`max-height:100%` + `overflow:clip/\n      hidden` + filho `flex:0 1 auto`) viram armadilha quando a página\n      passa a fluir: o filho encolhe/clipa em vez de a página rolar.\n\n   Estratégia: UM scroller vertical por tela.\n   - Telas de palco (tática, boxes, escritório, bolas paradas/desenhos via\n     .wlf-splan, elenco com campinho): altura definida por flex (nunca\n     height:100% somado a secrow/pagehead), colunas rolam por dentro,\n     campinho inteiro e fixo.\n   - Telas de fluxo (mensagens, mercado, estádio, configurações,\n     treinamento, calendário, classificação e grades genéricas): a página\n     rola; painéis internos perdem max-height/clip para não prender nada.\n     Exceções com teto próprio: lista de mensagens, resultados da busca,\n     lista do listpeek e tabelas (horizontal).\n   - Modais/sheets/menus: corpo rola, cabeçalho/rodapé fixos.\n   - `touch-action:pan-y` nas linhas/cabeçalhos arrastáveis (rolagem\n     vertical vence; arrasto horizontal continua). Campinho, tokens,\n     campo de desenho e grips mantêm `touch-action:none` de propósito —\n     são áreas de arrasto/desenho e o layout em volta foi feito para\n     caber sem precisar rolar a partir delas.\n   ============================================================================ */\n@media (orientation:landscape) and (max-height:560px){\n\n /* ------------------------------------------------------------------ *\n  * 0. Utilitário do scroller-fix.js (rede de segurança em runtime)     *\n  * ------------------------------------------------------------------ */\n .wlf-v7-scroll{\n  overflow-y:auto!important;overflow-x:hidden;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-v7-scrollx{\n  overflow-x:auto!important;overflow-y:hidden;\n  touch-action:pan-x pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-v7-scroll.wlf-v7-scrollx{\n  overflow:auto!important;touch-action:pan-x pan-y}\n\n /* ------------------------------------------------------------------ *\n  * 1. Shell, faixa de abas e segmentos                                  *\n  * ------------------------------------------------------------------ */\n .wlf-shell.wlf-mobile:not(.wlf-standalone)>.wlf-shell__content>*{\n  touch-action:pan-x pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-mobile .wlf-secrow{flex:none!important}\n .wlf-mobile .wlf-secrow__pages,.wlf-mobile .wlf-secrow__pins{\n  min-width:0;overflow-x:auto!important;overflow-y:hidden!important;\n  touch-action:pan-x pan-y;-webkit-overflow-scrolling:touch;\n  scrollbar-width:none}\n .wlf-mobile .wlf-secrow__pins{flex:0 1 auto!important;max-width:38%}\n .wlf-mobile .wlf-seg{\n  overflow-x:auto!important;overflow-y:hidden!important;max-width:100%;\n  touch-action:pan-x pan-y;-webkit-overflow-scrolling:touch;\n  scrollbar-width:none}\n .wlf-mobile .wlf-seg__item{flex:none}\n /* tabelas: horizontal com o dedo, vertical passa para a página/caixa */\n .wlf-mobile .wlf-tablewrap{\n  overflow-x:auto!important;overflow-y:hidden;\n  touch-action:pan-x pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n\n /* ------------------------------------------------------------------ *\n  * 2. Cadeia de altura das telas de palco                               *\n  *    Página = flex coluna com altura definida; secrow/pagehead fixos; *\n  *    palco flex:1 min-height:0. Sem height:100% somado ao chrome.     *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-page:has(>.wlf-tac,>.wlf-boxes,>.wlf-office-stage,\n  >.wlf-office-room,>.wlf-splan,>.wlf-squad__main){\n  display:flex!important;flex-direction:column;\n  height:100%!important;min-height:0!important;overflow:hidden!important}\n .wlf-mobile .wlf-page>:is(.wlf-tac,.wlf-boxes,.wlf-office-stage,\n  .wlf-office-room,.wlf-splan,.wlf-squad__main){\n  flex:1 1 0!important;min-height:0!important;min-width:0;\n  height:auto!important;max-height:none!important}\n .wlf-mobile .wlf-page:has(>.wlf-tac,>.wlf-boxes,>.wlf-office-stage,\n  >.wlf-office-room,>.wlf-splan,>.wlf-squad__main)>\n  :is(.wlf-secrow,.wlf-pagehead,.wlf-squad__head,.wlf-squad__views,\n      .wlf-squad__lines,.wlf-facpage__bar){\n  flex:none!important}\n /* se o secrow for irmão da página dentro do scroller do shell, o\n    scroller vira flex coluna e a página recebe só o que sobra —\n    sem isso a página (height:100%) nasce 26px abaixo da dobra e o\n    overscroll-behavior:contain dos scrollers internos impede chegar lá */\n .wlf-shell.wlf-mobile .wlf-shell__content>*:has(>.wlf-secrow):has(\n  >.wlf-tacpage,>.wlf-page>:is(.wlf-tac,.wlf-boxes,.wlf-office-stage,\n  .wlf-office-room,.wlf-splan,.wlf-squad__main)){\n  display:flex!important;flex-direction:column;overflow:hidden!important}\n .wlf-shell.wlf-mobile .wlf-shell__content>*:has(>.wlf-secrow)>\n  .wlf-secrow{flex:none!important}\n .wlf-shell.wlf-mobile .wlf-shell__content>*:has(>.wlf-secrow)>\n  :is(.wlf-tacpage,.wlf-page){\n  flex:1 1 0!important;min-height:0!important;height:auto!important}\n\n /* ------------------------------------------------------------------ *\n  * 3. Tática (campinho fixo + barra/elenco/painel rolando)              *\n  *    Sub-abas instruções/visual/capitães/rival vivem no               *\n  *    .wlf-tac__panel (has-panel); bolas paradas e desenhos são       *\n  *    páginas próprias (.wlf-splan / .wlf-draw, seção 7).              *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-tacpage{\n  display:flex!important;flex-direction:column;\n  height:100%!important;min-height:0!important;overflow:hidden!important}\n .wlf-mobile .wlf-tacpage>:is(.wlf-secrow,.wlf-pagehead,\n  .wlf-squad__head,.wlf-squad__row-tools){flex:none!important}\n .wlf-mobile .wlf-tacpage>.wlf-tac{\n  flex:1 1 0!important;min-height:0!important;height:auto!important}\n .wlf-mobile .wlf-tac{\n  grid-template-rows:auto minmax(0,1fr)!important;\n  min-height:0!important;overflow:hidden!important}\n .wlf-mobile .wlf-tac.has-panel{grid-template-rows:minmax(0,1fr)!important}\n /* barra de ferramentas/instruções rápidas: teto + rolagem própria */\n .wlf-mobile .wlf-tac>.wlf-tac__bar{\n  min-height:0!important;max-height:40dvh;\n  overflow-y:auto!important;overflow-x:hidden;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-mobile .wlf-tac__strips{max-height:none!important;overflow:visible!important}\n /* coluna do campinho: cabeçalho e rodapé fixos, campo inteiro no meio;\n    a coluna em si NÃO rola (o campo já cabe) */\n .wlf-mobile .wlf-tac>.wlf-tac__plate{\n  display:flex!important;flex-direction:column;\n  min-height:0!important;max-height:100%!important;overflow:hidden!important}\n .wlf-mobile .wlf-tac__plate>.wlf-sechead{flex:none!important}\n .wlf-mobile .wlf-tac__plate .wlf-tac__pitch{\n  flex:1 1 0!important;min-height:0!important;height:auto!important;\n  display:flex!important;align-items:center;justify-content:center;\n  overflow:hidden!important;container-type:size!important}\n .wlf-mobile .wlf-tac__board{\n  height:100%!important;max-height:100%;width:auto!important;\n  aspect-ratio:460/560;max-width:100%;margin:0 auto}\n .wlf-mobile .wlf-tac__board>.wlf-board{height:100%!important;width:100%!important}\n .wlf-mobile .wlf-tac__plate>.wlf-panel__foot{\n  flex:none!important;max-height:44px;\n  overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n /* elenco à direita: corpo é o scroller (tabela ou lista de linhas) */\n .wlf-mobile .wlf-tac>.wlf-tac__squadplate{\n  display:flex!important;flex-direction:column;\n  min-height:0!important;max-height:100%!important;overflow:hidden!important}\n .wlf-mobile .wlf-tac__squadplate>:is(.wlf-sechead,.wlf-seg,\n  .wlf-swapside__head,.wlf-tac__livefilter){flex:none!important}\n .wlf-mobile .wlf-tac>.wlf-panel>.wlf-panel__body{\n  flex:1 1 0!important;min-height:0!important;height:auto!important;\n  overflow:auto!important;touch-action:pan-x pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n /* painel de sub-aba (instruções/visual/capitães/rival): rola inteiro;\n    cabeçalho de abas fica fixo no topo do painel */\n .wlf-mobile .wlf-tac>.wlf-tac__panel{\n  display:flex!important;flex-direction:column;\n  min-height:0!important;max-height:100%!important;overflow:hidden!important}\n .wlf-mobile .wlf-tac__panel>.wlf-tac__panelhead{flex:none!important}\n .wlf-mobile .wlf-tac__panel>:not(.wlf-tac__panelhead){\n  flex:1 1 0;min-height:0;overflow-y:auto!important;overflow-x:hidden;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n /* dentro do painel nada pode clipar: grades de instruções, capitães\n    (.wlf-roles), visual e ordens fluem e quem rola é o painel */\n .wlf-mobile .wlf-tac__panel :is(.wlf-ipanel,.wlf-visual,.wlf-tac__man,\n  .wlf-tac__col,.wlf-tac__rows,.wlf-pord,.wlf-roles,.wlf-ipanel__col,\n  .wlf-ipanel__rows,.wlf-ipanel__triggers){\n  min-height:0;max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-ipanel__pitch .wlf-diag{max-height:min(46dvh,220px)}\n\n /* ------------------------------------------------------------------ *\n  * 4. Elenco (campinho + banco/lista)                                   *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-squad__main,.wlf-mobile .wlf-squad__main.has-play{\n  min-height:0!important}\n .wlf-mobile .wlf-squad__main>*{\n  min-height:0!important;max-height:100%;\n  overflow-y:auto!important;overflow-x:hidden;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n /* coluna do campinho não rola: campo dimensionado pela altura */\n .wlf-mobile .wlf-squad__main>.wlf-squad__pitch{\n  display:flex!important;flex-direction:column;overflow:hidden!important}\n .wlf-mobile .wlf-squad__pitch>:not(.wlf-pitchwrap){flex:none!important}\n .wlf-mobile .wlf-squad__pitch .wlf-pitchwrap{\n  flex:1 1 0!important;min-height:0!important;display:flex!important;\n  align-items:center;justify-content:center;overflow:hidden!important}\n .wlf-mobile .wlf-squad__pitch .wlf-board{\n  height:100%!important;max-height:100%;width:auto!important;\n  aspect-ratio:460/560;max-width:100%;margin:0 auto}\n .wlf-mobile .wlf-squad__bench{\n  display:flex!important;flex-direction:column;overflow:hidden!important}\n .wlf-mobile .wlf-squad__bench>:is(.wlf-sechead,.wlf-autopick,\n  .wlf-roles,.wlf-seg){flex:none!important}\n .wlf-mobile .wlf-benchlist{\n  position:static!important;inset:auto!important;\n  flex:1 1 0!important;min-height:0!important;\n  overflow-y:auto!important;overflow-x:hidden;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n /* lista do elenco em tabela/linhas (sem campinho): página rola */\n .wlf-mobile .wlf-squad .wlf-tablewrap{overflow-y:hidden}\n\n /* ------------------------------------------------------------------ *\n  * 5. Mensagens: lista com teto rolando + detalhe fluindo na página    *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-mailpage{\n  grid-template-rows:none!important;overflow:visible!important;\n  align-items:start}\n .wlf-mobile .wlf-mailpage>*{\n  min-height:0!important;max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-mailpage>.wlf-panel:first-child>.wlf-panel__body,\n .wlf-mobile .wlf-mailpage__list .wlf-panel__body{\n  max-height:38dvh!important;overflow-y:auto!important;overflow-x:hidden;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-mobile .wlf-readpane,.wlf-mobile .wlf-readpane__body,\n .wlf-mobile .wlf-maildoc,.wlf-mobile .wlf-maildoc__body{\n  min-height:0;max-height:none!important;overflow:visible!important}\n\n /* ------------------------------------------------------------------ *\n  * 6. Escritório: palco com altura definida; detalhe rola no overlay   *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-office-stage{\n  min-height:0!important;height:auto!important;max-height:none!important;\n  overflow:clip!important}\n .wlf-mobile .wlf-office-room{\n  min-height:0!important;overflow:clip!important}\n .wlf-mobile .wlf-office-room{\n  grid-template-rows:minmax(0,1fr)!important}\n .wlf-mobile .wlf-office-room.is-open{\n  grid-template-columns:minmax(0,1.05fr) minmax(0,1fr)!important;\n  grid-template-rows:minmax(0,1fr)!important}\n .wlf-mobile .wlf-office-room>*{min-height:0!important;min-width:0}\n .wlf-mobile .wlf-office-room__scene{\n  min-height:0!important;height:auto!important;overflow:clip!important}\n .wlf-mobile .wlf-office-overlay{overflow:hidden!important}\n .wlf-mobile .wlf-office-overlay__plate{\n  height:100%!important;min-height:0!important;max-height:100%;\n  display:flex!important;flex-direction:column;overflow:hidden!important}\n .wlf-mobile .wlf-room-detail{\n  flex:1 1 0!important;min-height:0!important;max-height:100%;\n  display:flex!important;flex-direction:column;overflow:hidden!important}\n .wlf-mobile .wlf-room-detail__head{flex:none!important}\n /* desfaz o overflow:visible!important da v4, que clipava no overlay */\n .wlf-mobile .wlf-room-detail__page{\n  flex:1 1 0!important;min-height:0!important;\n  overflow-y:auto!important;overflow-x:hidden!important;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-mobile .wlf-room-detail__page>*{flex:none!important}\n .wlf-mobile .wlf-room-detail__page>.wlf-panel{\n  max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-room-detail__page>.wlf-panel>.wlf-panel__body{\n  max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-room-talks,.wlf-mobile .wlf-office-conference,\n .wlf-mobile .wlf-office-life{\n  min-height:0;max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-office__talks{\n  grid-template-rows:none!important;overflow:visible!important;\n  align-items:start}\n .wlf-mobile .wlf-office__talks>*{\n  min-height:0!important;max-height:none!important;overflow:visible!important}\n /* dock do escritório desliza se não couber */\n .wlf-mobile .wlf-office-dock{\n  max-width:100%;overflow-x:auto!important;overflow-y:hidden;\n  touch-action:pan-x pan-y;scrollbar-width:none;flex-wrap:nowrap!important}\n .wlf-mobile .wlf-office-dock__btn{flex:none}\n\n /* ------------------------------------------------------------------ *\n  * 7. Bolas paradas (.wlf-splan) e desenhos (.wlf-draw)                *\n  *    Splan vira palco de 3 colunas compactas (lista | campo | forma-  *\n  *    lário), cada coluna rolando; desenho flui na página com campo    *\n  *    maior que o teto de desktop (100dvh-260px).                      *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-splan{\n  grid-template-columns:190px minmax(0,1fr) 212px!important;\n  grid-template-rows:minmax(0,1fr)!important;\n  min-height:0!important;overflow:hidden!important}\n .wlf-mobile .wlf-splan>.wlf-panel{\n  display:flex!important;flex-direction:column;\n  min-height:0!important;max-height:100%!important;overflow:hidden!important}\n .wlf-mobile .wlf-splan>.wlf-splan__list{align-self:stretch!important}\n .wlf-mobile .wlf-splan>.wlf-panel>:is(.wlf-sechead,.wlf-splan__foot){\n  flex:none!important}\n .wlf-mobile .wlf-splan>.wlf-panel>.wlf-panel__body{\n  flex:1 1 0!important;min-height:0!important;\n  overflow-y:auto!important;overflow-x:hidden;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-mobile .wlf-splan__pitch{\n  flex:1 1 0!important;min-height:0!important;overflow:hidden!important}\n .wlf-mobile .wlf-draw{\n  grid-template-columns:minmax(0,1fr) 240px!important;\n  align-items:start;overflow:visible!important}\n .wlf-mobile .wlf-draw__pitch .wlf-board{\n  width:min(100%,calc((100dvh - 118px)*.714))!important}\n .wlf-mobile .wlf-draw__half{\n  width:min(100%,calc((100dvh - 118px)*400/302))!important}\n .wlf-mobile .wlf-draw__tools{\n  max-height:none!important;overflow:visible!important}\n\n /* ------------------------------------------------------------------ *\n  * 8. Mercado / busca de jogadores / observados                        *\n  *    Página flui; resultados com teto rolando nos dois eixos;         *\n  *    coluna lateral (peek/orçamento) flui sem clip.                   *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-searchpage,.wlf-mobile .wlf-listpeek{\n  overflow:visible!important;align-items:start}\n .wlf-mobile .wlf-searchpage>.wlf-panel,\n .wlf-mobile .wlf-listpeek>.wlf-panel{\n  min-height:0!important;max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-searchpage__list .wlf-tablewrap{\n  height:46dvh!important;min-height:120px;\n  overflow:auto!important;touch-action:pan-x pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-mobile .wlf-searchpage__side{\n  height:auto!important;min-height:0!important;max-height:none!important;\n  overflow:visible!important}\n .wlf-mobile .wlf-searchpage__side>.wlf-panel{\n  flex:none!important;min-height:0!important;max-height:none!important;\n  overflow:visible!important}\n .wlf-mobile .wlf-searchpage__side>.wlf-panel>.wlf-panel__body,\n .wlf-mobile .wlf-listpeek>.wlf-panel>.wlf-panel__body{\n  max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-listpeek__list{\n  max-height:52dvh!important;overflow-y:auto!important;overflow-x:hidden;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-mobile .wlf-scout__mlist{\n  max-height:44dvh;overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-mobile .wlf-filterpanel__body{\n  max-height:none!important;overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n\n /* ------------------------------------------------------------------ *\n  * 9. Dashboard (boxes): palco rola, corpo de cada box rola            *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-boxes{\n  display:flex!important;flex-direction:column;\n  min-height:0!important;overflow:hidden!important}\n .wlf-mobile .wlf-boxes>:is(.wlf-boxes__chooser,.wlf-boxes__hint){\n  flex:none!important}\n .wlf-mobile .wlf-boxes__stage{\n  flex:1 1 0!important;min-height:0!important;\n  overflow-y:auto!important;overflow-x:hidden!important;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-mobile .wlf-boxes__field>.wlf-box{\n  display:flex!important;flex-direction:column;overflow:clip!important}\n .wlf-mobile .wlf-box>:is(.wlf-box__head,.wlf-box__bar,.wlf-box__foot){\n  flex:none!important}\n .wlf-mobile .wlf-box__body{\n  flex:1 1 0!important;min-height:0!important;\n  overflow-y:auto!important;overflow-x:hidden!important;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n /* listas \"fit\" dentro do box: o JS já esconde o que não cabe\n    ([hidden]); liberar a rolagem alcança o resto sem mudar o layout */\n .wlf-mobile .wlf-box__body :is(.wlf-fitlist,.wlf-fitrows){\n  overflow-y:auto!important;overflow-x:hidden;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-mobile .wlf-boxcat__list{\n  max-height:min(52dvh,320px);overflow-y:auto!important;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n\n /* ------------------------------------------------------------------ *\n  * 10. Modais, sheets, diálogos, menus, telefone do jogo, partida      *\n  * ------------------------------------------------------------------ */\n .wlf-modal__box,.wlf-sheet,.wlf-dialog{\n  max-height:calc(100dvh - 12px)!important}\n .wlf-modal__box,.wlf-sheet{display:flex!important;flex-direction:column}\n .wlf-modal__head,.wlf-modal__foot,.wlf-sheet__head,\n .wlf-sheet__grab,.wlf-dialog__actions{flex:none!important}\n .wlf-modal__body,.wlf-sheet__body{\n  flex:1 1 0!important;min-height:0!important;\n  overflow-y:auto!important;overflow-x:hidden;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-sheet.wlf-filterpanel>.wlf-sheet__body{overflow:hidden!important}\n .wlf-dialog{\n  overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-menu{\n  max-height:calc(100dvh - 12px);\n  overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-menu__in{min-height:0;max-height:inherit}\n .wlf-menu__list,.wlf-menu__aside{\n  min-height:0;overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n /* menus com miolo overflow:hidden (contexto do jogador, comparar):\n    quem rola é a lista interna; se não houver, o menu inteiro rola */\n .wlf-pctx.wlf-menu>.wlf-menu__in,\n .wlf-cmppick__menu>.wlf-menu__in{\n  min-height:0;overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-cmppick__scroll{\n  flex:1 1 auto!important;min-height:0!important;\n  overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-bellpop__body{\n  max-height:min(72dvh,520px);overflow-y:auto!important;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-mobile .wlf-secrow__menu{\n  max-height:calc(100dvh - 92px)!important;overflow-y:auto!important;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-phone__device{height:min(100%,calc(100dvh - 12px))!important}\n .wlf-phone__scroll{\n  flex:1 1 0!important;min-height:0!important;\n  overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-entry__body{\n  overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-matchmgr__scroll{\n  overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-matchmgr__scroll.is-fixed{overflow:hidden!important}\n .wlf-matchmgr__scroll>.wlf-squad.is-fixed,\n .wlf-entry__board .wlf-squad{height:100%!important;min-height:0!important}\n .wlf-matchmgr__page>.wlf-page{\n  flex:1 1 0!important;min-height:0!important;overflow-y:auto!important;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n\n /* ------------------------------------------------------------------ *\n  * 11. Estádio e instalações (facpage)                                  *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-stadium-page{\n  max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-stadium-page>*{flex:none!important}\n .wlf-mobile .wlf-stadprev__stage{\n  width:min(100%,calc(62dvh*16/9));margin-inline:auto}\n .wlf-mobile .wlf-stadupg__list,.wlf-mobile .wlf-stadprev__seatbox{\n  max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-facpage{\n  min-height:0;max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-facpage__grid{\n  grid-template-columns:minmax(0,1fr)!important;\n  grid-template-rows:none!important;overflow:visible!important}\n .wlf-mobile .wlf-facpage__main,.wlf-mobile .wlf-facpage__side{\n  min-height:0!important;max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-facpage__body{\n  flex:none!important;max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-facpage__campus{\n  flex:none!important;min-height:180px;max-height:52dvh;\n  overflow:hidden!important}\n\n /* ------------------------------------------------------------------ *\n  * 12. Configurações: fluxo na página, nada com teto interno           *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-settings{max-width:none}\n .wlf-mobile .wlf-settings :is(.wlf-panel,.wlf-panel__body,.wlf-group,\n  .wlf-setq,.wlf-setq__rows){\n  max-height:none!important;overflow:visible!important}\n\n /* ------------------------------------------------------------------ *\n  * 13. Treinamento/desenvolvimento (.wlf-pd, semana, instalações)      *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-pd__grid{\n  grid-template-columns:minmax(0,1fr)!important;\n  grid-template-rows:none!important;overflow:visible!important}\n .wlf-mobile .wlf-pd__side,.wlf-mobile .wlf-pd__main{\n  min-height:0!important;max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-pd__side>.wlf-panel__body,\n .wlf-mobile .wlf-pd__main>.wlf-panel{\n  max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-pd__main>.wlf-panel>.wlf-tablewrap{\n  overflow-x:auto!important;overflow-y:hidden!important}\n .wlf-mobile .wlf-week__body{\n  grid-template-columns:minmax(0,1fr)!important;\n  grid-template-rows:none!important;overflow:visible!important}\n .wlf-mobile .wlf-week__body>.wlf-listpitch{\n  min-height:min(300px,62dvh)!important;max-height:none!important}\n .wlf-mobile .wlf-week__list{\n  min-height:0;max-height:none!important;overflow:visible!important}\n\n /* ------------------------------------------------------------------ *\n  * 14. Calendário, fixtures e classificação                             *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-cal__days{\n  overflow-x:auto!important;overflow-y:hidden;\n  touch-action:pan-x pan-y;-webkit-overflow-scrolling:touch;\n  scrollbar-width:none}\n .wlf-mobile .wlf-fx,.wlf-mobile .wlf-mx{\n  grid-template-rows:none!important;overflow:visible!important;\n  align-items:start}\n .wlf-mobile .wlf-fx>*,.wlf-mobile .wlf-mx>*{\n  min-height:0!important;max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-mx__weeks,.wlf-mobile .wlf-mx__side{\n  max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-tournament-tables,\n .wlf-mobile .wlf-tournament-tables__panes{\n  grid-template-rows:none!important;overflow:visible!important}\n .wlf-mobile .wlf-tournament-tables__panes>.wlf-panel{\n  max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-tournament-tables__panes>.wlf-panel>.wlf-panel__body{\n  max-height:none!important;overflow:visible!important}\n /* chaveamento: teto de altura e rolagem nos dois eixos, em vez de\n    uma caixa de altura calculada maior que a tela */\n .wlf-mobile .wlf-knockout>.wlf-knockout__body{\n  max-height:58dvh;overflow:auto!important;\n  touch-action:pan-x pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-mobile .wlf-progresscal__box{\n  max-height:calc(100dvh - 16px)!important;overflow:hidden!important}\n .wlf-mobile .wlf-progresscal__days{\n  min-height:0;overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-mobile .wlf-daygrid{overflow:hidden!important}\n\n /* ------------------------------------------------------------------ *\n  * 15. Grades e painéis genéricos em página de fluxo                    *\n  *    (split/grid2/stack/clubhub/social/perfil/conversas/finanças/    *\n  *    análise): sem clip nem max-height:100% prendendo o conteúdo;     *\n  *    quem rola é a página. Só vale dentro de .wlf-page — dentro de    *\n  *    modal/box o scroller interno original continua mandando.         *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-page>:is(.wlf-split,.wlf-grid2,.wlf-stack,\n  .wlf-clubhub,.wlf-social,.wlf-saves,.wlf-pp__body,.wlf-talkpage,\n  .wlf-talkdesk,.wlf-finance,.wlf-analysis){\n  min-height:0!important;max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-page :is(.wlf-split,.wlf-grid2,.wlf-clubhub,\n  .wlf-social,.wlf-pp__body,.wlf-talkpage,.wlf-talkdesk)>*{\n  min-height:0!important;max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-page .wlf-panel{\n  max-height:none;min-width:0}\n .wlf-mobile .wlf-page .wlf-panel>.wlf-panel__body{\n  flex:none;height:auto;min-height:0;max-height:none;\n  overflow:visible}\n /* exceções: corpos que são scroller de verdade nas telas de palco */\n .wlf-mobile .wlf-tac>.wlf-panel>.wlf-panel__body,\n .wlf-mobile .wlf-splan>.wlf-panel>.wlf-panel__body,\n .wlf-mobile .wlf-squad__main .wlf-panel>.wlf-panel__body{\n  flex:1 1 0!important;min-height:0!important;overflow:auto!important}\n .wlf-mobile .wlf-pp__col,.wlf-mobile .wlf-pp__tabscroll,\n .wlf-mobile .wlf-talkpage__body,.wlf-mobile .wlf-talkdesk__steps,\n .wlf-mobile .wlf-talkdesk__fields{\n  max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-analysis__panes,.wlf-mobile .wlf-finance__halves{\n  grid-template-rows:none!important;overflow:visible!important;\n  align-items:start}\n .wlf-mobile .wlf-analysis__pane,.wlf-mobile .wlf-finance__half,\n .wlf-mobile .wlf-finance__lines{\n  max-height:none!important;overflow:visible!important}\n .wlf-mobile .wlf-analysis__pane>.wlf-panel__body,\n .wlf-mobile .wlf-finance__half>.wlf-panel__body,\n .wlf-mobile .wlf-finance__lines>.wlf-panel__body{\n  flex:none!important;max-height:none!important;overflow:visible!important}\n\n /* ------------------------------------------------------------------ *\n  * 16. Dedo nas linhas/cabeçalhos arrastáveis                           *\n  *    touch-action:none do original impedia qualquer rolagem a partir  *\n  *    deles. pan-y: rolagem vertical vence, arrasto horizontal segue.  *\n  *    Campinho/tokens/desenho/grips ficam como estão (seção 3/7/9).    *\n  * ------------------------------------------------------------------ */\n .wlf-mobile :is(.wlf-benchrow,.wlf-sqline,.wlf-sqcard,.wlf-sqrow,\n  .wlf-box__head,.wlf-sparkwrap__stage){\n  touch-action:pan-y!important}\n}\n/* WLF v7 Frente C — camada de memória (acrescentar ao fim do mobile.css v6).\n   Só landscape baixo + pointer coarse (iPhone horizontal).\n   Objetivo: menos camadas do compositor e menos pintura fora de tela. */\n@media (orientation:landscape) and (max-height:560px) and (pointer:coarse){\n  /* backdrop-filter obriga o Safari a manter cópias borradas da tela\n     atrás de cada painel/modal (17 usos no CSS principal). */\n  *,*::before,*::after{\n    backdrop-filter:none!important;\n    -webkit-backdrop-filter:none!important;\n  }\n  /* Ticker: lane com width:max-content duplicada + will-change cria\n     uma camada larga permanente animando. Parar a animação libera a\n     camada; o conteúdo continua legível/deslizável. Se o Patrick\n     preferir o ticker andando, remover só este bloco. */\n  .wlf-ticker__lane{animation:none!important;will-change:auto!important}\n  /* Imagens fora da tela não precisam de bitmap decodificado retido\n     pelo layout; content-visibility ajuda em listas longas.\n     contain-intrinsic-size evita salto de scrollbar. */\n  .wlf-panel,.wlf-card{content-visibility:auto;contain-intrinsic-size:auto 120px}\n}\n\n/* ===== WLF v8: Mercado compacto ===== */\n/* ============================================================================\n   WLF v8 — FRENTE MERCADO (fragmento ADITIVO: colar no FIM do mobile-v7.css)\n   Sem JS. Escopo: .wlf-mobile .wlf-page--fixed (raiz do TransfersView;\n   a outra pagina --fixed, AgentPage, so tem .wlf-talkpage dentro, sem\n   searchpage/listpeek/dd/dirgrid) + .wlf-filterpanel/.wlf-attrpanel\n   (classes que so o PlayerSearch usa; o painel e popover/sheet em portal,\n   fora da arvore da pagina). Nenhuma regra generica de controle fora\n   desse escopo: densidade das outras telas intacta.\n\n   CAUSA-RAIZ dos filtros gigantes (ver auditoria.md): os blocos v3/v4 do\n   mobile.css tem .wlf-dropdown{min-height:44px!important} e\n   .wlf-check{min-height:40px!important} SEM escopo .wlf-mobile. A\n   densidade FM da v6 so trocou os tokens (--h-choice:30px etc.) e\n   rebaixou btn/choice/seg/field — dropdown e check continuaram 44/40px.\n   O strip do PlayerSearch tem 11 controles em flex-wrap (largura somada\n   >1.300px): 3 linhas de 40-44px + cabecalho da lista com outra linha\n   de checks de 40px. Sobravam ~120px de lista visivel.\n\n   CONTAS 844x390 (chrome v6/v7: strip 14 + tabbar 38 + safe-area <=4\n   = 56px embaixo; padding do conteudo 4+4; secrow 26 + gap da pagina 6):\n     altura util da sub-aba = 390-56-8-26-6 = 294px  (--wlf-mkt-h)\n     Buscar: strip 40 (5+30+5) + gap 6 + linha lista/lateral 248\n             lista: padding 12 + sechead 28+4 + tabela 204\n                    (cabecalho 24 + ~6,6 linhas de 27 visiveis, rola)\n             lateral 264px de largura, altura 248, rolagem propria\n                    (peek + orcamento empilhados, sem corte a direita)\n             lista 844-16(padding)-264-6(gap) = 558px; colunas rolam\n                    dentro da tabela, nunca na pagina\n     Listpeek (Propostas/Observados/lista/Negociacoes/Sugestoes/\n             Olheiro/Mundo): intro ~34 + ferramentas/filtros 35 +\n             lista flex:1 (~205px) rolando; peek 264px rolando sozinho\n   ============================================================================ */\n@media (orientation:landscape) and (max-height:560px){\n\n .wlf-mobile .wlf-page--fixed{--wlf-mkt-h:calc(100dvh - 96px)}\n\n /* ------------------------------------------------------------------ *\n  * 0. Controles do Mercado: 28-32px, fonte 11-12px                     *\n  *    (rebaixa os min-height:44/40px !important dos blocos v3/v4)      *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-page--fixed :is(.wlf-dropdown,.wlf-check,.wlf-btn,\n  .wlf-choice,.wlf-seg__item,.wlf-field){font-size:12px}\n .wlf-mobile .wlf-page--fixed .wlf-dropdown{\n  height:30px;min-height:30px!important;min-width:0;gap:5px;\n  padding:0 7px 0 9px}\n .wlf-mobile .wlf-page--fixed .wlf-dropdown__arrow{width:12px;height:12px}\n .wlf-mobile .wlf-page--fixed .wlf-check{\n  min-width:0!important;min-height:30px!important;gap:5px}\n .wlf-mobile .wlf-page--fixed .wlf-check--text{padding-right:4px}\n .wlf-mobile .wlf-page--fixed .wlf-check__box{width:18px;height:18px}\n .wlf-mobile .wlf-page--fixed .wlf-btn{\n  height:30px;min-height:30px!important;padding-inline:9px;font-size:11.5px!important}\n .wlf-mobile .wlf-page--fixed .wlf-btn--sm{\n  height:28px;min-height:28px!important;padding-inline:8px}\n .wlf-mobile .wlf-page--fixed .wlf-b{--b-h:30px;min-height:30px;\n  padding-inline:9px;font-size:11.5px}\n .wlf-mobile .wlf-page--fixed .wlf-b--sm{--b-h:28px;min-height:28px;\n  padding-inline:8px;font-size:11.5px}\n .wlf-mobile .wlf-page--fixed :is(.wlf-choice,.wlf-seg__item){\n  height:28px;min-height:28px!important;padding-inline:8px;font-size:11.5px!important}\n .wlf-mobile .wlf-page--fixed .wlf-field{height:30px;padding-inline:8px;gap:5px}\n .wlf-mobile .wlf-page--fixed .wlf-field input{font-size:12px}\n .wlf-mobile .wlf-page--fixed .wlf-iconbtn{width:30px;height:30px;flex:none}\n .wlf-mobile .wlf-page--fixed .wlf-panel{padding:6px!important}\n\n /* ------------------------------------------------------------------ *\n  * 1. Faixa de sub-abas: orcamento (note) sem sair da tela             *\n  *    .wlf-secrow__note era flex:none + nowrap: empurrava/cortava a    *\n  *    direita. Agora as abas rolam e a nota tem teto com ellipsis.     *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-page--fixed>.wlf-secrow{gap:6px}\n .wlf-mobile .wlf-page--fixed>.wlf-secrow .wlf-secrow__pages{\n  flex:1 1 auto;min-width:0}\n .wlf-mobile .wlf-page--fixed>.wlf-secrow .wlf-secrow__note{\n  flex:0 1 auto;min-width:0;max-width:44%;overflow:hidden;\n  text-overflow:ellipsis;padding-inline:4px;font-size:10.5px}\n .wlf-mobile .wlf-page--fixed>.wlf-secrow .wlf-secrow__pins{max-width:24%}\n\n /* ------------------------------------------------------------------ *\n  * 2. BUSCAR JOGADORES (.wlf-searchpage, PlayerSearch)                 *\n  *    Grade com altura definida: strip fixo em cima, lista/lateral     *\n  *    dividem o resto. Nada de pagina fluindo com lista espremida.     *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-page--fixed .wlf-searchpage{\n  grid-template-columns:minmax(0,1fr) 264px!important;\n  grid-template-rows:auto minmax(0,1fr)!important;gap:6px;\n  height:var(--wlf-mkt-h);min-height:220px;align-items:stretch;\n  overflow:hidden}\n .wlf-mobile .wlf-page--fixed .wlf-searchpage.is-alone{\n  grid-template-columns:minmax(0,1fr)!important}\n .wlf-mobile .wlf-page--fixed .wlf-searchpage>.wlf-panel{\n  min-height:0!important;max-height:100%!important;overflow:hidden!important}\n\n /* strip de filtros: UMA linha de 30px rolando na horizontal.\n    Ordem visual (DOM verificado no PlayerSearch: 1 busca, 2 posicao,\n    3 idade, 4 forca, 5 status, 6 emprestimo, 7 cabe no orcamento,\n    8 ordenacao, 9 todos os filtros, 10 fim/colunas/salvos):\n    o que o Patrick usa fica na primeira tela (~802px de 816 uteis);\n    status/emprestimo/ordenacao/salvos seguem a um deslize — e todos\n    tambem existem dentro do painel \"Todos os filtros\". */\n .wlf-mobile .wlf-page--fixed .wlf-searchpage>.wlf-searchpage__strip{\n  padding:5px 6px!important}\n .wlf-mobile .wlf-page--fixed .wlf-search__strip{gap:0;min-width:0}\n .wlf-mobile .wlf-page--fixed .wlf-search__row{\n  flex-wrap:nowrap;gap:6px;overflow-x:auto;overflow-y:hidden;\n  touch-action:pan-x pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain;scrollbar-width:none;\n  scroll-padding-inline:6px;padding-bottom:1px}\n .wlf-mobile .wlf-page--fixed .wlf-search__row::-webkit-scrollbar{display:none}\n .wlf-mobile .wlf-page--fixed .wlf-search__row>*{flex:none}\n .wlf-mobile .wlf-page--fixed .wlf-search__row>.wlf-search__q{flex:0 0 146px}\n .wlf-mobile .wlf-page--fixed .wlf-search__row>.wlf-dropdown{\n  flex:0 0 104px;width:104px}\n .wlf-mobile .wlf-page--fixed .wlf-search__range{gap:3px}\n .wlf-mobile .wlf-page--fixed .wlf-search__rangelabel{\n  padding-right:1px;font-size:11px}\n .wlf-mobile .wlf-page--fixed .wlf-search__range .wlf-dropdown{\n  flex:0 0 45px;width:45px;min-width:0;padding-inline:6px 4px}\n .wlf-mobile .wlf-page--fixed .wlf-search__row>:nth-child(7){order:5}\n .wlf-mobile .wlf-page--fixed .wlf-search__row>:nth-child(9){order:6}\n .wlf-mobile .wlf-page--fixed .wlf-search__row>:nth-child(5){order:7}\n .wlf-mobile .wlf-page--fixed .wlf-search__row>:nth-child(6){order:8}\n .wlf-mobile .wlf-page--fixed .wlf-search__row>:nth-child(8){order:9}\n .wlf-mobile .wlf-page--fixed .wlf-search__row>:nth-child(10){order:10}\n .wlf-mobile .wlf-page--fixed .wlf-search__morebtn{padding-inline:9px}\n .wlf-mobile .wlf-page--fixed .wlf-search__sort .wlf-dropdown{width:96px}\n .wlf-mobile .wlf-page--fixed .wlf-search__end{margin-left:0;gap:5px}\n .wlf-mobile .wlf-page--fixed .wlf-search__end .wlf-dropdown{\n  width:118px;max-width:118px}\n /* chips de atributos ativos: uma linha rolando, nao uma segunda faixa */\n .wlf-mobile .wlf-page--fixed .wlf-search__attrchips{\n  flex-wrap:nowrap;gap:5px;padding-top:5px;overflow-x:auto;overflow-y:hidden;\n  touch-action:pan-x pan-y;scrollbar-width:none}\n .wlf-mobile .wlf-page--fixed .wlf-search__attrchips::-webkit-scrollbar{display:none}\n .wlf-mobile .wlf-page--fixed .wlf-search__attrchips>*{flex:none}\n .wlf-mobile .wlf-page--fixed .wlf-attrchip{\n  min-height:24px;padding-inline:7px;font-size:11px}\n .wlf-mobile .wlf-page--fixed .wlf-search__attrchipslabel{font-size:11px}\n\n /* lista de resultados: o foco. Cabecalho em uma linha rolando\n    (atributos/pacote/elegibilidade/olheiro/transferencia/emprestimo),\n    tabela ocupando todo o resto e rolando nos dois eixos. */\n .wlf-mobile .wlf-page--fixed .wlf-searchpage__list{\n  height:auto;min-height:0;display:flex;flex-direction:column}\n .wlf-mobile .wlf-page--fixed .wlf-searchpage__list>.wlf-sechead{\n  flex:none;flex-wrap:nowrap;min-height:28px;margin-bottom:4px;gap:6px}\n .wlf-mobile .wlf-page--fixed .wlf-search__interest{\n  flex:1 1 auto;min-width:0;margin-left:0;flex-wrap:nowrap;gap:5px;\n  overflow-x:auto;overflow-y:hidden;touch-action:pan-x pan-y;\n  scrollbar-width:none}\n .wlf-mobile .wlf-page--fixed .wlf-search__interest::-webkit-scrollbar{display:none}\n .wlf-mobile .wlf-page--fixed .wlf-search__interest>*{flex:none}\n .wlf-mobile .wlf-page--fixed .wlf-search__interest .wlf-dropdown{\n  width:auto;max-width:124px}\n .wlf-mobile .wlf-page--fixed .wlf-search__interest .wlf-check{font-size:11.5px}\n .wlf-mobile .wlf-page--fixed .wlf-searchpage__list .wlf-recent{\n  flex:none;flex-wrap:nowrap;gap:6px;padding:3px 0;overflow-x:auto;\n  overflow-y:hidden;scrollbar-width:none}\n .wlf-mobile .wlf-page--fixed .wlf-searchpage__list .wlf-recent::-webkit-scrollbar{display:none}\n .wlf-mobile .wlf-page--fixed .wlf-searchpage__list .wlf-recent__row{\n  flex:none;flex-wrap:nowrap;overflow:visible;gap:5px}\n .wlf-mobile .wlf-page--fixed .wlf-searchpage__list .wlf-tablewrap{\n  flex:1 1 0!important;height:auto!important;min-height:0;\n  overflow:auto!important;touch-action:pan-x pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-mobile .wlf-page--fixed .wlf-searchpage .wlf-table.wlf-search{\n  --t-name-min:118px}\n .wlf-mobile .wlf-page--fixed .wlf-search th.watch,\n .wlf-mobile .wlf-page--fixed .wlf-search td.watch{width:36px}\n\n /* lateral: detalhe (peek) + orcamento empilhados em 264px com\n    rolagem propria — sem sobrepor a lista e sem corte a direita */\n .wlf-mobile .wlf-page--fixed .wlf-searchpage__side{\n  height:auto;min-height:0;max-height:none!important;gap:6px;\n  overflow-y:auto!important;overflow-x:hidden;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-mobile .wlf-page--fixed .wlf-searchpage__side>.wlf-panel{\n  flex:none!important;min-height:0!important;max-height:none!important;\n  overflow:visible!important;min-width:0}\n .wlf-mobile .wlf-page--fixed .wlf-searchpage__peek{padding:0!important}\n .wlf-mobile .wlf-page--fixed .wlf-searchpage__budget{padding:0!important}\n\n /* tabela densa so no Mercado */\n .wlf-mobile .wlf-page--fixed :is(.wlf-searchpage,.wlf-listpeek) .wlf-table th{\n  height:24px!important;font-size:10.5px!important}\n .wlf-mobile .wlf-page--fixed :is(.wlf-searchpage,.wlf-listpeek) .wlf-table td{\n  height:27px!important;font-size:11.5px!important}\n\n /* ------------------------------------------------------------------ *\n  * 3. Detalhe do jogador + orcamento (peek/budgetcard/offerbox)        *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-page--fixed .wlf-manpeek__body{gap:5px;padding:6px 8px}\n .wlf-mobile .wlf-page--fixed .wlf-manpeek__tabs{padding:5px 8px 0}\n .wlf-mobile .wlf-page--fixed .wlf-manpeek__stats{padding-inline:8px}\n .wlf-mobile .wlf-page--fixed .wlf-quickbid{margin:5px 8px 0;padding:6px;gap:5px}\n .wlf-mobile .wlf-page--fixed .wlf-quickbid__steps{gap:5px}\n .wlf-mobile .wlf-page--fixed .wlf-quickbid__steps>.wlf-btn{flex:1 1 62px}\n .wlf-mobile .wlf-page--fixed .wlf-offerbox{padding:7px;gap:3px 8px}\n .wlf-mobile .wlf-page--fixed .wlf-offerbox b{font-size:16px}\n .wlf-mobile .wlf-page--fixed .wlf-offerbox__side b{font-size:13px}\n .wlf-mobile .wlf-page--fixed .wlf-offer__actions{gap:5px}\n .wlf-mobile .wlf-page--fixed .wlf-budgetcard{\n  --range-thumb:18px;gap:4px;padding:7px 8px;min-width:0}\n .wlf-mobile .wlf-page--fixed .wlf-budgetcard__head{min-height:24px;gap:6px}\n .wlf-mobile .wlf-page--fixed .wlf-budgetcard__title{font-size:11px}\n .wlf-mobile .wlf-page--fixed .wlf-budgetcard__grid{gap:5px}\n .wlf-mobile .wlf-page--fixed .wlf-budgetcard__tile{padding:4px 6px;min-width:0}\n .wlf-mobile .wlf-page--fixed .wlf-budgetcard__tile small{font-size:10.5px}\n .wlf-mobile .wlf-page--fixed .wlf-budgetcard__tile b{font-size:12.5px}\n .wlf-mobile .wlf-page--fixed .wlf-budgetcard__sub{font-size:11px}\n .wlf-mobile .wlf-page--fixed .wlf-budgetcard__room{padding:2px;gap:6px}\n .wlf-mobile .wlf-page--fixed .wlf-budgetcard__room small{font-size:10.5px}\n .wlf-mobile .wlf-page--fixed .wlf-budgetcard__dirs{font-size:10.5px;gap:6px}\n .wlf-mobile .wlf-page--fixed .wlf-budgetcard__ctrl{gap:5px}\n .wlf-mobile .wlf-page--fixed .wlf-budgetcard__acts{gap:5px;padding-top:4px}\n\n /* ------------------------------------------------------------------ *\n  * 4. Painel \"Todos os filtros\" + atributos (portal, fora da pagina)   *\n  * ------------------------------------------------------------------ */\n .wlf-filterpanel{width:min(760px,calc(100vw - 16px))!important;\n  max-width:calc(100vw - 16px);max-height:calc(100dvh - 12px)!important}\n .wlf-filterpanel__body{\n  max-height:calc(100dvh - 64px)!important;overflow-y:auto!important;\n  overflow-x:hidden;gap:6px;padding:0 8px 8px 6px;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-filterpanel__grid{\n  grid-template-columns:repeat(3,minmax(0,1fr));gap:6px 8px}\n .wlf-filterpanel__field{gap:2px;min-width:0}\n .wlf-filterpanel__field>span:first-child{font-size:11px}\n .wlf-filterpanel .wlf-dropdown{\n  height:30px;min-height:30px!important;width:100%;min-width:0;\n  gap:5px;padding:0 7px 0 9px;font-size:12px}\n .wlf-filterpanel .wlf-check{min-width:0!important;min-height:30px!important;\n  gap:5px;font-size:12px}\n .wlf-filterpanel .wlf-check__box{width:18px;height:18px}\n .wlf-filterpanel .wlf-btn{height:30px;min-height:30px!important;\n  padding-inline:9px;font-size:11.5px!important}\n .wlf-filterpanel .wlf-b{--b-h:30px;min-height:30px;padding-inline:9px;\n  font-size:11.5px}\n .wlf-filterpanel__head{font-size:12px;gap:5px}\n .wlf-filterpanel__body>.wlf-subhead{margin:4px 0 0}\n .wlf-filterpanel__foot{gap:8px;padding-top:6px;margin-top:2px}\n .wlf-attrpanel__grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:4px 8px}\n .wlf-attrpanel__top{gap:6px;padding-bottom:5px}\n .wlf-attrpanel__hint{padding-bottom:5px;font-size:11px}\n .wlf-attrpanel__tabs{gap:4px;padding-bottom:5px}\n .wlf-attrpanel .wlf-seg__item{height:28px;min-height:28px!important;\n  padding-inline:8px;font-size:11.5px!important}\n .wlf-attrpanel__scale{padding:3px 7px;font-size:11px}\n .wlf-attrrow{gap:6px;padding:3px 6px}\n .wlf-attrrow__name{font-size:11.5px}\n .wlf-attrnum{width:52px;height:28px;font-size:12px}\n .wlf-attrrow__clear{width:28px;height:28px}\n .wlf-attrquick{gap:6px}\n .wlf-attrquick__fields{gap:6px}\n .wlf-attrquick__pick{flex:1 1 180px;min-width:140px}\n .wlf-attrquick__bound .wlf-attrnum{height:30px;width:56px}\n .wlf-attrquick__dash{height:30px}\n .wlf-attrquick__act{height:30px}\n .wlf-attrquick__chips{gap:5px}\n .wlf-filterpanel .wlf-attrchip{min-height:24px;padding-inline:7px;font-size:11px}\n\n /* ------------------------------------------------------------------ *\n  * 5. LISTPEEK: Propostas, Observados, Minha lista, Negociacoes,       *\n  *    Sugestoes, Olheiro, Lista, Mundo (+ detalhe a direita)           *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-page--fixed>.wlf-listpeek{\n  grid-template-columns:minmax(0,1fr) 264px!important;\n  grid-template-rows:minmax(0,1fr)!important;gap:6px;\n  height:var(--wlf-mkt-h);min-height:220px;align-items:stretch;\n  overflow:hidden}\n .wlf-mobile .wlf-page--fixed>.wlf-listpeek.is-alone{\n  grid-template-columns:minmax(0,1fr)!important}\n .wlf-mobile .wlf-page--fixed>.wlf-listpeek>.wlf-panel{\n  min-height:0!important;max-height:100%!important;overflow:hidden!important;\n  display:flex;flex-direction:column;min-width:0}\n .wlf-mobile .wlf-page--fixed>.wlf-listpeek>.wlf-panel.wlf-listpeek__peek{\n  padding:0!important;overflow-y:auto!important;overflow-x:hidden;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-mobile .wlf-page--fixed>.wlf-listpeek>.wlf-panel>*{min-width:0}\n .wlf-mobile .wlf-page--fixed .wlf-listpeek__list{\n  flex:1 1 0;min-height:0;max-height:none!important;\n  overflow-y:auto!important;overflow-x:hidden;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-mobile .wlf-page--fixed .wlf-listpitch{\n  flex:1 1 0;min-height:0;overflow:hidden}\n .wlf-mobile .wlf-page--fixed .wlf-empty{padding:14px 0}\n\n /* intro de cada sub-aba: uma linha (icone+titulo/subtitulo+figuras),\n    rolando na horizontal se as figuras nao couberem — era um bloco\n    de 64-90px comendo a lista */\n .wlf-mobile .wlf-page--fixed .wlf-intro{\n  flex:none;flex-wrap:nowrap;gap:6px;padding-bottom:4px;\n  overflow-x:auto;overflow-y:hidden;scrollbar-width:none;\n  touch-action:pan-x pan-y}\n .wlf-mobile .wlf-page--fixed .wlf-intro::-webkit-scrollbar{display:none}\n .wlf-mobile .wlf-page--fixed .wlf-intro__icon{width:24px;height:24px}\n .wlf-mobile .wlf-page--fixed .wlf-intro__words{\n  flex:1 1 120px;min-width:104px;gap:0}\n .wlf-mobile .wlf-page--fixed .wlf-intro__words h2{\n  font-size:13px;line-height:1.15;white-space:nowrap;overflow:hidden;\n  text-overflow:ellipsis}\n .wlf-mobile .wlf-page--fixed .wlf-intro__words p{\n  font-size:10.5px;line-height:1.25;white-space:nowrap;overflow:hidden;\n  text-overflow:ellipsis}\n .wlf-mobile .wlf-page--fixed .wlf-intro__fig{gap:5px;padding:3px 7px}\n .wlf-mobile .wlf-page--fixed .wlf-intro__fig b{font-size:12px;line-height:1.1}\n .wlf-mobile .wlf-page--fixed .wlf-intro__fig small{font-size:10px;line-height:1.1}\n .wlf-mobile .wlf-page--fixed .wlf-scout__toolsend{gap:5px;flex:none}\n\n /* ferramentas/filtros de cada sub-aba: uma linha rolando */\n .wlf-mobile .wlf-page--fixed :is(.wlf-listtools,.wlf-scouted__filters,\n  .wlf-trw__filters,.wlf-scout__filters){\n  flex:none;flex-wrap:nowrap;gap:6px;padding:5px 0;margin:0;\n  overflow-x:auto;overflow-y:hidden;scrollbar-width:none;\n  touch-action:pan-x pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-mobile .wlf-page--fixed :is(.wlf-listtools,.wlf-scouted__filters,\n  .wlf-trw__filters,.wlf-scout__filters)::-webkit-scrollbar{display:none}\n .wlf-mobile .wlf-page--fixed :is(.wlf-listtools,.wlf-scouted__filters,\n  .wlf-trw__filters,.wlf-scout__filters)>*{flex:none}\n .wlf-mobile .wlf-page--fixed :is(.wlf-listtools__start,.wlf-listtools__end){\n  flex-wrap:nowrap;gap:5px}\n .wlf-mobile .wlf-page--fixed .wlf-listtools__end{margin-left:0}\n .wlf-mobile .wlf-page--fixed :is(.wlf-scouted__search,.wlf-trw__search){\n  flex:0 0 148px;min-width:0;max-width:148px;margin-bottom:0}\n .wlf-mobile .wlf-page--fixed :is(.wlf-scouted__filters,.wlf-trw__filters,\n  .wlf-listtools) .wlf-dropdown{width:auto;max-width:150px}\n .wlf-mobile .wlf-page--fixed .wlf-scout__fgroup{flex-wrap:nowrap;gap:5px}\n .wlf-mobile .wlf-page--fixed .wlf-scout__flabel{font-size:11px;white-space:nowrap}\n .wlf-mobile .wlf-page--fixed .wlf-scout__hint{\n  flex:none;margin:0;padding:2px 0;font-size:11px;line-height:1.3}\n .wlf-mobile .wlf-page--fixed .wlf-scout__cap{\n  flex:none;flex-wrap:nowrap;gap:6px 10px;padding:5px 7px;margin-bottom:5px;\n  overflow-x:auto;overflow-y:hidden;scrollbar-width:none}\n .wlf-mobile .wlf-page--fixed .wlf-scout__cap::-webkit-scrollbar{display:none}\n .wlf-mobile .wlf-page--fixed .wlf-scout__cap>*{flex:none}\n .wlf-mobile .wlf-page--fixed .wlf-scout__capmeter{gap:5px;min-width:0}\n .wlf-mobile .wlf-page--fixed .wlf-scout__capmeter b{font-size:13px}\n\n /* Olheiro: missoes, criterios, pacotes, detalhe da missao */\n .wlf-mobile .wlf-page--fixed .wlf-scout__missions{gap:6px}\n .wlf-mobile .wlf-page--fixed .wlf-scout__mcard{gap:6px;padding:7px 8px}\n .wlf-mobile .wlf-page--fixed .wlf-scout__mhead{gap:5px}\n .wlf-mobile .wlf-page--fixed .wlf-scout__mhead-end{gap:5px}\n .wlf-mobile .wlf-page--fixed .wlf-scout__criteria{\n  grid-template-columns:repeat(3,minmax(0,1fr));gap:5px 7px;padding:6px 0}\n .wlf-mobile .wlf-page--fixed .wlf-scout__cfield{gap:2px;min-width:0}\n .wlf-mobile .wlf-page--fixed .wlf-scout__cfield>span:first-child{font-size:11px}\n .wlf-mobile .wlf-page--fixed .wlf-scout__cfield .wlf-dropdown{width:100%}\n .wlf-mobile .wlf-page--fixed .wlf-scout__agerow{gap:4px}\n .wlf-mobile .wlf-page--fixed .wlf-scout__pills{gap:4px}\n .wlf-mobile .wlf-page--fixed .wlf-scout__mfoot{gap:6px}\n .wlf-mobile .wlf-page--fixed .wlf-scout__mquote{gap:4px 10px}\n .wlf-mobile .wlf-page--fixed .wlf-scout__packnote{margin:0 0 5px;font-size:11px}\n .wlf-mobile .wlf-page--fixed .wlf-packgrid{\n  grid-template-columns:repeat(auto-fit,minmax(148px,1fr));gap:6px;\n  padding-bottom:4px}\n .wlf-mobile .wlf-page--fixed .wlf-packcard{gap:6px;padding:8px}\n .wlf-mobile .wlf-page--fixed .wlf-packcard__facts{gap:4px}\n .wlf-mobile .wlf-page--fixed .wlf-packcard__foot{padding-top:5px;gap:4px}\n .wlf-mobile .wlf-page--fixed .wlf-scout__mdetail{gap:6px;padding:8px}\n .wlf-mobile .wlf-page--fixed .wlf-scout__mlist{\n  max-height:38dvh;gap:5px;overflow-y:auto!important;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-mobile .wlf-page--fixed .wlf-scout__mhit{padding:5px 6px;gap:6px}\n .wlf-mobile .wlf-page--fixed .wlf-scout__mhit-acts{gap:4px}\n\n /* ------------------------------------------------------------------ *\n  * 6. Deadline day (.wlf-dd), Historico (.wlf-stack), Diretor           *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-page--fixed>.wlf-dd{\n  gap:6px;height:var(--wlf-mkt-h);min-height:220px;overflow:hidden}\n .wlf-mobile .wlf-page--fixed .wlf-dd-hero{gap:4px;padding:8px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-hero__top{gap:6px;flex-wrap:nowrap;\n  overflow-x:auto;overflow-y:hidden;scrollbar-width:none}\n .wlf-mobile .wlf-page--fixed .wlf-dd-hero__top::-webkit-scrollbar{display:none}\n .wlf-mobile .wlf-page--fixed .wlf-dd-hero__top>*{flex:none}\n .wlf-mobile .wlf-page--fixed .wlf-dd-clock{font-size:18px;padding:4px 7px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-titlewrap h2{font-size:14px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-sub{font-size:11px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-controls{gap:5px;flex-wrap:nowrap}\n .wlf-mobile .wlf-page--fixed .wlf-dd-strip{\n  grid-template-columns:repeat(auto-fit,minmax(102px,1fr));gap:5px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-kpi{padding:4px 7px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-kpi__label{font-size:10px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-kpi__val{font-size:14px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-summary{padding:6px 8px;gap:2px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-summary__title{font-size:13px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-summary__body{font-size:11.5px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-matchbanner{padding:6px 8px;font-size:12px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-grid{\n  grid-template-columns:minmax(0,1.3fr) minmax(258px,1fr);gap:6px;\n  overflow:hidden}\n .wlf-mobile .wlf-page--fixed .wlf-dd-col{gap:6px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-panel__head{\n  gap:5px;padding-bottom:4px;margin-bottom:4px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-panel__title{font-size:12px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-scroll{gap:5px;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-mobile .wlf-page--fixed .wlf-dd-card{gap:4px;padding:6px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-card__sub{font-size:11px;gap:5px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-card__actions{gap:5px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-wireitem{\n  grid-template-columns:44px minmax(0,1fr) auto;gap:6px;padding:6px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-wireitem__text{font-size:12px;line-height:1.3}\n .wlf-mobile .wlf-page--fixed .wlf-dd-wireitem__fee{font-size:12px;padding:3px 6px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-toprow{gap:5px;padding:5px 7px;font-size:12px}\n .wlf-mobile .wlf-page--fixed .wlf-dd-intro{gap:6px;padding:16px 12px}\n\n .wlf-mobile .wlf-page--fixed>.wlf-stack{gap:6px}\n .wlf-mobile .wlf-page--fixed .wlf-trh__head{\n  flex-wrap:nowrap;gap:5px 8px;overflow-x:auto;overflow-y:hidden;\n  scrollbar-width:none}\n .wlf-mobile .wlf-page--fixed .wlf-trh__head::-webkit-scrollbar{display:none}\n .wlf-mobile .wlf-page--fixed .wlf-trh__head>*{flex:none}\n .wlf-mobile .wlf-page--fixed .wlf-trh__grades{margin-left:0;gap:4px}\n\n .wlf-mobile .wlf-page--fixed>.wlf-dirgrid{\n  grid-template-columns:minmax(0,1.05fr) minmax(252px,1fr);gap:6px;\n  height:var(--wlf-mkt-h);min-height:220px;align-items:stretch;\n  overflow:hidden}\n .wlf-mobile .wlf-page--fixed .wlf-dirgrid__pane{gap:6px;min-height:0}\n .wlf-mobile .wlf-page--fixed .wlf-dirgrid__scroll{\n  flex:1 1 0;min-height:0;gap:6px;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n}\n\n/* ===== WLF v8: Tatica/campinho FM Touch ===== */\n/* ============================================================================\n   WLF v8 — FRENTE TÁTICA/CAMPINHO (estilo FM Touch)\n   ----------------------------------------------------------------------------\n   Bloco ADITIVO: colar NO FIM do mobile.css, depois do bloco v7\n   (mobile-v7.css). Não substitui nada da v7: rolagem, cadeia de altura\n   flex e scrollers internos continuam valendo; aqui só muda a geometria\n   da tela de tática e o desenho da ficha do jogador.\n\n   Diagnóstico (contas em pesquisa-e-design.md):\n   - v7: coluna do campinho 232px; placa com cabeçalho (formação) em cima\n     e rodapé (com/sem bola) embaixo comem ~62px da altura útil (~294px);\n     sobra pitch de ~220px de altura e, no aspecto 460/560, board de\n     ~181px de largura. A ficha (.wlf-token.is-card.is-gauge) tem largura\n     min(--slot-card-w, 21.5cqw) ≈ 39px e nome clamp(9.5px, 2.55cqw,\n     11.5px) com ellipsis: é o \"10 D...\" do print.\n   - A altura é o recurso escasso (390 - 56 tabbar - 26 secrow - paddings\n     ≈ 294px); a largura sobra. Então: (1) cabeçalho e rodapé da placa\n     viram um RAIL lateral de 128px ao lado do campo (mesmos nós do DOM,\n     só grade CSS — nenhuma função sai da tela); (2) o board usa a altura\n     inteira da placa (~282px) e alarga o aspecto para ~1,0–1,15\n     (as linhas do campo são SVG preserveAspectRatio=\"none\", já esticam\n     hoje; o mapeamento de arrasto é por fração do retângulo, não muda);\n     (3) ficha redesenhada estilo FM: disco com número, pílula de nome\n     com fundo sólido e sobrenome legível (JS encurta), pílula de função\n     embaixo, selo de posição (JS lê do elenco). Fonte mínima 10.5–11px.\n   - Botão \"Ampliar\" (entrada-tatica.js) alterna .wlf-v8-big na grade:\n     campinho quase em tela cheia, barra/elenco escondidos até \"Voltar\".\n     É a vista [Campinho] das abas do FM sem tirar instruções da vista\n     padrão — na vista padrão campinho e instruções/elenco coexistem,\n     como o Patrick pediu (campo visível mexendo nas instruções).\n\n   Escopo: só landscape baixo, só .wlf-mobile, só página de tática\n   (.wlf-tacpage). Board de partida ao vivo, elenco, bolas paradas e\n   desenhos não são tocados. Vista dupla (com/sem bola lado a lado,\n   duas placas) mantém a grade da v7 e só recebe ficha um pouco maior.\n   Painel de sub-aba (.has-panel: instruções/visual/capitães/rival)\n   não tem campinho no DOM — nada a fazer aqui sem rebuild.\n   ============================================================================ */\n@media (orientation:landscape) and (max-height:560px){\n\n /* ------------------------------------------------------------------ *\n  * 1. Grade da tática: placa larga à esquerda, resto à direita        *\n  *    (só placa única; dupla e has-panel ficam como na v7)           *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-tacpage .wlf-tac:not(.has-panel):not(:has(>.wlf-tac__plate~.wlf-tac__plate)){\n  grid-template-columns:minmax(430px,57%) minmax(0,1fr)!important}\n\n /* placa vira grade: campo | rail (formação em cima, fase embaixo) */\n .wlf-mobile .wlf-tacpage .wlf-tac:not(.has-panel):not(:has(>.wlf-tac__plate~.wlf-tac__plate))>.wlf-tac__plate{\n  display:grid!important;position:relative;\n  grid-template-columns:minmax(0,1fr) 128px;\n  grid-template-rows:auto minmax(0,1fr) auto;\n  column-gap:6px;padding:6px!important;overflow:hidden!important}\n .wlf-mobile .wlf-tacpage .wlf-tac__plate>.wlf-sechead{\n  grid-column:2;grid-row:1;flex:none!important;\n  min-height:0;padding:0 0 4px;margin:0;flex-wrap:wrap}\n .wlf-mobile .wlf-tacpage .wlf-tac__plate .wlf-tac__pitch{\n  grid-column:1;grid-row:1/-1;min-height:0;min-width:0}\n .wlf-mobile .wlf-tacpage .wlf-tac__plate>.wlf-panel__foot{\n  grid-column:2;grid-row:3;flex:none!important;\n  max-height:118px;overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain;\n  padding-top:4px}\n /* formação no rail: dropdown ocupa a largura do rail */\n .wlf-mobile .wlf-tacpage .wlf-tac__plate>.wlf-sechead .wlf-dropdown{\n  min-width:0;width:100%;max-width:100%}\n .wlf-mobile .wlf-tacpage .wlf-tac__plate>.wlf-panel__foot .wlf-seg{\n  flex-wrap:wrap}\n .wlf-mobile .wlf-tacpage .wlf-tac__plate>.wlf-panel__foot .wlf-seg__item{\n  flex:1 1 100%;justify-content:center;min-height:30px}\n\n /* board: altura inteira da placa, largura do espaço que sobra.\n    Sem aspect-ratio fixo: preenche a área (aspecto resultante\n    ~1,0 com safe-area lateral, ~1,15 sem). Tokens são % do pitch,\n    linhas SVG esticam (preserveAspectRatio=\"none\" no original). */\n .wlf-mobile .wlf-tacpage .wlf-tac:not(.has-panel):not(:has(>.wlf-tac__plate~.wlf-tac__plate)) .wlf-tac__board{\n  width:100%!important;height:100%!important;max-width:100%;max-height:100%;\n  aspect-ratio:auto;margin:0 auto}\n .wlf-mobile .wlf-tacpage .wlf-tac__board>.wlf-board{\n  width:100%!important;height:100%!important}\n\n /* ------------------------------------------------------------------ *\n  * 2. Ficha do jogador estilo FM (disco + nome + função)              *\n  *    Classes reais: .wlf-token.is-card.is-gauge > .wlf-gauge (disco *\n  *    com anel de condição/força), b.wlf-token__nm (número + nome),   *\n  *    .wlf-token__role > .wlf-dropdown (função/tarefa, clicável).     *\n  *    Toque/arrasto continuam nos handlers originais do token.        *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-tacpage .wlf-tac__board .wlf-token.is-card.is-gauge{\n  --g:21px;\n  width:clamp(58px,21cqw,68px)!important;\n  transform:translate(-50%,calc(var(--g) * -.86))}\n /* jogador colado na lateral (ala em left:10%/90%): ficha desloca\n    para dentro em vez de clipar na borda do board (overflow:hidden) */\n .wlf-mobile .wlf-tacpage .wlf-tac__board .wlf-token.is-card.is-gauge.wlf-v8-edge-l{\n  transform:translate(-36%,calc(var(--g) * -.86))}\n .wlf-mobile .wlf-tacpage .wlf-tac__board .wlf-token.is-card.is-gauge.wlf-v8-edge-r{\n  transform:translate(-64%,calc(var(--g) * -.86))}\n .wlf-mobile .wlf-tacpage .wlf-tac__board .wlf-token.is-card.is-gauge:is(.is-selected,.is-over){\n  z-index:220}\n\n /* nome: pílula sólida contrastante sobre o gramado, 11px, sem corte\n    no sobrenome (JS encurta nome composto; ellipsis só de emergência) */\n .wlf-mobile .wlf-tacpage .wlf-tac__board .wlf-token__nm{\n  width:100%;max-width:100%;margin-top:-5px;padding:2px 3px;\n  background:var(--board-label);color:var(--board-ink);\n  box-shadow:0 1px 3px var(--board-drop);\n  font:700 11px/1.15 var(--font-display)!important;\n  white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n .wlf-mobile .wlf-tacpage .wlf-tac__board .wlf-token__nm.wlf-v8-long{\n  font-size:10px!important}\n .wlf-mobile .wlf-tacpage .wlf-tac__board .wlf-token__no{\n  font-weight:800;opacity:1}\n /* condição/fit continuam tingindo a pílula (regras originais usam\n    .is-gauge.is-fit-* .wlf-token__nm; reforço de especificidade) */\n .wlf-mobile .wlf-tacpage .wlf-tac__board .wlf-token.is-gauge.is-fit-good .wlf-token__nm{\n  background:color-mix(in srgb,var(--plus) 34%,var(--board-label))}\n .wlf-mobile .wlf-tacpage .wlf-tac__board .wlf-token.is-gauge.is-fit-ok .wlf-token__nm{\n  background:color-mix(in srgb,var(--warning) 30%,var(--board-label))}\n\n /* função: pílula própria, alvo de toque maior que os ~14px de hoje */\n .wlf-mobile .wlf-tacpage .wlf-tac__board .wlf-token.is-gauge .wlf-token__role{\n  width:100%;max-width:100%;margin-top:2px}\n .wlf-mobile .wlf-tacpage .wlf-tac__board .wlf-token.is-gauge .wlf-token__role>.wlf-dropdown{\n  height:19px!important;min-height:19px;padding:0 3px;\n  font:600 10.5px/1 var(--font-display)!important}\n .wlf-mobile .wlf-tacpage .wlf-tac__board .wlf-token.is-gauge .wlf-token__role-name{\n  overflow:hidden;text-overflow:ellipsis;white-space:nowrap}\n\n /* selo de posição injetado pelo JS (lido do .wlf-posbadge do elenco;\n    na ficha gauge o jogo não renderiza a posição) */\n .wlf-mobile .wlf-tacpage .wlf-tac__board .wlf-v8-pos{\n  position:absolute;top:-4px;left:calc(50% - 30px);z-index:3;\n  padding:1px 4px;background:var(--board-label);color:var(--board-ink);\n  box-shadow:0 1px 3px var(--board-drop);\n  font:800 9.5px/1.25 var(--font-display);letter-spacing:.03em;\n  pointer-events:none;white-space:nowrap}\n\n /* vaga vazia acompanha a ficha nova */\n .wlf-mobile .wlf-tacpage .wlf-tac__board .wlf-token--hole{\n  width:clamp(58px,21cqw,68px)}\n\n /* ------------------------------------------------------------------ *\n  * 3. Vista dupla com/sem bola: grade da v7, ficha só um pouco maior  *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-tacpage .wlf-tac:has(>.wlf-tac__plate~.wlf-tac__plate) .wlf-token.is-card.is-gauge{\n  --g:18px;width:54px!important}\n .wlf-mobile .wlf-tacpage .wlf-tac:has(>.wlf-tac__plate~.wlf-tac__plate) .wlf-token__nm{\n  font-size:10px!important}\n\n /* ------------------------------------------------------------------ *\n  * 4. Vista ampliada [Campinho] (botão do entrada-tatica.js)          *\n  * ------------------------------------------------------------------ */\n .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big:not(.has-panel){\n  grid-template-columns:minmax(0,1fr)!important}\n .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big>.wlf-tac__bar,\n .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big>.wlf-tac__squadplate{\n  display:none!important}\n .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big>.wlf-tac__plate{\n  grid-template-columns:minmax(0,1fr) 168px}\n .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big .wlf-tac__board{\n  max-width:calc((100dvh - 110px) * 1.35)}\n .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big .wlf-token.is-card.is-gauge{\n  --g:24px;width:72px!important}\n .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big .wlf-token__nm{\n  font-size:12px!important;padding:2px 4px}\n .wlf-mobile .wlf-tacpage .wlf-tac.wlf-v8-big .wlf-token.is-gauge .wlf-token__role>.wlf-dropdown{\n  height:21px!important;font-size:11px!important}\n\n /* botão Ampliar/Voltar injetado no rail da placa */\n .wlf-mobile .wlf-tacpage .wlf-v8-expand{\n  grid-column:2;grid-row:2;align-self:start;justify-self:stretch;\n  min-height:36px;padding:4px 6px;border:0;cursor:pointer;\n  background:var(--well,var(--board-label));color:inherit;\n  font:700 11.5px/1.15 var(--font-display);touch-action:manipulation}\n}\n\n/* WLF v9 Frente C: animações decorativas desligadas no mobile */\n/* WLF v9 Frente C — anexar ao fim do mobile.css v8.\n   Já desligados na v7/v8 (não duplicar): backdrop-filter global e\n   .wlf-ticker__lane{animation:none}. Restam 55 animações infinitas\n   no CSS principal; abaixo só as decorativas. Mantidas de propósito:\n   spinners/busy/saving/loading (feedback de progresso) e dots de\n   partida ao vivo. */\n@media (pointer:coarse) and (max-height:560px){\n  .wlf-art__move.is-slide,.wlf-art__move.is-spin,.wlf-art__move.is-sway,\n  .wlf-art__move.is-breathe,\n  .is-drift>.wlf-cupart__drift,.is-swing>.wlf-cupart__drift,\n  .wlf-cupart__flow,.wlf-entry:has(>.wlf-cupart) .wlf-entry__rim>i,\n  .wlf-entry__bigpuck-turn,\n  .wlf-phone__callstate.is-live .wlf-phone__pulse,\n  .wlf-phone__dots>i,.wlf-phone-notif__ringdot,\n  .wlf-injury__icon,.wlf-token.is-injured .wlf-puck__face,\n  .wlf-composer__caret{\n    animation:none!important;\n  }\n  /* hover card: sem classe própria no CSS principal (.wlf-pcard é\n     o card de jogador por toque, não desligar). O gate é no JS\n     (onMouseEnter não dispara no toque) — nada a fazer aqui. */\n}\n\n/* ============================================================================\n   WLF v10 — FRENTE A: MENU cortado + sheets/modais (fragmento ADITIVO)\n   Colar no FIM do mobile-v9.css (depois de v3-v9), sem JS.\n   Diagnóstico completo em auditoria.md. Resumo:\n\n   CAUSA-RAIZ (regressão da v7, seção 10): `.wlf-modal__body,.wlf-sheet__body\n   {flex:1 1 0!important}`. Sheet/modal são portais no <body>, com altura\n   automática (só max-height) dentro de camada flex com align-items:center.\n   O corpo original era `flex:1` (= 1 1 0%): base percentual contra altura\n   indefinida se comporta como conteúdo, então a folha nascia do tamanho do\n   conteúdo. Com base 0px o corpo contribui ~0 para a altura da folha: sobra\n   grab + cabeçalho + paddings (~95-125px, a \"faixa no meio da tela\" do\n   print) e a grade do Menu fica clipada num corpo de ~18px, sem faixa de\n   rolagem útil. Vale para TODO sheet/modal, não só o Menu.\n\n   AGRAVANTE: sheet/modal/diálogo/menu/telefone são portais fora de\n   .wlf-mobile, então as regras v5/v6 com esse prefixo para\n   sheetlayer/phonemenu nunca casaram (grade 5 colunas e item 44px da\n   v5/v6 são letra morta; valiam a grade de 4 colunas da v3 e a altura\n   original de 84px do item). NENHUMA regra de portal aqui usa .wlf-mobile.\n\n   CONTAS 844x390 (tabbar fina v6: strip 14 + items 38 + safe-area <=4\n   = 56px embaixo):\n     Menu: camada com padding 6 topo / 58 embaixo (56 da tabbar + 2) ->\n       sheet height:100% = 390-6-58 = 326px, colado acima da tabbar.\n       grab 14 + head 46 (2+40+4) -> corpo 266px; padding 6+12 ->\n       grade visível 248px. Item 60px, gap 8: 3 linhas = 196px (cabe\n       inteiro), 4 linhas = 272px (rola 24px até o último item).\n       Largura: sheet min(820px,100%); com safe-area lateral ~47+47 a\n       camada entrega ~750px, corpo ~726px, 5 colunas -> item ~139px.\n     Sheet/modal genérico: altura pelo conteúdo (flex-basis:auto) com\n       teto calc(100dvh - 12px) = 378px; passou do teto, o corpo rola\n       (cabeçalho/rodapé fixos). Sheet pequeno continua pequeno.\n   ============================================================================ */\n@media (orientation:landscape) and (max-height:560px){\n\n /* ------------------------------------------------------------------ *\n  * 1. A correção do colapso: corpo volta a contribuir com o conteúdo  *\n  *    para a altura da folha/caixa (basis auto, como o flex:1         *\n  *    original), encolhendo e rolando só quando bate no teto.         *\n  * ------------------------------------------------------------------ */\n .wlf-modal__box,.wlf-sheet{\n  display:flex!important;flex-direction:column;\n  max-height:calc(100dvh - 12px)!important;min-height:0}\n .wlf-modal__head,.wlf-modal__foot,.wlf-sheet__head,\n .wlf-sheet__grab{flex:none!important}\n .wlf-modal__body,.wlf-sheet__body{\n  flex:1 1 auto!important;min-height:0!important;\n  overflow-y:auto!important;overflow-x:hidden;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n /* painel de filtros: quem rola é o miolo interno (seção 5) */\n .wlf-sheet.wlf-filterpanel>.wlf-sheet__body{overflow:hidden!important}\n\n /* camadas: respiro curto e centragem segura (conteúdo maior que a\n    camada não perde o topo) */\n .wlf-modal,.wlf-sheetlayer,.wlf-dialoglayer,.wlf-twin-layer,\n .wlf-paperzoom,.wlf-myseason-modal{\n  padding:6px max(8px,env(safe-area-inset-right))\n    max(6px,env(safe-area-inset-bottom))\n    max(8px,env(safe-area-inset-left))!important;\n  align-items:center;align-items:safe center}\n .wlf-myseason-modal{overflow-y:auto;-webkit-overflow-scrolling:touch}\n .wlf-myseason-modal__inner{margin:auto}\n\n /* largura da folha de telefone: cheia até 820px (o filtro mantém os\n    760px da v8; bug/atalhos mantêm o max-width próprio) */\n .wlf-sheetlayer.is-phone>.wlf-sheet:not(.wlf-filterpanel){\n  width:min(820px,100%)!important}\n .wlf-sheet{padding-bottom:min(env(safe-area-inset-bottom,0px),10px)!important}\n\n /* cabeçalho/rodapé compactos, fechar tocável (40px) */\n .wlf-sheet__grab{height:14px}\n .wlf-sheet__head{padding:2px 6px 4px 14px!important}\n .wlf-modal__head{padding:8px 10px 4px 14px!important}\n .wlf-sheet__head .wlf-iconbtn,.wlf-modal__head .wlf-iconbtn,\n .wlf-twin__head .wlf-iconbtn{width:40px;height:40px;flex:none}\n .wlf-sheet__body{padding:6px 12px 12px!important}\n .wlf-modal__body{padding:2px 12px 12px!important}\n .wlf-modal__foot{\n  padding:6px 12px max(8px,env(safe-area-inset-bottom))!important;gap:8px!important}\n .wlf-modal__foot>.wlf-btn{flex:1 1 140px;min-height:44px!important;font-size:14px!important}\n\n /* ------------------------------------------------------------------ *\n  * 2. MENU (sheet com .wlf-phonemenu): altura útil inteira acima da   *\n  *    tabbar, grade de 5 colunas visível e rolável até o último item. *\n  *    :has() já é usado nas camadas v5-v9 e no CSS do jogo.           *\n  * ------------------------------------------------------------------ */\n .wlf-sheetlayer.is-phone:has(>.wlf-sheet .wlf-phonemenu){\n  align-items:flex-end!important;\n  padding:6px max(8px,env(safe-area-inset-right)) 58px\n    max(8px,env(safe-area-inset-left))!important}\n .wlf-sheet:has(.wlf-phonemenu){\n  height:100%!important;max-height:100%!important;\n  padding-bottom:0!important}\n .wlf-sheet:has(.wlf-phonemenu)>.wlf-sheet__body{\n  padding:6px 12px 12px!important;scroll-padding-bottom:12px}\n .wlf-phonemenu{\n  grid-template-columns:repeat(5,minmax(0,1fr))!important;gap:8px!important;\n  padding-top:0}\n .wlf-phonemenu__item{\n  height:60px!important;min-height:60px!important;\n  padding:4px 6px;gap:2px;font-size:12.5px!important;line-height:1.15;\n  touch-action:pan-y}\n .wlf-phonemenu__item .wlf-ic{width:18px;height:18px}\n /* tile de autosave injetado pela entrada (ícone+nome+valor em 60px) */\n .wlf-autosave-tile .wlf-ic{width:18px;height:18px}\n\n /* ------------------------------------------------------------------ *\n  * 3. Diálogo de confirmação: já nascia pelo conteúdo (filhos sem     *\n  *    basis 0); só compactar e garantir rolagem com ações visíveis.   *\n  * ------------------------------------------------------------------ */\n .wlf-dialog{\n  width:min(560px,100%)!important;max-height:calc(100dvh - 12px)!important;\n  overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain;\n  padding:14px!important;gap:10px!important}\n .wlf-dialog__actions{flex:none!important}\n .wlf-dialog__actions>.wlf-btn{min-height:44px!important;font-size:14px!important}\n\n /* ------------------------------------------------------------------ *\n  * 4. Menus ancorados (dropdown/contexto/comparar) e pops.            *\n  *    O JS posiciona o menu e escreve maxHeight inline calculado      *\n  *    pelo espaço real; o teto com !important da v7 (100dvh-12)       *\n  *    atropelava esse cálculo e o menu podia passar do fundo da       *\n  *    tela com o fim inalcançável. Aqui o teto é só rede de           *\n  *    segurança SEM !important (inline vence) — exige trocar o        *\n  *    !important da regra .wlf-menu da v7 na montagem (integracao.md).*\n  * ------------------------------------------------------------------ */\n .wlf-menu{max-height:calc(100dvh - 12px)}\n .wlf-menu__in{min-height:0;max-height:inherit}\n .wlf-menu__list,.wlf-menu__aside{\n  min-height:0;overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-menu__row{min-height:44px!important}\n .wlf-menu__row.is-sub{min-height:40px!important}\n /* contexto do jogador: miolo fixo, lista é o único scroller\n    (desfaz o overflow:auto da v7, que criava rolagem dupla) */\n .wlf-pctx.wlf-menu>.wlf-menu__in{\n  display:flex;flex-direction:column;overflow:hidden!important;min-height:0}\n .wlf-pctx__head{flex:none}\n .wlf-pctx__list{\n  flex:1 1 auto;min-height:0;max-height:none!important;\n  overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-cmppick__menu>.wlf-menu__in{\n  min-height:0;overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-cmppick__scroll{\n  flex:1 1 auto!important;min-height:0!important;\n  overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n /* pops da topnav (shell desktop): teto pelo espaço abaixo da barra,\n    como no original, não pela tela inteira */\n .wlf-menu:is(.wlf-topnav__bellpop,.wlf-topnav__calpop,\n  .wlf-topnav__quickpop,.wlf-topnav__manpop){\n  max-height:calc(100dvh - 64px)!important}\n .wlf-bellpop__body{\n  max-height:min(64dvh,520px);overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n /* menu do secrow (dentro do shell): teto da v7 já cabe acima da tabbar */\n .wlf-mobile .wlf-secrow__menu{\n  max-height:calc(100dvh - 92px)!important;overflow-y:auto!important;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n\n /* ------------------------------------------------------------------ *\n  * 5. Painéis de filtros/atributos do Mercado (sheet em portal):      *\n  *    com o basis corrigido a folha nasce pelo conteúdo; o miolo      *\n  *    mantém o teto da v8 e rola, rodapé sempre visível.              *\n  * ------------------------------------------------------------------ */\n .wlf-filterpanel{max-height:calc(100dvh - 12px)!important}\n .wlf-sheet.wlf-filterpanel>.wlf-sheet__body{\n  display:flex;flex-direction:column;min-height:0}\n .wlf-filterpanel__body{\n  flex:1 1 auto;min-height:0;\n  max-height:calc(100dvh - 72px)!important;overflow-y:auto!important;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n .wlf-filterpanel__foot{flex:none}\n\n /* ------------------------------------------------------------------ *\n  * 6. Demais overlays auditados (detalhe na auditoria): os que já     *\n  *    tinham altura definida só ganham respiro/rolagem de segurança.  *\n  * ------------------------------------------------------------------ */\n /* telefone do jogo: altura definida, tela rola por dentro */\n .wlf-phone__backdrop{\n  padding:6px max(8px,env(safe-area-inset-right))\n    max(6px,env(safe-area-inset-bottom))\n    max(8px,env(safe-area-inset-left))!important;\n  align-items:center;align-items:safe center}\n .wlf-phone__device{height:min(100%,calc(100dvh - 12px))!important}\n .wlf-phone__scroll{\n  flex:1 1 0!important;min-height:0!important;overflow-y:auto!important;\n  touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n /* entrada/partida: grade com linha definida, corpo rola */\n .wlf-entry__sheet{max-height:100%!important;min-height:0}\n .wlf-entry__body{\n  min-height:0;overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-matchmgr__scroll{\n  overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n /* twin (duas abas): altura definida no original; corpo com rolagem\n    de segurança se o miolo passar da altura */\n .wlf-twin{height:min(calc(860px * var(--k,1)),100%)}\n .wlf-twin__body{\n  flex:1 1 auto;min-height:0;overflow-y:auto!important;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n .wlf-twin__head,.wlf-twin__foot{flex:none}\n /* calendário de progresso (modal): dias rolam dentro da caixa */\n .wlf-progresscal__box{max-height:calc(100dvh - 12px)!important}\n .wlf-progresscal__days{\n  min-height:0;overflow-y:auto;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain}\n /* guia/tutorial: cartão com teto e rolagem, respiro curto */\n .wlf-guide__card{\n  max-height:calc(100dvh - 16px);overflow-y:auto;touch-action:pan-y;\n  -webkit-overflow-scrolling:touch;overscroll-behavior:contain;\n  padding:14px!important}\n .wlf-guide__center{padding:8px}\n /* papel ampliado e drawer do campinho: altura definida, só dedo livre */\n .wlf-paperzoom__sheet{height:100%;max-height:100%}\n .wlf-drawer__scroll{\n  overflow-y:auto;touch-action:pan-y;-webkit-overflow-scrolling:touch;\n  overscroll-behavior:contain}\n /* toast acima da tabbar fina; dica sem passar da tela */\n .wlf-toasthost{bottom:calc(62px + min(env(safe-area-inset-bottom,0px),4px))!important}\n .wlf-tip__bubble{max-height:calc(100dvh - 16px);overflow:hidden}\n}\n\n/* WLF v10 Frente B — estádio: indicador de etapas + respiro do compositor.\n   Anexar ao fim do mobile.css v9. O indicador (.wlf-stadload) já nasce com\n   estilos inline críticos no helper __wlfProg (patches.py E1), então ele\n   funciona mesmo se este CSS atrasar; aqui ficam só o ajuste fino em\n   paisagem baixa e a pausa de animações decorativas enquanto o estádio\n   carrega (html.wlf-stadium-live, posta pelo __wlfProg durante as etapas).\n   Nada aqui muda qualidade do 3D: DPR/sombra/MSAA/anisotropia intactos. */\n@media (pointer:coarse) and (max-height:560px){\n  .wlf-stadload{\n    bottom:10px!important;\n    padding:8px 12px!important;\n    font-size:12.5px!important;\n  }\n  /* Enquanto o estádio carrega, o resto da UI não precisa animar:\n     pausa animações decorativas p/ não competir com parse/build/GPU.\n     Spinner do próprio loading e do indicador ficam de fora. */\n  html.wlf-stadium-live *:not(.wlf-stadload):not(.wlf-stadload *)\n    :not(.wlf-stadprev__spinner){\n    animation-play-state:paused!important;\n  }\n}\n"
NOTICIAS_CSS = '''/* WLF v18 — NOTÍCIAS: página de notícias/inbox/feed rola no celular.
   Mesma família do Elenco v14: .wlf-shell__content>* é o div
   display:contents (caixa 0x0), a .wlf-page encolhe p/ altura útil com
   overflow:visible e o excedente é cortado pelo overflow:hidden do
   content — sem scroller, o detalhe da notícia/feed abaixo da dobra é
   inalcançável. Correção escopada: página com filho direto
   .wlf-mailpage (inbox/notícias) ou .wlf-social (feed) vira o scroller
   vertical; filhos em altura natural; respiro sobre a tabbar.
   Reversível sozinha: remover este bloco volta à v17. */
@media (orientation:landscape) and (max-height:560px){
 .wlf-mobile .wlf-page:has(>.wlf-mailpage),
 .wlf-mobile .wlf-page:has(>.wlf-social){
  flex:none!important;
  height:100%!important;
  min-height:0!important;
  overflow-y:auto!important;
  overflow-x:clip!important;
  touch-action:pan-y;
  -webkit-overflow-scrolling:touch;
  overscroll-behavior:contain;
  padding-bottom:10px;
 }
 .wlf-mobile .wlf-page>:is(.wlf-mailpage,.wlf-social){
  flex:none!important;
  height:auto!important;
  min-height:0!important;
  max-height:none!important;
  overflow:visible!important;
 }
 .wlf-mobile :is(.wlf-mailpage,.wlf-social)>*{
  min-height:0!important;
  max-height:none!important;
  overflow:visible!important;
 }
 /* dedo sobre linhas/botões de notícia também rola a página */
 .wlf-mobile :is(.wlf-msgrow,.wlf-newsrow,.wlf-newslead,
  .wlf-walknews__post,.wlf-social__main,.wlf-social__side){
  touch-action:pan-y!important;
 }
}
'''
V23_CSS = '''/* WLF v23 — MENSAGEM ABERTA + CLASSIFICAÇÃO rolam no celular.
   Mesma família do Elenco v14/Notícias v18: o scroller previsto
   (.wlf-shell__content>*) é o div display:contents (caixa 0x0), a
   .wlf-page encolhe p/ altura útil com overflow:visible e o excedente
   é cortado pelo overflow:hidden do content.
   1) Mensagem aberta: detalhe é .wlf-readpane dentro da .wlf-mailpage;
      a v18 só casava .wlf-page:has(>.wlf-mailpage) (filho direto) e só
      liberava filhos diretos — mailpage aninhada num wrapper do chunk
      ou detalhe como primeiro painel (teto de 38dvh da lista) deixava
      o texto abaixo da dobra inalcançável. Agora a página rola com
      mailpage em qualquer profundidade e o readpane fica em altura
      natural. Notícias usam o mesmo readpane: ganham o mesmo conserto.
   2) Classificação: tabela renderiza (20 linhas ≈586px) mas nasce
      abaixo da dobra sem scroller; marcador .wlf-lgpick__find (busca
      país/liga, só nesta tela). Abas irmãs (artilheiros, estatísticas,
      cartões...) moram na mesma página e rolam junto.
   3) Irmãs do mesmo padrão: post social aberto (.wlf-postdetail),
      conversa (.wlf-talkpage), fixtures/liga mundial (.wlf-fx/.wlf-mx,
      tabelas de grupo .wlf-tournament-tables), coeficientes (.wlf-coef)
      e seleções (.wlf-nation__body) — mesma cadeia, sem scroller.
   Reversível sozinha: remover este bloco volta à v22. */
@media (orientation:landscape) and (max-height:560px){
 /* páginas que viram o scroller vertical */
 .wlf-mobile .wlf-page:has(.wlf-mailpage),
 .wlf-mobile .wlf-page:has(>.wlf-readpane),
 .wlf-mobile .wlf-page:has(.wlf-lgpick__find),
 .wlf-mobile .wlf-page:has(>.wlf-talkpage),
 .wlf-mobile .wlf-page:has(>.wlf-fx),
 .wlf-mobile .wlf-page:has(>.wlf-mx),
 .wlf-mobile .wlf-page:has(.wlf-tournament-tables),
 .wlf-mobile .wlf-page.wlf-coef,
 .wlf-mobile .wlf-page:has(>.wlf-split.wlf-nation__body){
  flex:none!important;
  height:100%!important;
  min-height:0!important;
  overflow-y:auto!important;
  overflow-x:clip!important;
  touch-action:pan-y;
  -webkit-overflow-scrolling:touch;
  overscroll-behavior:contain;
  padding-bottom:10px;
 }
 /* filhos diretos dessas páginas em altura natural */
 .wlf-mobile .wlf-page:has(.wlf-lgpick__find)>*,
 .wlf-mobile .wlf-page:has(>.wlf-fx)>*,
 .wlf-mobile .wlf-page:has(>.wlf-mx)>*,
 .wlf-mobile .wlf-page:has(.wlf-tournament-tables)>*,
 .wlf-mobile .wlf-page.wlf-coef>*,
 .wlf-mobile .wlf-page:has(>.wlf-split.wlf-nation__body)>*{
  flex:none!important;
  height:auto!important;
  min-height:0!important;
  max-height:none!important;
  overflow:visible!important;
 }
 /* mailpage aninhada e detalhe da mensagem/notícia em altura natural,
    inclusive readpane como primeiro painel (vence o teto de 38dvh
    pensado para a lista, que continua com scroller próprio) */
 .wlf-mobile .wlf-page .wlf-mailpage{
  flex:none!important;
  height:auto!important;
  min-height:0!important;
  max-height:none!important;
  overflow:visible!important;
  grid-template-rows:none!important;
 }
 .wlf-mobile .wlf-mailpage>.wlf-panel.wlf-readpane,
 .wlf-mobile .wlf-mailpage>.wlf-panel.wlf-readpane>.wlf-panel__body.wlf-readpane__body,
 .wlf-mobile .wlf-readpane :is(.wlf-letter,.wlf-maildoc,.wlf-maildoc__body,
   .wlf-decision,.wlf-lettertext){
  flex:none!important;
  height:auto!important;
  min-height:0!important;
  max-height:none!important;
  overflow:visible!important;
 }
 /* post social aberto e conversa: miolo em altura natural */
 .wlf-mobile .wlf-social__main>*,
 .wlf-mobile .wlf-page>.wlf-talkpage,
 .wlf-mobile .wlf-talkpage__body{
  flex:none!important;
  height:auto!important;
  min-height:0!important;
  max-height:none!important;
  overflow:visible!important;
 }
 /* dedo sobre o conteúdo também rola a página */
 .wlf-mobile :is(.wlf-readpane,.wlf-readpane__head,.wlf-readpane__body,
   .wlf-readpane__foot,.wlf-letter,.wlf-maildoc,.wlf-decision,
   .wlf-lettertext,.wlf-postdetail,.wlf-postdetail__text,
   .wlf-talkpage,.wlf-talkpage__body){
  touch-action:pan-y!important;
 }
 .wlf-mobile .wlf-page:has(.wlf-lgpick__find) .wlf-table :is(tr,td,th){
  touch-action:pan-y!important;
 }
}
'''
V24_CSS = '''/* WLF v24 — ESPAÇOS VAZIOS: breadcrumb não é metade da tela.
   Causa medida em réplica 844x390 (CSS real main+mobile v23): nas
   telas de detalhe (jogador, clube, técnico, seleção, competição,
   agente, diretor, sorteio, partida, contato...) o shell renderiza
   .wlf-trail (breadcrumb) e .wlf-page como IRMÃOS filhos diretos de
   .wlf-shell__content, e a regra do shell mobile
   (.wlf-shell__content>*{flex:1 1 0}) estica os DOIS: trail=167px
   de 338px úteis (49%, só o breadcrumb no topo, resto vazio) e a
   página espremida nos 155px restantes. No desktop o próprio jogo
   já tem .wlf-desktop .wlf-shell__content>.wlf-trail{flex:none};
   faltava o equivalente mobile. Não era hero/stage/foto ausente:
   profband do jogador já mede 48px; quem comia a tela era o trail.
   1) Trail enxuto em altura natural (breadcrumb+voltar, ~30px),
      fixo acima da página; a página fica com todo o resto e rola
      até o fim acima da tabbar (min-height:100% da página desligado
      quando ela é filha direta, senão trail+página passam da área).
   2) Clubband compacto: escudo 72->44px ao lado do nome (não some),
      rings em linha ao lado (dial menor, rótulo mantido) em vez de
      faixa própria embaixo — media 212px na réplica.
   3) Profband enxuto: foto 36px ao lado do nome, respiro menor;
      resumo/força/ações/stepper mantidos.
   Reversível sozinha: remover este bloco volta à v23. */
@media (orientation:landscape) and (max-height:560px){
 /* 1) breadcrumb em altura natural; página com o resto da área útil */
 .wlf-mobile .wlf-shell__content>.wlf-trail{
  flex:none!important;
  height:auto!important;
  min-height:0!important;
  overflow:visible!important;
  position:static!important;
  margin:0 0 6px!important;
  padding:2px 2px!important;
 }
 .wlf-mobile .wlf-shell__content>.wlf-page{
  min-height:0!important;
 }
 .wlf-mobile .wlf-shell__content>.wlf-trail+.wlf-page{
  flex:1 1 0!important;
  height:auto!important;
  min-height:0!important;
  overflow-y:auto!important;
  overflow-x:clip!important;
  touch-action:pan-y;
  -webkit-overflow-scrolling:touch;
  overscroll-behavior:contain;
  padding-bottom:10px;
 }
 /* 2) clube: abas+troca numa linha rolável; card do clube enxuto */
 .wlf-mobile .wlf-clubpage>.wlf-pagehead{
  flex-wrap:nowrap!important;
  gap:6px!important;
  overflow-x:auto;
  overflow-y:hidden;
  scrollbar-width:none;
 }
 .wlf-mobile .wlf-clubpage>.wlf-pagehead::-webkit-scrollbar{display:none}
 .wlf-mobile .wlf-clubpage>.wlf-pagehead>*{flex:none}
 .wlf-mobile .wlf-clubband{
  grid-template-columns:auto minmax(0,1fr) auto!important;
  gap:10px!important;
  padding:6px 10px!important;
  align-items:center!important;
 }
 .wlf-mobile .wlf-clubband>.wlf-crestbox{
  --crest:44px!important;
  width:44px!important;
  height:44px!important;
 }
 .wlf-mobile .wlf-clubband>.wlf-crestbox>img,
 .wlf-mobile .wlf-clubband>.wlf-crestbox>svg{
  width:44px!important;
  height:44px!important;
 }
 .wlf-mobile .wlf-clubband__name{font-size:17px;line-height:20px}
 .wlf-mobile .wlf-clubband__chips{margin-top:2px!important}
 .wlf-mobile .wlf-clubband__actions{margin-top:4px!important}
 .wlf-mobile .wlf-clubband__rings{
  grid-column:auto!important;
  flex-direction:row!important;
  justify-content:flex-end!important;
  gap:10px!important;
 }
 .wlf-mobile .wlf-clubband__rings .wlf-clubring__dial{
  width:38px!important;
  height:38px!important;
 }
 .wlf-mobile .wlf-clubband__rings .wlf-clubring__dial b{font-size:13px}
 .wlf-mobile .wlf-clubpage__switch>.wlf-iconbtn,
 .wlf-mobile .wlf-clubpage__switch>.wlf-dropdown{
  height:32px!important;
  min-height:32px!important;
 }
 .wlf-mobile .wlf-clubband__main{gap:2px!important;min-width:0}
 .wlf-mobile .wlf-clubband__main:has(>.wlf-clubband__actions){
  display:grid!important;
  grid-template-columns:minmax(0,1fr) auto;
  column-gap:10px;
  align-items:center;
 }
 .wlf-mobile .wlf-clubband__main:has(>.wlf-clubband__actions)>:not(.wlf-clubband__actions){
  grid-column:1;
  min-width:0;
 }
 .wlf-mobile .wlf-clubband__main>.wlf-clubband__actions{
  grid-column:2;
  grid-row:1 / -1;
  margin-top:0!important;
 }
 .wlf-mobile .wlf-clubband__chips{
  flex-wrap:nowrap!important;
  overflow-x:auto;
  overflow-y:hidden;
  scrollbar-width:none;
 }
 .wlf-mobile .wlf-clubband__chips::-webkit-scrollbar{display:none}
 .wlf-mobile .wlf-clubband__chips>*{flex:none}
 .wlf-mobile .wlf-clubband__chips .wlf-chip{min-height:22px;padding-block:2px}
 .wlf-mobile .wlf-clubband__actions .wlf-btn,
 .wlf-mobile .wlf-clubband__actions .wlf-b{
  min-height:28px!important;
  height:28px;
 }
 /* 3) jogador/técnico (profband): foto pequena ao lado do nome */
 .wlf-mobile .wlf-profband{
  --band-pad-y:4px;
  --band-pad-x:10px;
  --band-gap:10px;
 }
 .wlf-mobile .wlf-profband__portrait>.wlf-face,
 .wlf-mobile .wlf-profband__portrait>.wlf-portrait{
  width:36px!important;
  height:36px!important;
 }
 .wlf-mobile .wlf-profband__name h1{font-size:16px;line-height:19px}
}
'''
MOBILE_CSS = MOBILE_CSS + ELENCO_CSS + TATICAS_CSS + NOTICIAS_CSS + V23_CSS + V24_CSS
ENTRADA_BOOT_OLD = "await import('/assets/index-DfLvwi3l.js');aviso.remove()"
ENTRADA_BOOT_NEW = "await import('/assets/index-DfLvwi3l.js');await wlfPreload3D(aviso)"
ENTRADA_ANCHOR_OLD = "document.body.append(aviso);"
ENTRADA_ANCHOR_NEW = "document.body.append(aviso);\n// WLF v11 \u2014 Frente B: pr\u00e9-carregar o est\u00e1dio 3D na tela de abertura.\n//\n// Prot\u00f3tipo leg\u00edvel, sem push/deploy. N\u00c3O \u00e9 um arquivo novo servido ao\n// jogo: na integra\u00e7\u00e3o, este conte\u00fado \u00e9 inserido no entrada.js (antes do\n// try de boot) e a linha\n//     await import('/assets/index-DfLvwi3l.js');aviso.remove()\n// vira\n//     await import('/assets/index-DfLvwi3l.js');await wlfPreload3D(aviso)\n// O bloco entrada-ux (a partir do marcador `const landscape=...`) n\u00e3o \u00e9\n// tocado \u2014 ele roda depois do boot e n\u00e3o conseguiria segurar o overlay.\n//\n// Ideia (pedido do Patrick): ficar mais tempo na tela de carregamento\n// inicial, pr\u00e9-carregando os m\u00f3dulos do est\u00e1dio 3D um a um, com pausas,\n// para a abertura do est\u00e1dio depois n\u00e3o somar parse de ~2,75MB de chunks\n// + spawn de workers + constru\u00e7\u00e3o da cena no mesmo instante (v10).\n// Qualidade CHEIA, mod normal, save intocado: aqui s\u00f3 se importa m\u00f3dulo\n// e se aquece arquivo; nada de cena, GPU, DPR ou qualidade.\n//\n// Regras de seguran\u00e7a (nunca travar a abertura):\n//  - gate mobile: fora dele, comportamento atual (overlay sai na hora);\n//  - espera o boot do jogo assentar (menu/carreira) antes de importar\n//    qualquer chunk \u2014 pr\u00e9-carregar junto com o parse do main (20MB) e\n//    com o carregamento da carreira seria o pico que queremos evitar;\n//  - etapas sequenciais folha-primeiro, pausa entre elas, timeout por\n//    etapa e teto total; timeout/erro em m\u00f3dulo ABORTA o resto (o import\n//    em voo n\u00e3o \u00e9 cancel\u00e1vel e continua em segundo plano; empilhar o\n//    pr\u00f3ximo parse em cima dele recriaria o paralelismo);\n//  - bot\u00e3o \"Entrar sem esperar\" sempre vis\u00edvel;\n//  - qualquer falha aqui \u00e9 n\u00e3o-fatal: o est\u00e1dio carrega sob demanda,\n//    como hoje. O pior caso \u00e9 voltar ao comportamento da v10.\n//\n// Fonte preferida das etapas: globalThis.__wlfStadiumPreload, exposto por\n// um patch pequeno no main (ver auditoria.md) \u2014 imports relativos dentro\n// do main, imunes a troca de hash, e finish() popula o cache x9e do\n// A1e(). Sem esse patch, cai para os URLs /assets/... deste build\n// (mesma URL resolvida = mesmo registro de m\u00f3dulo do jogo).\n\nconst WLF_PRELOAD = {\n  // Teto total segurando o overlay (boot + etapas). Estourou: fecha o\n  // overlay e entra; o que j\u00e1 parseou fica, o resto carrega sob demanda.\n  overallCapMs: 75_000,\n  // Espera m\u00e1xima pelo boot assentar. Se o boot n\u00e3o assentar nisto, N\u00c3O\n  // pr\u00e9-carrega (n\u00e3o competir com carreira/menu) e entra direto.\n  bootWaitMs: 35_000,\n  // Aquecer workers com spawn+terminate: DESLIGADO por padr\u00e3o.\n  // Motivo (auditoria.md \u00a74): o jogo cria os pr\u00f3prios workers\n  // (groundLayer/stagePlan `start()` -> new Worker) e n\u00e3o h\u00e1 ponto de\n  // ado\u00e7\u00e3o sem patch no chunk; manter vivo = heap duplicado residente a\n  // sess\u00e3o inteira, e spawn+terminate paga o parse de 2,69MB/2,87MB sem\n  // garantia de cache de bytecode no Safari. Fica a flag para A/B no\n  // aparelho. O aquecimento padr\u00e3o \u00e9 s\u00f3 fetch (descartando o corpo).\n  spawnWarmWorkers: false,\n  spawnSettleMs: 2_600, // > slot de 1,8s do gate de workers da v10\n};\n\n// Etapas reserva (sem o patch no main). Ordem folha-primeiro: three e\n// cameraView n\u00e3o importam nada; camera/liveStands s\u00f3 importam o main (j\u00e1\n// carregado); groundLayer/stagePlan/stage por \u00faltimo, com as depend\u00eancias\n// grandes j\u00e1 parseadas. Importar `stage` direto puxaria index+main+18\n// depend\u00eancias em paralelo (auditoria.md \u00a72) \u2014 \u00e9 o que esta ordem evita\n// para os chunks conhecidos. bytes = tamanho da fonte, peso do progresso.\nfunction wlfFallbackSteps(importFn, fetchFn) {\n  const mod = (id, label, url, bytes, timeoutMs, pauseAfterMs) => ({\n    id, label, bytes, timeoutMs, pauseAfterMs, critical: true,\n    load: () => importFn(url),\n  });\n  return [\n    mod('three', 'Motor 3D', '/assets/three.module-7WvIFbt0.js', 595_515, 10_000, 150),\n    mod('cameraView', 'C\u00e2meras do est\u00e1dio', '/assets/cameraView-gb6CUVrW.js', 2_468, 6_000, 60),\n    mod('camera', 'C\u00e2meras do est\u00e1dio', '/assets/camera-DBiha6In.js', 10_887, 6_000, 60),\n    mod('liveStands', 'Arquibancadas', '/assets/liveStands-5spIpqnH.js', 29_973, 6_000, 100),\n    mod('groundLayer', 'Gramado e entorno', '/assets/groundLayer-C38ku2UT.js', 653_264, 12_000, 200),\n    mod('stagePlan', 'Estrutura do est\u00e1dio', '/assets/stagePlan-Csjhm8y9.js', 203_461, 8_000, 150),\n    // cameraChunk: tamanho n\u00e3o baixado nesta auditoria; peso 0 no\n    // progresso (n\u00e3o inventar n\u00famero), etapa existe para aquecer o parse.\n    mod('cameraChunk', 'C\u00e2meras do est\u00e1dio', '/assets/cameraChunk-CmijhPTQ.js', 0, 6_000, 100),\n    mod('stage', 'Est\u00e1dio 3D', '/assets/stage-DzRMlpzf.js', 1_255_358, 15_000, 250),\n    ...wlfTailSteps(fetchFn),\n  ];\n}\n\n// Cauda n\u00e3o-cr\u00edtica, igual com ou sem o patch no main (os m\u00f3dulos v\u00eam do\n// main; grain/fetch moram aqui porque n\u00e3o dependem de hash de chunk de\n// m\u00f3dulo \u2014 os URLs de worker s\u00e3o deste build e falha aqui \u00e9 inofensiva).\nfunction wlfTailSteps(fetchFn) {\n  return [\n    {\n      // prefetchGrain n\u00e3o devolve a promise (cache interno do\n      // groundLayer): dispara e espera um tempo limitado, rotulado como\n      // segundo plano. Residente: Uint8Array de 4\u00b7t\u00b2 bytes (4 texturas\n      // de concreto; t = menor dimens\u00e3o, n\u00e3o medido).\n      id: 'grain', label: 'Texturas do gramado (segundo plano)',\n      bytes: 0, timeoutMs: 2_000, pauseAfterMs: 100, critical: false,\n      load: async (results) => {\n        const ns = results.groundLayer;\n        const api = ns?.aM ?? ns; // aM = {GroundLayer, prefetchGrain}\n        api?.prefetchGrain?.('/');\n        await wlfSleep(1_500);\n      },\n    },\n    // Workers do preview do est\u00e1dio: s\u00f3 fetch+descarta (aquece o caminho\n    // service worker/OPFS; residente ~0). crowd/flagMotion s\u00e3o da\n    // partida, n\u00e3o do est\u00fadio \u2014 fora do padr\u00e3o (auditoria.md \u00a74).\n    wlfFetchStep(fetchFn, 'groundWorker', 'Aquecendo o gramado',\n      '/assets/groundWorker-CCObhA7o.js', 2_693_739, 8_000),\n    wlfFetchStep(fetchFn, 'lightWorker', 'Aquecendo a ilumina\u00e7\u00e3o',\n      '/assets/lightWorker-C2WAfnvq.js', 26_990, 4_000),\n  ];\n}\n\nfunction wlfFetchStep(fetchFn, id, label, url, bytes, timeoutMs) {\n  return {\n    id, label, bytes: 0, timeoutMs, pauseAfterMs: 100, critical: false,\n    load: async () => {\n      const ctrl = typeof AbortController !== 'undefined'\n        ? new AbortController() : null;\n      const timer = ctrl && setTimeout(() => ctrl.abort(), timeoutMs);\n      try {\n        const r = await fetchFn(url, ctrl ? { signal: ctrl.signal } : undefined);\n        if (!r?.ok) throw new Error(`HTTP ${r?.status}`);\n        // Consome descartando: residente \u00e9 s\u00f3 o chunk em tr\u00e2nsito, n\u00e3o\n        // os `bytes` inteiros de uma vez.\n        if (r.body?.getReader) {\n          const reader = r.body.getReader();\n          for (;;) { const { done } = await reader.read(); if (done) break; }\n        } else {\n          await r.arrayBuffer();\n        }\n      } finally { if (timer) clearTimeout(timer); }\n    },\n  };\n}\n\n// Spawn+terminate (flag desligada): o worker n\u00e3o posta \"ready\" \u2014 s\u00f3\n// responde a trabalho \u2014 ent\u00e3o espera-se um tempo de assentamento e\n// termina. Com o gate da v10, o spawn pesado entra na fila serializada.\nfunction wlfSpawnStep(WorkerCtor, id, label, url) {\n  return {\n    id, label, bytes: 0, timeoutMs: WLF_PRELOAD.spawnSettleMs + 2_000,\n    pauseAfterMs: 250, critical: false,\n    load: async () => {\n      const w = new WorkerCtor(url, { type: 'module', name: `wlf-preload-${id}` });\n      try {\n        await new Promise((resolve) => {\n          w.addEventListener?.('error', resolve, { once: true });\n          setTimeout(resolve, WLF_PRELOAD.spawnSettleMs);\n        });\n      } finally { try { w.terminate(); } catch { /* j\u00e1 morreu */ } }\n    },\n  };\n}\n\nfunction wlfSleep(ms) {\n  return new Promise((resolve) => setTimeout(resolve, ms));\n}\n\n// Gate: celular (pointer coarse) em tela baixa/estreita. Paisagem\n// 844\u00d7390 e retrato 390\u00d7844 entram; tablet paisagem (ex.: 1133\u00d7744) e\n// desktop ficam fora. Espelha o esp\u00edrito do bT() do main e do CSS v10\n// (pointer:coarse + max-height:560), aceitando tamb\u00e9m o retrato para\n// quem abre o jogo em p\u00e9 e gira depois.\nfunction wlfPreloadGate(env) {\n  const coarse = env.matchMedia?.('(pointer: coarse)').matches;\n  const w = env.innerWidth ?? 0;\n  const h = env.innerHeight ?? 0;\n  return Boolean(coarse && Math.min(w, h) <= 560 && Math.max(w, h) <= 1280);\n}\n\n// Executor sequencial puro (test\u00e1vel em Node com etapas falsas).\n// report({phase, label, step, total, pct, state}) \u2014 pct s\u00f3 avan\u00e7a com\n// etapa conclu\u00edda, ponderado pelos bytes conhecidos; nada de timer fake.\nasync function wlfRunSteps(steps, deps) {\n  const { report, sleep, now, escaped, deadline } = deps;\n  const totalBytes = steps.reduce((s, st) => s + (st.bytes || 0), 0);\n  let doneBytes = 0;\n  const results = {};\n  const log = [];\n  for (let i = 0; i < steps.length; i++) {\n    const step = steps[i];\n    if (escaped()) { log.push({ id: step.id, state: 'escaped' }); break; }\n    if (now() > deadline) { log.push({ id: step.id, state: 'cap' }); break; }\n    report({\n      phase: 'stadium', label: step.label, step: i + 1, total: steps.length,\n      pct: totalBytes ? Math.round((100 * doneBytes) / totalBytes) : 0,\n      state: 'loading',\n    });\n    const t0 = now();\n    let state = 'ok';\n    try {\n      results[step.id] = await Promise.race([\n        Promise.resolve().then(() => step.load(results)),\n        sleep(step.timeoutMs).then(() => { throw new Error('timeout'); }),\n      ]);\n    } catch (e) {\n      state = e?.message === 'timeout' ? 'timeout' : 'error';\n    }\n    log.push({ id: step.id, state, ms: now() - t0 });\n    if (state === 'ok') doneBytes += step.bytes || 0;\n    report({\n      phase: 'stadium', label: step.label, step: i + 1, total: steps.length,\n      pct: totalBytes ? Math.round((100 * doneBytes) / totalBytes) : 0,\n      state,\n    });\n    // M\u00f3dulo falhou/estourou: aborta o resto. O import em voo continua\n    // em segundo plano (n\u00e3o cancel\u00e1vel); seguir empilharia parse em\n    // cima dele. Etapa n\u00e3o-cr\u00edtica (grain/fetch) s\u00f3 registra e segue.\n    if (state !== 'ok' && step.critical) break;\n    if (step.pauseAfterMs) await sleep(step.pauseAfterMs);\n  }\n  return { results, log };\n}\n\n// Espera o boot assentar. Sinais, em ordem de prefer\u00eancia:\n//  1. globalThis.__wlfBootReady (patch no main: resolve quando\n//     openUnderMenu termina \u2014 menu renderizado + carreira sob o menu);\n//  2. fallback sem patch: overlay do index sumiu E #root tem filhos\n//     (o overlay do index sai em words+2,5s ou no ready da carreira;\n//     \u00e9 sinal mais fraco, por isso o respiro extra depois dele).\n// Devolve 'ready' | 'timeout' | 'escaped'. Em 'timeout' o chamador N\u00c3O\n// pr\u00e9-carrega: boot lento n\u00e3o deve ganhar concorr\u00eancia.\nasync function wlfWaitBoot(deps) {\n  const { sleep, now, escaped, getBootPromise, bootSettled, mirrorStatus } = deps;\n  const deadline = now() + WLF_PRELOAD.bootWaitMs;\n  while (now() < deadline) {\n    if (escaped()) return 'escaped';\n    mirrorStatus?.();\n    const p = getBootPromise?.();\n    if (p) {\n      const r = await Promise.race([\n        p.then(() => 'ready', () => 'ready'),\n        sleep(250).then(() => 'tick'),\n      ]);\n      if (r === 'ready') return 'ready';\n      continue;\n    }\n    if (bootSettled?.()) { await sleep(600); return 'ready'; }\n    await sleep(250);\n  }\n  return 'timeout';\n}\n\n// Overlay pr\u00f3prio, acima do overlay do index (z-index 2147483600 dele).\n// Reaproveita o `aviso` do entrada para n\u00e3o piscar tela entre fases.\nfunction wlfBuildOverlay(aviso, onEscape) {\n  aviso.textContent = '';\n  aviso.style.cssText =\n    'position:fixed;inset:0;z-index:2147483647;display:grid;' +\n    'place-content:center;justify-items:center;gap:12px;padding:24px;' +\n    'color:#e7f7fa;background:#0d171f;text-align:center;' +\n    'font:600 15px system-ui,sans-serif';\n  const title = document.createElement('div');\n  title.textContent = 'WORLD LEAGUE FOOTBALL';\n  title.style.cssText =\n    'font-size:clamp(18px,3vw,30px);letter-spacing:.035em;' +\n    'border-bottom:3px solid #46ce8c;padding-bottom:10px';\n  const status = document.createElement('div');\n  status.setAttribute('role', 'status');\n  status.setAttribute('aria-live', 'polite');\n  status.style.cssText = 'color:#b6d5c7;font-weight:500;min-height:1.4em';\n  status.textContent = 'Preparando o jogo\u2026';\n  const barOuter = document.createElement('div');\n  barOuter.style.cssText =\n    'width:min(420px,84vw);height:6px;border-radius:99px;' +\n    'background:rgba(255,255,255,.16);overflow:hidden';\n  const bar = document.createElement('div');\n  bar.style.cssText =\n    'height:100%;width:0%;background:#46ce8c;border-radius:99px;' +\n    'transition:width .35s ease';\n  barOuter.append(bar);\n  const escapeBtn = document.createElement('button');\n  escapeBtn.type = 'button';\n  escapeBtn.textContent = 'Entrar sem esperar';\n  escapeBtn.style.cssText =\n    'margin-top:6px;padding:9px 16px;border-radius:99px;cursor:pointer;' +\n    'border:1px solid rgba(255,255,255,.35);background:transparent;' +\n    'color:#e7f7fa;font:600 13px system-ui,sans-serif';\n  escapeBtn.addEventListener('click', onEscape);\n  aviso.append(title, status, barOuter, escapeBtn);\n  return {\n    setStatus(text) { if (text) status.textContent = text; },\n    setProgress(pct) { bar.style.width = `${Math.max(0, Math.min(100, pct))}%`; },\n    remove() { aviso.remove(); },\n  };\n}\n\n// Ponto de entrada chamado pelo entrada.js depois do import do index.\n// Nunca lan\u00e7a: qualquer problema fecha o overlay e o jogo segue como v10.\nasync function wlfPreload3D(aviso) {\n  let overlay = null;\n  try {\n    if (!wlfPreloadGate(window)) { aviso.remove(); return { state: 'gate-off' }; }\n    let escape = false;\n    overlay = wlfBuildOverlay(aviso, () => { escape = true; });\n    const startedAt = performance.now();\n    const now = () => performance.now();\n    const escaped = () => escape;\n\n    // Fase 1: boot do jogo (main parseia, menu renderiza, carreira abre\n    // sob o menu). Espelha o texto do overlay do index enquanto espera.\n    overlay.setStatus('Preparando o jogo\u2026');\n    const boot = await wlfWaitBoot({\n      sleep: wlfSleep, now, escaped,\n      getBootPromise: () => globalThis.__wlfBootReady,\n      bootSettled: () => {\n        const root = document.getElementById('root');\n        const indexOverlay = [...document.querySelectorAll('div[role=\"status\"]')]\n          .some((el) => el !== aviso && el.textContent.includes('WORLD LEAGUE'));\n        return Boolean(root?.childElementCount && !indexOverlay);\n      },\n      mirrorStatus: () => {\n        const el = [...document.querySelectorAll('div[role=\"status\"] span')]\n          .find((s) => s.textContent.trim());\n        if (el) overlay.setStatus(el.textContent.trim());\n      },\n    });\n    if (boot !== 'ready') return { state: `boot-${boot}` };\n\n    // Fase 2: m\u00f3dulos do est\u00e1dio, um a um.\n    const fromMain = globalThis.__wlfStadiumPreload;\n    const steps = fromMain?.steps?.length\n      ? [...fromMain.steps,\n         ...wlfTailSteps((url, opts) => fetch(url, opts))]\n      : wlfFallbackSteps((url) => import(url), (url, opts) => fetch(url, opts));\n    if (WLF_PRELOAD.spawnWarmWorkers && typeof Worker !== 'undefined') {\n      steps.push(\n        wlfSpawnStep(Worker, 'groundWorkerSpawn', 'Aquecendo o gramado',\n          '/assets/groundWorker-CCObhA7o.js'),\n        wlfSpawnStep(Worker, 'lightWorkerSpawn', 'Aquecendo a ilumina\u00e7\u00e3o',\n          '/assets/lightWorker-C2WAfnvq.js'),\n      );\n    }\n    // Snapshot compacto de card n\u00e3o pode construir outro Stage em\n    // paralelo com o parse: a v10 (E8) j\u00e1 espera enquanto\n    // __wlfStadiumLive estiver ligado; ligamos durante a fase 2.\n    globalThis.__wlfStadiumLive = true;\n    let results; let log;\n    try {\n      ({ results, log } = await wlfRunSteps(steps, {\n      sleep: wlfSleep, now, escaped,\n      deadline: startedAt + WLF_PRELOAD.overallCapMs,\n      report: ({ label, step, total, pct }) => {\n        overlay.setStatus(\n          `Preparando o est\u00e1dio 3D \u2014 etapa ${step} de ${total} \u00b7 ${label}`);\n        overlay.setProgress(pct);\n      },\n      }));\n    } finally {\n      globalThis.__wlfStadiumLive = false;\n    }\n    // Com o patch no main, popula o cache do A1e() (x9e) para a primeira\n    // abertura do est\u00e1dio nem pagar as pausas do A1e sequencial da v10.\n    try { fromMain?.finish?.(results); } catch { /* cache \u00e9 b\u00f4nus */ }\n    overlay.setProgress(100);\n    overlay.setStatus('Pronto');\n    await wlfSleep(250);\n    return { state: 'done', log };\n  } catch (e) {\n    return { state: 'error', error: String(e?.message ?? e) };\n  } finally {\n    overlay?.remove();\n    aviso.remove();\n  }\n}\n\n// Export para o teste em Node; no navegador/entrada isto \u00e9 inerte.\nif (typeof module !== 'undefined' && module.exports) {\n  module.exports = {\n    WLF_PRELOAD, wlfPreloadGate, wlfRunSteps, wlfWaitBoot,\n    wlfFallbackSteps, wlfTailSteps, wlfFetchStep, wlfSpawnStep,\n  };\n}\n"

def patch_main(path):
    text = open(path, encoding="utf-8").read()
    for olds, new, want in MAIN_PATCHES:
        if new in text:
            if text.count(new) != want:
                raise SystemExit(f"{path}: patch novo ocorre "
                                 f"{text.count(new)}x, esperado {want}: "
                                 f"{new[:60]}...")
            print(f"{path}: patch já aplicado, pulando")
            continue
        found = [old for old in olds if text.count(old) == want]
        if len(found) > 1:
            found = [max(found, key=len)]
        if len(found) != 1 and (new[:60] in text or ('Ue=async' in olds[0] and '__wlfStadiumLive' in text)):
            print(f"{path}: patch ja aplicado (editado depois), pulando")
            continue
        if len(found) != 1:
            counts = [text.count(old) for old in olds]
            raise SystemExit(
                f"{path}: padrão esperado {want}x, achou {counts}: "
                f"{olds[0][:60]}...")
        text = text.replace(found[0], new)
        print(f"{path}: patch aplicado")
    open(path, "w", encoding="utf-8").write(text)


def patch_entrada(path):
    text = open(path, encoding="utf-8").read()
    # Frente A: packs enxuto + print (mod carrega sempre; so some copia).
    if ENTRADA_NEW in text:
        print(f"{path}: packs enxuto v9 já presente, pulando")
    elif text.count(ENTRADA_OLD) == 1:
        text = text.replace(ENTRADA_OLD, ENTRADA_NEW)
        print(f"{path}: packs enxuto v11 aplicado")
    else:
        raise SystemExit(f"{path}: bloco packs.json não encontrado "
                         f"({text.count(ENTRADA_OLD)}x)")
    if ENTRADA_BOOT_NEW in text:
        print(f"{path}: pre-carga 3D v11 ja presente, pulando")
    elif text.count(ENTRADA_BOOT_OLD) == 1 and text.count(ENTRADA_ANCHOR_OLD) == 1:
        text = text.replace(ENTRADA_ANCHOR_OLD, ENTRADA_ANCHOR_NEW)
        text = text.replace(ENTRADA_BOOT_OLD, ENTRADA_BOOT_NEW)
        print(f"{path}: pre-carga 3D v11 aplicada")
    else:
        raise SystemExit(f"{path}: boot do entrada nao encontrado "
                         f"({text.count(ENTRADA_BOOT_OLD)}x/"
                         f"{text.count(ENTRADA_ANCHOR_OLD)}x)")
    m = __import__("re").search(r"const landscape\s*=\s*matchMedia\(\s*'?\(orientation:landscape\)", text)
    idx = m.start() if m else -1
    if idx < 0:
        raise SystemExit(f"{path}: bloco do pager/UX não encontrado")
    new_text = text[:idx] + ENTRADA_UX
    if new_text == text:
        print(f"{path}: bloco UX v9 já presente, pulando")
    else:
        print(f"{path}: bloco UX v11 aplicado")
        text = new_text
    # v13 L1: modo leve no entrada (pre-carga 3D pulada).
    for olds, new, want in PERF_PATCHES_ENTRADA:
        if new in text:
            if text.count(new) != want:
                raise SystemExit(f"{path}: patch entrada v13 ocorre "
                                 f"{text.count(new)}x, esperado {want}: "
                                 f"{new[:60]}...")
            print(f"{path}: patch entrada v13 já aplicado, pulando")
            continue
        found = [old for old in olds if text.count(old) == want]
        if len(found) != 1:
            counts = [text.count(old) for old in olds]
            raise SystemExit(
                f"{path}: padrão entrada v13 esperado {want}x, "
                f"achou {counts}: {olds[0][:60]}...")
        text = text.replace(found[0], new)
        print(f"{path}: patch entrada v13 aplicado")
    open(path, "w", encoding="utf-8").write(text)


def patch_mobile_css(entrada_path):
    css_path = os.path.join(os.path.dirname(os.path.abspath(entrada_path)),
                            "mobile.css")
    if not os.path.exists(css_path):
        print(f"{css_path}: não existe, pulando camada mobile")
        return
    current = open(css_path, encoding="utf-8").read()
    if current == MOBILE_CSS:
        print(f"{css_path}: camada mobile v11 já presente, pulando")
        return
    open(css_path, "w", encoding="utf-8").write(MOBILE_CSS)
    print(f"{css_path}: camada mobile v11 aplicada")



# ===== WLF v16 enxuta store (ver docstring) =====
# helper v16 substitui o v15 na L1 (mesma API + store); MAIN_PATCHES
# ja somado referencia os objetos, entao troca tambem nele por identidade
_HELPER16_PATCH = [['/* WLF enxuta v16: store tipado onde o marcador v15 e caro + catalogo plain\n   liberado. Medido (V8): marcador delta v15 custa ~35 B/jogador incremental\n   (3,8 MB/107k) e ja e o minimo save-safe (ref:1/version/source/rating);\n   trocar por slot/shared economiza isso mas quebra save/GPa/versao ou exige\n   injecao em todo caminho de serializacao. O catalogo real do mod ja e\n   binario tipado (mobile-profiles.mjs, Proxy+bytes): duplicar os valores\n   fora da regiao num store novo + Map custa MAIS que o marcador. Por isso o\n   store tipado entra so onde ele ganha: (1) marcador caro (full:1 sem\n   catalogo/newgen ou delta com >=8 chaves) vira lanes tipadas + marcador\n   slim, com o save injetando o marcador v15 exato (delta ou full) no\n   savePreps; (2) catalogo abilityProfiles em objetos plain (sem binario)\n   vira lanes tipadas + entrada slim com slot, dya/fb materializam; (3)\n   catalogo behaviours plain e liberado apos anexar behaviour a todos\n   (nova carreira/aplicar mod recarregam, como o world.players da v13).\n   Float/fora de faixa nao entra no store: fica marcador v15. */\nconst __wlfX=(()=>{let cache=new WeakMap();const ids=new WeakMap();\nlet tierMode="region",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nlet catalogSlimmed=!1,behavioursFreed=!1;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nconst intLane=v=>Number.isInteger(v)&&v>=1&&v<=100;\n/* ---- store tipado generico (lanes do desenho: 24+9+mascaras+rating/refAge) ---- */\nfunction makeStore(){let cap=1024,n=0;const free=[];\n let vals=new Uint8Array(cap*24),comps=new Uint8Array(cap*9),\n  maskV=new Uint32Array(cap),maskC=new Uint16Array(cap),\n  rating=new Uint8Array(cap),refAge=new Uint8Array(cap),refAgeHas=new Uint8Array(cap);\n function grow(){const c2=cap*2;\n  const nv=new Uint8Array(c2*24);nv.set(vals);vals=nv;\n  const nc=new Uint8Array(c2*9);nc.set(comps);comps=nc;\n  const nmv=new Uint32Array(c2);nmv.set(maskV);maskV=nmv;\n  const nmc=new Uint16Array(c2);nmc.set(maskC);maskC=nmc;\n  const nr=new Uint8Array(c2);nr.set(rating);rating=nr;\n  const na=new Uint8Array(c2);na.set(refAge);refAge=na;\n  const nah=new Uint8Array(c2);nah.set(refAgeHas);refAgeHas=nah;cap=c2}\n function eligible(p){if(!p||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n  if(!intLane(p.rating))return!1;\n  if(p.referenceAge!==void 0&&!(Number.isInteger(p.referenceAge)&&p.referenceAge>=0&&p.referenceAge<=255))return!1;\n  for(const k of Object.keys(p))\n   if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n  for(const k of Object.keys(p.values))if(!_y.includes(k)||!intLane(p.values[k]))return!1;\n  if(p.components)for(const k of Object.keys(p.components))\n   if(!XD.includes(k)||!intLane(p.components[k]))return!1;\n  return!0}\n function write(slot,p){maskV[slot]=0;maskC[slot]=0;\n  _y.forEach((k,j)=>{const v=p.values[k];\n   if(v!==void 0){vals[slot*24+j]=v;maskV[slot]|=1<<j}});\n  XD.forEach((k,j)=>{const v=p.components?.[k];\n   if(v!==void 0){comps[slot*9+j]=v;maskC[slot]|=1<<j}});\n  rating[slot]=p.rating;\n  refAgeHas[slot]=p.referenceAge!==void 0?1:0;\n  refAge[slot]=p.referenceAge??0}\n function alloc(p,slot){if(!eligible(p))return-1;\n  if(slot===void 0||slot<0){slot=free.length?free.pop():n++;\n   if(slot>=cap)grow()}\n  write(slot,p);return slot}\n function materialize(slot,ratingOverride,refAgeOverride){\n  if(slot===void 0||slot<0||slot>=n)return;\n  const values={};_y.forEach((k,j)=>{if(maskV[slot]>>j&1)values[k]=vals[slot*24+j]});\n  const c={version:2,source:"wlf",\n   rating:ratingOverride!==void 0?ratingOverride:rating[slot],values};\n  if(maskC[slot]){const components={};\n   XD.forEach((k,j)=>{if(maskC[slot]>>j&1)components[k]=comps[slot*9+j]});\n   c.components=components}\n  const ra=refAgeOverride!==void 0?refAgeOverride:\n   refAgeHas[slot]?refAge[slot]:void 0;\n  if(ra!==void 0)c.referenceAge=ra;\n  return c}\n return{eligible,alloc,materialize,\n  release(slot){if(slot>=0&&slot<n)free.push(slot)},\n  reset(){n=0;free.length=0},\n  size:()=>n,bytes:()=>vals.byteLength+comps.byteLength+maskV.byteLength+\n   maskC.byteLength+rating.byteLength+refAge.byteLength+refAgeHas.byteLength}}\nconst PStore=makeStore(),CStore=makeStore();\nconst playerIdx=new Map();\nfunction releasePlayer(id){const s=playerIdx.get(id);\n if(s!==void 0){playerIdx.delete(id);PStore.release(s)}}\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction catSlot(id){try{const e=md().abilityProfiles?.players?.[id];\n  const s=e?.abilityProfile?.slot;\n  return Number.isInteger(s)?s:void 0}catch{return}}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p);if(hit)return hit}\n let full;\n if(Number.isInteger(p.slot))full=CStore.materialize(p.slot,p.rating);\n if(!full&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&playerIdx.has(id))\n  full=PStore.materialize(playerIdx.get(id),p.rating,p.referenceAge);\n if(!full&&catalogSlimmed){const s=catSlot(id);\n  if(s!==void 0){const base=CStore.materialize(s);\n   if(base){const values={...base.values,...p.values};\n    for(const k of p.dropV||[])delete values[k];\n    const components={...base.components,...p.components};\n    for(const k of p.dropC||[])delete components[k];\n    full={version:2,source:"wlf",rating:p.rating,values};\n    if(Object.keys(components).length)full.components=components;\n    if(p.referenceAge!==void 0)full.referenceAge=p.referenceAge}}}\n if(!full){try{full=J_n(id,p,md().abilityProfiles)}catch{}}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192){cache=new WeakMap();cacheCount=0}\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n if(Number.isInteger(p.slot))return CStore.materialize(p.slot,p.rating);\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction catEntry(id,entry){const s=entry?.abilityProfile?.slot;\n if(!Number.isInteger(s))return entry;\n const full=CStore.materialize(s,entry.abilityProfile.rating);\n return full?{...entry,abilityProfile:full}:entry}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction markerFor(player,p,cat){const marker={ref:1,version:2,source:"wlf",\n  rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n return marker}\nfunction storeExpensive(player,p,marker){\n const keys=Object.keys(marker.values||{}).length+\n  Object.keys(marker.components||{}).length;\n if(marker.full!==1&&keys<8)return null;\n if(!PStore.eligible(p))return null;\n const slot=PStore.alloc(p,playerIdx.get(player.id));\n if(slot<0)return null;\n const slim={ref:1,version:2,source:"wlf",rating:p.rating};\n if(p.referenceAge!==void 0)slim.referenceAge=p.referenceAge;\n if(!sameProfile(PStore.materialize(slot),p)){\n  if(!playerIdx.has(player.id))PStore.release(slot);return null}\n playerIdx.set(player.id,slot);\n return slim}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker=markerFor(player,p,cat);\n const slim=storeExpensive(player,p,marker);\n if(slim){ids.set(slim,player.id);player.abilityProfile=slim;return!0}\n releasePlayer(player.id);\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n releasePlayer(player.id);\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction saveMarker(id){const slot=playerIdx.get(id);\n if(slot===void 0)return;\n const p=PStore.materialize(slot);if(!p)return;\n let cat;try{cat=dya(id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n return markerFor({id},p,cat)}\nfunction isStoredMarker(p){return isRef(p)&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&\n ids.get(p)!==void 0&&playerIdx.has(ids.get(p))}\nfunction savePlayer(f,careerHistory){\n if(isStoredMarker(f.abilityProfile)){\n  const m=saveMarker(f.id);\n  if(m)return{...f,abilityProfile:m,\n   ...(careerHistory!==void 0?{careerHistory}:{})}}\n return careerHistory!==void 0?{...f,careerHistory}:f}\nfunction saveField(k,h,qje){\n if(k==="careerHistory"&&Array.isArray(h)&&h.length)return qje(h);\n if(k==="abilityProfile"&&isStoredMarker(h)){\n  const m=saveMarker(ids.get(h));if(m)return m}\n return h}\nfunction plainPlayers(obj){try{\n  if(!obj||typeof obj!=="object"||Array.isArray(obj))return!1;\n  const keys=Object.keys(obj);if(!keys.length)return!1;\n  const d=Object.getOwnPropertyDescriptor(obj,keys[0]);\n  return !!d&&typeof d.value==="object"&&d.value!==null}catch{return!1}}\nfunction slimCatalog(){if(catalogSlimmed||!gate())return 0;\n let cat;try{cat=md().abilityProfiles}catch{return 0}\n if(!cat||cat.version!==1||!plainPlayers(cat.players))return 0;\n try{const sample=Object.keys(cat.players)[0];\n  if(typeof scores==="function"&&scores(cat,sample))return 0}catch{}\n try{LFo()}catch{}\n let slimmed=0;\n for(const[id,entry]of Object.entries(cat.players)){\n  const p=entry?.abilityProfile;\n  if(!p||Number.isInteger(p.slot))continue;\n  const slot=CStore.alloc(p);\n  if(slot<0)continue;\n  entry.abilityProfile={ref:1,version:2,source:"wlf",rating:p.rating,slot};\n  slimmed++}\n if(slimmed){catalogSlimmed=!0;globalThis.__wlfWorldFreed=1}\n return slimmed}\nlet behStore=null;\nfunction freeBehaviours(){if(behavioursFreed||!gate())return 0;\n let beh;try{beh=md().behaviours}catch{return 0}\n if(!beh||beh.version!==1||!plainPlayers(beh.players))return 0;\n const ids=Object.keys(beh.players).sort();\n const lanes=new Int16Array(ids.length*4),mask=new Uint8Array(ids.length);\n const KEYS=["shot","takeOn","longPass","cross"];\n ids.forEach((id,i)=>{let b;try{b=$9o(beh.players[id])}catch{}\n  if(!b)return;\n  KEYS.forEach((k,j)=>{if(b[k]!==void 0){\n   lanes[i*4+j]=Math.round(b[k]*1e3);mask[i]|=1<<j}})});\n behStore={ids,lanes,mask};\n beh.players={};behavioursFreed=!0;globalThis.__wlfWorldFreed=1;\n return ids.length}\nfunction attachBehaviour(player){if(!behStore||player.behaviour)return player;\n const{ids,lanes,mask}=behStore;\n let lo=0,hi=ids.length-1;\n while(lo<=hi){const mid=(lo+hi)>>1;\n  if(ids[mid]===player.id){\n   if(mask[mid]){const b={},KEYS=["shot","takeOn","longPass","cross"];\n    KEYS.forEach((k,j)=>{if(mask[mid]>>j&1)b[k]=lanes[mid*4+j]/1e3});\n    player.behaviour=b}\n   return player}\n  if(ids[mid]<player.id)lo=mid+1;else hi=mid-1}\n return player}\nfunction freePacks(store){try{\n  const seen=new Set();\n  const clear=(obj,key)=>{try{const t=obj?.[key];\n    if(t&&typeof t==="object"&&!seen.has(t)){seen.add(t);\n     if(plainPlayers(t.players))t.players={}}}catch{}};\n  const worlds=[];\n  try{worlds.push(store?.activeMods?.().merged?.world)}catch{}\n  for(const p of store?.modPacks||[])worlds.push(p?.world,p);\n  worlds.push(store?.ownWorldFiles);\n  let cat;try{cat=md().abilityProfiles}catch{}\n  for(const w of worlds){if(!w||typeof w!=="object")continue;\n   clear(w,"behaviours");\n   if(catalogSlimmed&&w.abilityProfiles&&w.abilityProfiles!==cat)\n    clear(w,"abilityProfiles")}\n }catch{}}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweep(state){if(!state?.teams||!state?.playersMap||!gate())return null;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(compact(player))st.compacted++;\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n st.catalogSlimmed=slimCatalog();st.behavioursFreed=freeBehaviours();\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n return st}\nfunction loadPlayers(state,catalogFn){\n playerIdx.clear();PStore.reset();cache=new WeakMap();cacheCount=0;\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,load:!0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){\n    const marker=player.abilityProfile;\n    const keys=Object.keys(marker.values||{}).length+\n     Object.keys(marker.components||{}).length;\n    if(marker.full===1||keys>=8){\n     const full=expand(player.id,marker,!1);\n     if(full){const slim=storeExpensive(player,full,marker);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}}}\n    st.markers++;return}\n   let full;\n   if(catalogSlimmed)full=expand(player.id,player.abilityProfile,!1);\n   else{try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n    if(!full)full=fullRef(player.abilityProfile)}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&compact(player))st.compacted++;\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile)){st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n if(mobile&&country){st.catalogSlimmed=slimCatalog();\n  st.behavioursFreed=freeBehaviours();\n  lastSweepAt=Date.now();lastCountry=country;lastStats=st}\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\nconst api={isRef,fullRef,expand,prof,profOf,catEntry,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,savePlayer,saveField,saveMarker,\n release:player=>releasePlayer(player?.id),slimCatalog,freeBehaviours,freePacks,\n attachBehaviour,\n clearCache(){cache=new WeakMap();cacheCount=0},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode,\n storeStats:()=>({playerSlots:PStore.size(),catalogSlots:CStore.size(),\n  playerIdx:playerIdx.size,catalogSlimmed,behavioursFreed,\n  bytes:PStore.bytes()+CStore.bytes()})};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM', '/* WLF enxuta v15: atributo preguiçoso = atributo real.\n   Fora da região da carreira, abilityProfile vira marcador ref:1 (forma que o\n   próprio jogo já lê no load via J_n): delta exato contra o catálogo, ou\n   valores completos p/ quem não está no catálogo. Nada é apagado:\n   behaviour fica no objeto. Os funis leitores (aRe/m0/S_/ZSe/h_/fJ/fb/$Qe)\n   resolvem o marcador para o objeto completo idêntico antes de ler. */\nconst __wlfX=(()=>{let cache=new WeakMap();const ids=new WeakMap();\nlet tierMode="region",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p);if(hit)return hit}\n let full;try{full=J_n(id,p,md().abilityProfiles)}catch{}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192){cache=new WeakMap();cacheCount=0}\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker={ref:1,version:2,source:"wlf",rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweep(state){if(!state?.teams||!state?.playersMap||!gate())return null;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(compact(player))st.compacted++;\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n return st}\nfunction loadPlayers(state,catalogFn){\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,load:!0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){st.markers++;return}\n   let full;try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&compact(player))st.compacted++;\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile))st.markers++};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n if(mobile&&country){lastSweepAt=Date.now();lastCountry=country;lastStats=st}\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\nconst api={isRef,fullRef,expand,prof,profOf,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,\n clearCache(){cache=new WeakMap();cacheCount=0},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM', '/* WLF enxuta v15: atributo preguiçoso = atributo real.\n   Fora da região da carreira, abilityProfile vira marcador ref:1 (forma que o\n   próprio jogo já lê no load via J_n): delta exato contra o catálogo, ou\n   valores completos p/ quem não está no catálogo. Nada é apagado:\n   behaviour fica no objeto. Os funis leitores (aRe/m0/S_/ZSe/h_/fJ/fb/$Qe)\n   resolvem o marcador para o objeto completo idêntico antes de ler. */\nconst __wlfX=(()=>{let cache=new WeakMap();const ids=new WeakMap();\nlet tierMode="country",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p);if(hit)return hit}\n let full;try{full=J_n(id,p,md().abilityProfiles)}catch{}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192){cache=new WeakMap();cacheCount=0}\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker={ref:1,version:2,source:"wlf",rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweep(state){if(!state?.teams||!state?.playersMap||!gate())return null;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(compact(player))st.compacted++;\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n return st}\nfunction loadPlayers(state,catalogFn){\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,load:!0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){st.markers++;return}\n   let full;try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&compact(player))st.compacted++;\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile))st.markers++};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n if(mobile&&country){lastSweepAt=Date.now();lastCountry=country;lastStats=st}\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\nconst api={isRef,fullRef,expand,prof,profOf,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,\n clearCache(){cache=new WeakMap();cacheCount=0},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM', 'function ffa(){return bT()?{usedM'], '/* WLF enxuta v16: store tipado onde o marcador v15 e caro + catalogo plain\n   liberado. Medido (V8): marcador delta v15 custa ~35 B/jogador incremental\n   (3,8 MB/107k) e ja e o minimo save-safe (ref:1/version/source/rating);\n   trocar por slot/shared economiza isso mas quebra save/GPa/versao ou exige\n   injecao em todo caminho de serializacao. O catalogo real do mod ja e\n   binario tipado (mobile-profiles.mjs, Proxy+bytes): duplicar os valores\n   fora da regiao num store novo + Map custa MAIS que o marcador. Por isso o\n   store tipado entra so onde ele ganha: (1) marcador caro (full:1 sem\n   catalogo/newgen ou delta com >=8 chaves) vira lanes tipadas + marcador\n   slim, com o save injetando o marcador v15 exato (delta ou full) no\n   savePreps; (2) catalogo abilityProfiles em objetos plain (sem binario)\n   vira lanes tipadas + entrada slim com slot, dya/fb materializam; (3)\n   catalogo behaviours plain e liberado apos anexar behaviour a todos\n   (nova carreira/aplicar mod recarregam, como o world.players da v13).\n   Float/fora de faixa nao entra no store: fica marcador v15. */\nconst __wlfX=(()=>{let cache=new WeakMap();const ids=new WeakMap();\nlet tierMode="country",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nlet catalogSlimmed=!1,behavioursFreed=!1;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nconst intLane=v=>Number.isInteger(v)&&v>=1&&v<=100;\n/* ---- store tipado generico (lanes do desenho: 24+9+mascaras+rating/refAge) ---- */\nfunction makeStore(){let cap=1024,n=0;const free=[];\n let vals=new Uint8Array(cap*24),comps=new Uint8Array(cap*9),\n  maskV=new Uint32Array(cap),maskC=new Uint16Array(cap),\n  rating=new Uint8Array(cap),refAge=new Uint8Array(cap),refAgeHas=new Uint8Array(cap);\n function grow(){const c2=cap*2;\n  const nv=new Uint8Array(c2*24);nv.set(vals);vals=nv;\n  const nc=new Uint8Array(c2*9);nc.set(comps);comps=nc;\n  const nmv=new Uint32Array(c2);nmv.set(maskV);maskV=nmv;\n  const nmc=new Uint16Array(c2);nmc.set(maskC);maskC=nmc;\n  const nr=new Uint8Array(c2);nr.set(rating);rating=nr;\n  const na=new Uint8Array(c2);na.set(refAge);refAge=na;\n  const nah=new Uint8Array(c2);nah.set(refAgeHas);refAgeHas=nah;cap=c2}\n function eligible(p){if(!p||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n  if(!intLane(p.rating))return!1;\n  if(p.referenceAge!==void 0&&!(Number.isInteger(p.referenceAge)&&p.referenceAge>=0&&p.referenceAge<=255))return!1;\n  for(const k of Object.keys(p))\n   if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n  for(const k of Object.keys(p.values))if(!_y.includes(k)||!intLane(p.values[k]))return!1;\n  if(p.components)for(const k of Object.keys(p.components))\n   if(!XD.includes(k)||!intLane(p.components[k]))return!1;\n  return!0}\n function write(slot,p){maskV[slot]=0;maskC[slot]=0;\n  _y.forEach((k,j)=>{const v=p.values[k];\n   if(v!==void 0){vals[slot*24+j]=v;maskV[slot]|=1<<j}});\n  XD.forEach((k,j)=>{const v=p.components?.[k];\n   if(v!==void 0){comps[slot*9+j]=v;maskC[slot]|=1<<j}});\n  rating[slot]=p.rating;\n  refAgeHas[slot]=p.referenceAge!==void 0?1:0;\n  refAge[slot]=p.referenceAge??0}\n function alloc(p,slot){if(!eligible(p))return-1;\n  if(slot===void 0||slot<0){slot=free.length?free.pop():n++;\n   if(slot>=cap)grow()}\n  write(slot,p);return slot}\n function materialize(slot,ratingOverride,refAgeOverride){\n  if(slot===void 0||slot<0||slot>=n)return;\n  const values={};_y.forEach((k,j)=>{if(maskV[slot]>>j&1)values[k]=vals[slot*24+j]});\n  const c={version:2,source:"wlf",\n   rating:ratingOverride!==void 0?ratingOverride:rating[slot],values};\n  if(maskC[slot]){const components={};\n   XD.forEach((k,j)=>{if(maskC[slot]>>j&1)components[k]=comps[slot*9+j]});\n   c.components=components}\n  const ra=refAgeOverride!==void 0?refAgeOverride:\n   refAgeHas[slot]?refAge[slot]:void 0;\n  if(ra!==void 0)c.referenceAge=ra;\n  return c}\n return{eligible,alloc,materialize,\n  release(slot){if(slot>=0&&slot<n)free.push(slot)},\n  reset(){n=0;free.length=0},\n  size:()=>n,bytes:()=>vals.byteLength+comps.byteLength+maskV.byteLength+\n   maskC.byteLength+rating.byteLength+refAge.byteLength+refAgeHas.byteLength}}\nconst PStore=makeStore(),CStore=makeStore();\nconst playerIdx=new Map();\nfunction releasePlayer(id){const s=playerIdx.get(id);\n if(s!==void 0){playerIdx.delete(id);PStore.release(s)}}\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction catSlot(id){try{const e=md().abilityProfiles?.players?.[id];\n  const s=e?.abilityProfile?.slot;\n  return Number.isInteger(s)?s:void 0}catch{return}}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p);if(hit)return hit}\n let full;\n if(Number.isInteger(p.slot))full=CStore.materialize(p.slot,p.rating);\n if(!full&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&playerIdx.has(id))\n  full=PStore.materialize(playerIdx.get(id),p.rating,p.referenceAge);\n if(!full&&catalogSlimmed){const s=catSlot(id);\n  if(s!==void 0){const base=CStore.materialize(s);\n   if(base){const values={...base.values,...p.values};\n    for(const k of p.dropV||[])delete values[k];\n    const components={...base.components,...p.components};\n    for(const k of p.dropC||[])delete components[k];\n    full={version:2,source:"wlf",rating:p.rating,values};\n    if(Object.keys(components).length)full.components=components;\n    if(p.referenceAge!==void 0)full.referenceAge=p.referenceAge}}}\n if(!full){try{full=J_n(id,p,md().abilityProfiles)}catch{}}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192){cache=new WeakMap();cacheCount=0}\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n if(Number.isInteger(p.slot))return CStore.materialize(p.slot,p.rating);\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction catEntry(id,entry){const s=entry?.abilityProfile?.slot;\n if(!Number.isInteger(s))return entry;\n const full=CStore.materialize(s,entry.abilityProfile.rating);\n return full?{...entry,abilityProfile:full}:entry}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction markerFor(player,p,cat){const marker={ref:1,version:2,source:"wlf",\n  rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n return marker}\nfunction storeExpensive(player,p,marker){\n const keys=Object.keys(marker.values||{}).length+\n  Object.keys(marker.components||{}).length;\n if(marker.full!==1&&keys<8)return null;\n if(!PStore.eligible(p))return null;\n const slot=PStore.alloc(p,playerIdx.get(player.id));\n if(slot<0)return null;\n const slim={ref:1,version:2,source:"wlf",rating:p.rating};\n if(p.referenceAge!==void 0)slim.referenceAge=p.referenceAge;\n if(!sameProfile(PStore.materialize(slot),p)){\n  if(!playerIdx.has(player.id))PStore.release(slot);return null}\n playerIdx.set(player.id,slot);\n return slim}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker=markerFor(player,p,cat);\n const slim=storeExpensive(player,p,marker);\n if(slim){ids.set(slim,player.id);player.abilityProfile=slim;return!0}\n releasePlayer(player.id);\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n releasePlayer(player.id);\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction saveMarker(id){const slot=playerIdx.get(id);\n if(slot===void 0)return;\n const p=PStore.materialize(slot);if(!p)return;\n let cat;try{cat=dya(id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n return markerFor({id},p,cat)}\nfunction isStoredMarker(p){return isRef(p)&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&\n ids.get(p)!==void 0&&playerIdx.has(ids.get(p))}\nfunction savePlayer(f,careerHistory){\n if(isStoredMarker(f.abilityProfile)){\n  const m=saveMarker(f.id);\n  if(m)return{...f,abilityProfile:m,\n   ...(careerHistory!==void 0?{careerHistory}:{})}}\n return careerHistory!==void 0?{...f,careerHistory}:f}\nfunction saveField(k,h,qje){\n if(k==="careerHistory"&&Array.isArray(h)&&h.length)return qje(h);\n if(k==="abilityProfile"&&isStoredMarker(h)){\n  const m=saveMarker(ids.get(h));if(m)return m}\n return h}\nfunction plainPlayers(obj){try{\n  if(!obj||typeof obj!=="object"||Array.isArray(obj))return!1;\n  const keys=Object.keys(obj);if(!keys.length)return!1;\n  const d=Object.getOwnPropertyDescriptor(obj,keys[0]);\n  return !!d&&typeof d.value==="object"&&d.value!==null}catch{return!1}}\nfunction slimCatalog(){if(catalogSlimmed||!gate())return 0;\n let cat;try{cat=md().abilityProfiles}catch{return 0}\n if(!cat||cat.version!==1||!plainPlayers(cat.players))return 0;\n try{const sample=Object.keys(cat.players)[0];\n  if(typeof scores==="function"&&scores(cat,sample))return 0}catch{}\n try{LFo()}catch{}\n let slimmed=0;\n for(const[id,entry]of Object.entries(cat.players)){\n  const p=entry?.abilityProfile;\n  if(!p||Number.isInteger(p.slot))continue;\n  const slot=CStore.alloc(p);\n  if(slot<0)continue;\n  entry.abilityProfile={ref:1,version:2,source:"wlf",rating:p.rating,slot};\n  slimmed++}\n if(slimmed){catalogSlimmed=!0;globalThis.__wlfWorldFreed=1}\n return slimmed}\nlet behStore=null;\nfunction freeBehaviours(){if(behavioursFreed||!gate())return 0;\n let beh;try{beh=md().behaviours}catch{return 0}\n if(!beh||beh.version!==1||!plainPlayers(beh.players))return 0;\n const ids=Object.keys(beh.players).sort();\n const lanes=new Int16Array(ids.length*4),mask=new Uint8Array(ids.length);\n const KEYS=["shot","takeOn","longPass","cross"];\n ids.forEach((id,i)=>{let b;try{b=$9o(beh.players[id])}catch{}\n  if(!b)return;\n  KEYS.forEach((k,j)=>{if(b[k]!==void 0){\n   lanes[i*4+j]=Math.round(b[k]*1e3);mask[i]|=1<<j}})});\n behStore={ids,lanes,mask};\n beh.players={};behavioursFreed=!0;globalThis.__wlfWorldFreed=1;\n return ids.length}\nfunction attachBehaviour(player){if(!behStore||player.behaviour)return player;\n const{ids,lanes,mask}=behStore;\n let lo=0,hi=ids.length-1;\n while(lo<=hi){const mid=(lo+hi)>>1;\n  if(ids[mid]===player.id){\n   if(mask[mid]){const b={},KEYS=["shot","takeOn","longPass","cross"];\n    KEYS.forEach((k,j)=>{if(mask[mid]>>j&1)b[k]=lanes[mid*4+j]/1e3});\n    player.behaviour=b}\n   return player}\n  if(ids[mid]<player.id)lo=mid+1;else hi=mid-1}\n return player}\nfunction freePacks(store){try{\n  const seen=new Set();\n  const clear=(obj,key)=>{try{const t=obj?.[key];\n    if(t&&typeof t==="object"&&!seen.has(t)){seen.add(t);\n     if(plainPlayers(t.players))t.players={}}}catch{}};\n  const worlds=[];\n  try{worlds.push(store?.activeMods?.().merged?.world)}catch{}\n  for(const p of store?.modPacks||[])worlds.push(p?.world,p);\n  worlds.push(store?.ownWorldFiles);\n  let cat;try{cat=md().abilityProfiles}catch{}\n  for(const w of worlds){if(!w||typeof w!=="object")continue;\n   clear(w,"behaviours");\n   if(catalogSlimmed&&w.abilityProfiles&&w.abilityProfiles!==cat)\n    clear(w,"abilityProfiles")}\n }catch{}}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweep(state){if(!state?.teams||!state?.playersMap||!gate())return null;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(compact(player))st.compacted++;\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n st.catalogSlimmed=slimCatalog();st.behavioursFreed=freeBehaviours();\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n return st}\nfunction loadPlayers(state,catalogFn){\n playerIdx.clear();PStore.reset();cache=new WeakMap();cacheCount=0;\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,load:!0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){\n    const marker=player.abilityProfile;\n    const keys=Object.keys(marker.values||{}).length+\n     Object.keys(marker.components||{}).length;\n    if(marker.full===1||keys>=8){\n     const full=expand(player.id,marker,!1);\n     if(full){const slim=storeExpensive(player,full,marker);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}}}\n    st.markers++;return}\n   let full;\n   if(catalogSlimmed)full=expand(player.id,player.abilityProfile,!1);\n   else{try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n    if(!full)full=fullRef(player.abilityProfile)}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&compact(player))st.compacted++;\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile)){st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n if(mobile&&country){st.catalogSlimmed=slimCatalog();\n  st.behavioursFreed=freeBehaviours();\n  lastSweepAt=Date.now();lastCountry=country;lastStats=st}\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\nconst api={isRef,fullRef,expand,prof,profOf,catEntry,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,savePlayer,saveField,saveMarker,\n release:player=>releasePlayer(player?.id),slimCatalog,freeBehaviours,freePacks,\n attachBehaviour,\n clearCache(){cache=new WeakMap();cacheCount=0},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode,\n storeStats:()=>({playerSlots:PStore.size(),catalogSlots:CStore.size(),\n  playerIdx:playerIdx.size,catalogSlimmed,behavioursFreed,\n  bytes:PStore.bytes()+CStore.bytes()})};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM', 1]
for _i, _p in enumerate(MAIN_PATCHES):
    if _p is ENXUTA_PATCHES_L1[0]:
        MAIN_PATCHES[_i] = _HELPER16_PATCH
ENXUTA_PATCHES_L1[0] = _HELPER16_PATCH
# idempotencia: L3 maybeRetier aceita a forma pos-L4 (freePacks) como old
ENXUTA_PATCHES_L3[1][0].append(
    'return __wlfX.freePacks(this),__wlfX.maybeRetier(this.state,this.placeholder),H9n(),!0}static saveAfterStep')
ENXUTA_PATCHES_L4 = [[['function dya(e){const a=md().abilityProfiles;if(!(a?.version!==1||!a.players||Array.isArray(a.players)))return Object.prototype.hasOwnProperty.call(a.players,e)?a.players[e]:void 0}'], 'function dya(e){const a=md().abilityProfiles;if(!(a?.version!==1||!a.players||Array.isArray(a.players)))return __wlfX.catEntry(e,Object.prototype.hasOwnProperty.call(a.players,e)?a.players[e]:void 0)}', 1], [['i=f=>f.careerHistory?.length?{...f,careerHistory:QJe(f.careerHistory)}:f,s=(f,h)=>f==="careerHistory"&&Array.isArray(h)&&h.length?QJe(h):h'], 'i=f=>__wlfX.savePlayer(f,f.careerHistory?.length?QJe(f.careerHistory):void 0),s=(f,h)=>__wlfX.saveField(f,h,QJe)', 1], [['function J_n(e,a,t){if(!a)return;if(!hEa(a))return a;if(!t||!Object.prototype.hasOwnProperty.call(t.players,e))return __wlfX.fullRef(a);const o=t.players[e]?.abilityProfile;if(!o||o.version!==2||o.source!=="wlf")return __wlfX.fullRef(a);'], 'function J_n(e,a,t){if(!a)return;if(!hEa(a))return a;if(!t||!Object.prototype.hasOwnProperty.call(t.players,e))return __wlfX.fullRef(a);const o=t.players[e]?.abilityProfile;if(!o||o.version!==2||o.source!=="wlf")return __wlfX.fullRef(a);if(Number.isInteger(o.slot))return __wlfX.expand(e,a,!1);', 1], [['function mwe(e){const a=md().behaviours;if(a?.version!==1||!a.players||Array.isArray(a.players)||!Object.prototype.hasOwnProperty.call(a.players,e.id))return e;const t=$9o(a.players[e.id]);return t&&(e.behaviour=t),e}'], 'function mwe(e){const a=md().behaviours;if(a?.version===1&&a.players&&!Array.isArray(a.players)&&Object.prototype.hasOwnProperty.call(a.players,e.id)){const t=$9o(a.players[e.id]);if(t){e.behaviour=t;return e}}return __wlfX.attachBehaviour(e)}', 1], [['e.abilityProfile=n}function sYo'], '__wlfX.release(e),e.abilityProfile=n}function sYo', 1], [['return __wlfX.maybeRetier(this.state,this.placeholder),H9n(),!0}static saveAfterStep', 'return H9n(),!0}static saveAfterStep'], 'return __wlfX.freePacks(this),__wlfX.maybeRetier(this.state,this.placeholder),H9n(),!0}static saveAfterStep', 1]]
MAIN_PATCHES = MAIN_PATCHES + ENXUTA_PATCHES_L4


# ===== WLF v17 fechamento rapido L5 (ver docstring) =====
# idempotencia: L1 aceita helper v17/aRe v17 como old e volta a forma
# v16, L3 re-aplica region e a L5 reaplica v17 (net byte a byte)
ENXUTA_PATCHES_L1[0][0].append('/* WLF enxuta v17 (L5 fechamento rapido sobre v16): cache de expandidos em\n   duas geracoes sem wipe (clearCache de navegacao nao limpa; teto=rotacao), saveMarker\n   memoizado por slot, compactacao/store no load e no sweep com orcamento\n   fatiado (resto em fatias via setTimeout, atributo exato igual), breadcrumb\n   leve em localStorage (ultima tela/acao/dia/contadores + banner se a sessao\n   anterior fechou sem sair limpo). aRe/tla/setView/saveAfterStep sao patches\n   L5 fora do helper. Historico v16: store tipado onde o marcador v15 e caro + catalogo plain\n   liberado. Medido (V8): marcador delta v15 custa ~35 B/jogador incremental\n   (3,8 MB/107k) e ja e o minimo save-safe (ref:1/version/source/rating);\n   trocar por slot/shared economiza isso mas quebra save/GPa/versao ou exige\n   injecao em todo caminho de serializacao. O catalogo real do mod ja e\n   binario tipado (mobile-profiles.mjs, Proxy+bytes): duplicar os valores\n   fora da regiao num store novo + Map custa MAIS que o marcador. Por isso o\n   store tipado entra so onde ele ganha: (1) marcador caro (full:1 sem\n   catalogo/newgen ou delta com >=8 chaves) vira lanes tipadas + marcador\n   slim, com o save injetando o marcador v15 exato (delta ou full) no\n   savePreps; (2) catalogo abilityProfiles em objetos plain (sem binario)\n   vira lanes tipadas + entrada slim com slot, dya/fb materializam; (3)\n   catalogo behaviours plain e liberado apos anexar behaviour a todos\n   (nova carreira/aplicar mod recarregam, como o world.players da v13).\n   Float/fora de faixa nao entra no store: fica marcador v15. */\nconst __wlfX=(()=>{let cache=new WeakMap(),cachePrev=new WeakMap();const ids=new WeakMap();\nconst saveMemo=new Map();let deferredCount=0,pendingState=null,pendingTimer=0;\nlet catalogSlimTried=!1,behavioursTried=!1;\nfunction rotateCache(){if(!cacheCount)return;cachePrev=cache;cache=new WeakMap();cacheCount=0}\nlet tierMode="region",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nlet catalogSlimmed=!1,behavioursFreed=!1;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nconst intLane=v=>Number.isInteger(v)&&v>=1&&v<=100;\n/* ---- store tipado generico (lanes do desenho: 24+9+mascaras+rating/refAge) ---- */\nfunction makeStore(){let cap=1024,n=0;const free=[];\n let vals=new Uint8Array(cap*24),comps=new Uint8Array(cap*9),\n  maskV=new Uint32Array(cap),maskC=new Uint16Array(cap),\n  rating=new Uint8Array(cap),refAge=new Uint8Array(cap),refAgeHas=new Uint8Array(cap);\n function grow(){const c2=cap*2;\n  const nv=new Uint8Array(c2*24);nv.set(vals);vals=nv;\n  const nc=new Uint8Array(c2*9);nc.set(comps);comps=nc;\n  const nmv=new Uint32Array(c2);nmv.set(maskV);maskV=nmv;\n  const nmc=new Uint16Array(c2);nmc.set(maskC);maskC=nmc;\n  const nr=new Uint8Array(c2);nr.set(rating);rating=nr;\n  const na=new Uint8Array(c2);na.set(refAge);refAge=na;\n  const nah=new Uint8Array(c2);nah.set(refAgeHas);refAgeHas=nah;cap=c2}\n function eligible(p){if(!p||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n  if(!intLane(p.rating))return!1;\n  if(p.referenceAge!==void 0&&!(Number.isInteger(p.referenceAge)&&p.referenceAge>=0&&p.referenceAge<=255))return!1;\n  for(const k of Object.keys(p))\n   if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n  for(const k of Object.keys(p.values))if(!_y.includes(k)||!intLane(p.values[k]))return!1;\n  if(p.components)for(const k of Object.keys(p.components))\n   if(!XD.includes(k)||!intLane(p.components[k]))return!1;\n  return!0}\n function write(slot,p){maskV[slot]=0;maskC[slot]=0;\n  _y.forEach((k,j)=>{const v=p.values[k];\n   if(v!==void 0){vals[slot*24+j]=v;maskV[slot]|=1<<j}});\n  XD.forEach((k,j)=>{const v=p.components?.[k];\n   if(v!==void 0){comps[slot*9+j]=v;maskC[slot]|=1<<j}});\n  rating[slot]=p.rating;\n  refAgeHas[slot]=p.referenceAge!==void 0?1:0;\n  refAge[slot]=p.referenceAge??0}\n function alloc(p,slot){if(!eligible(p))return-1;\n  if(slot===void 0||slot<0){slot=free.length?free.pop():n++;\n   if(slot>=cap)grow()}\n  write(slot,p);return slot}\n function materialize(slot,ratingOverride,refAgeOverride){\n  if(slot===void 0||slot<0||slot>=n)return;\n  const values={};_y.forEach((k,j)=>{if(maskV[slot]>>j&1)values[k]=vals[slot*24+j]});\n  const c={version:2,source:"wlf",\n   rating:ratingOverride!==void 0?ratingOverride:rating[slot],values};\n  if(maskC[slot]){const components={};\n   XD.forEach((k,j)=>{if(maskC[slot]>>j&1)components[k]=comps[slot*9+j]});\n   c.components=components}\n  const ra=refAgeOverride!==void 0?refAgeOverride:\n   refAgeHas[slot]?refAge[slot]:void 0;\n  if(ra!==void 0)c.referenceAge=ra;\n  return c}\n return{eligible,alloc,materialize,\n  release(slot){if(slot>=0&&slot<n)free.push(slot)},\n  reset(){n=0;free.length=0},\n  size:()=>n,bytes:()=>vals.byteLength+comps.byteLength+maskV.byteLength+\n   maskC.byteLength+rating.byteLength+refAge.byteLength+refAgeHas.byteLength}}\nconst PStore=makeStore(),CStore=makeStore();\nconst playerIdx=new Map();\nfunction releasePlayer(id){const s=playerIdx.get(id);\n if(s!==void 0){playerIdx.delete(id);saveMemo.delete(s);PStore.release(s)}}\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction catSlot(id){try{const e=md().abilityProfiles?.players?.[id];\n  const s=e?.abilityProfile?.slot;\n  return Number.isInteger(s)?s:void 0}catch{return}}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p)||cachePrev.get(p);if(hit)return hit}\n let full;\n if(Number.isInteger(p.slot))full=CStore.materialize(p.slot,p.rating);\n if(!full&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&playerIdx.has(id))\n  full=PStore.materialize(playerIdx.get(id),p.rating,p.referenceAge);\n if(!full&&catalogSlimmed){const s=catSlot(id);\n  if(s!==void 0){const base=CStore.materialize(s);\n   if(base){const values={...base.values,...p.values};\n    for(const k of p.dropV||[])delete values[k];\n    const components={...base.components,...p.components};\n    for(const k of p.dropC||[])delete components[k];\n    full={version:2,source:"wlf",rating:p.rating,values};\n    if(Object.keys(components).length)full.components=components;\n    if(p.referenceAge!==void 0)full.referenceAge=p.referenceAge}}}\n if(!full){try{full=J_n(id,p,md().abilityProfiles)}catch{}}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192)rotateCache(),cacheCount=1;\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n if(Number.isInteger(p.slot))return CStore.materialize(p.slot,p.rating);\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction catEntry(id,entry){const s=entry?.abilityProfile?.slot;\n if(!Number.isInteger(s))return entry;\n const full=CStore.materialize(s,entry.abilityProfile.rating);\n return full?{...entry,abilityProfile:full}:entry}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction markerFor(player,p,cat){const marker={ref:1,version:2,source:"wlf",\n  rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n return marker}\nfunction storeExpensive(player,p,marker){\n const keys=Object.keys(marker.values||{}).length+\n  Object.keys(marker.components||{}).length;\n if(marker.full!==1&&keys<8)return null;\n if(!PStore.eligible(p))return null;\n const slot=PStore.alloc(p,playerIdx.get(player.id));\n if(slot<0)return null;\n saveMemo.delete(slot);\n const slim={ref:1,version:2,source:"wlf",rating:p.rating};\n if(p.referenceAge!==void 0)slim.referenceAge=p.referenceAge;\n if(!sameProfile(PStore.materialize(slot),p)){\n  if(!playerIdx.has(player.id))PStore.release(slot);return null}\n playerIdx.set(player.id,slot);\n return slim}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker=markerFor(player,p,cat);\n const slim=storeExpensive(player,p,marker);\n if(slim){ids.set(slim,player.id);player.abilityProfile=slim;return!0}\n releasePlayer(player.id);\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n releasePlayer(player.id);\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction saveMarker(id){const slot=playerIdx.get(id);\n if(slot===void 0)return;\n let m=saveMemo.get(slot);\n if(!m){const p=PStore.materialize(slot);if(!p)return;\n  let cat;try{cat=dya(id)?.abilityProfile}catch{}\n  if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n  m=markerFor({id},p,cat);saveMemo.set(slot,m)}\n return{...m,...m.values?{values:{...m.values}}:{},\n  ...m.components?{components:{...m.components}}:{},\n  ...m.dropV?{dropV:[...m.dropV]}:{},...m.dropC?{dropC:[...m.dropC]}:{}}}\nfunction isStoredMarker(p){return isRef(p)&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&\n ids.get(p)!==void 0&&playerIdx.has(ids.get(p))}\nfunction savePlayer(f,careerHistory){\n if(isStoredMarker(f.abilityProfile)){\n  const m=saveMarker(f.id);\n  if(m)return{...f,abilityProfile:m,\n   ...(careerHistory!==void 0?{careerHistory}:{})}}\n return careerHistory!==void 0?{...f,careerHistory}:f}\nfunction saveField(k,h,qje){\n if(k==="careerHistory"&&Array.isArray(h)&&h.length)return qje(h);\n if(k==="abilityProfile"&&isStoredMarker(h)){\n  const m=saveMarker(ids.get(h));if(m)return m}\n return h}\nfunction plainPlayers(obj){try{\n  if(!obj||typeof obj!=="object"||Array.isArray(obj))return!1;\n  let first;for(const k in obj){first=k;break}\n  if(first===void 0)return!1;\n  const d=Object.getOwnPropertyDescriptor(obj,first);\n  return !!d&&typeof d.value==="object"&&d.value!==null}catch{return!1}}\nfunction slimCatalog(){if(catalogSlimmed||catalogSlimTried||!gate())return 0;\n let cat;try{cat=md().abilityProfiles}catch{return 0}\n if(!cat||cat.version!==1)return 0;\n if(!plainPlayers(cat.players)){catalogSlimTried=!0;return 0}\n try{const sample=Object.keys(cat.players)[0];\n  if(typeof scores==="function"&&scores(cat,sample)){catalogSlimTried=!0;return 0}}catch{}\n try{LFo()}catch{}\n let slimmed=0;\n for(const[id,entry]of Object.entries(cat.players)){\n  const p=entry?.abilityProfile;\n  if(!p||Number.isInteger(p.slot))continue;\n  const slot=CStore.alloc(p);\n  if(slot<0)continue;\n  entry.abilityProfile={ref:1,version:2,source:"wlf",rating:p.rating,slot};\n  slimmed++}\n if(slimmed){catalogSlimmed=!0;globalThis.__wlfWorldFreed=1}\n return slimmed}\nlet behStore=null;\nfunction freeBehaviours(){if(behavioursFreed||behavioursTried||!gate())return 0;\n let beh;try{beh=md().behaviours}catch{return 0}\n if(!beh||beh.version!==1)return 0;\n if(!plainPlayers(beh.players)){behavioursTried=!0;return 0}\n const ids=Object.keys(beh.players).sort();\n const lanes=new Int16Array(ids.length*4),mask=new Uint8Array(ids.length);\n const KEYS=["shot","takeOn","longPass","cross"];\n ids.forEach((id,i)=>{let b;try{b=$9o(beh.players[id])}catch{}\n  if(!b)return;\n  KEYS.forEach((k,j)=>{if(b[k]!==void 0){\n   lanes[i*4+j]=Math.round(b[k]*1e3);mask[i]|=1<<j}})});\n behStore={ids,lanes,mask};\n beh.players={};behavioursFreed=!0;globalThis.__wlfWorldFreed=1;\n return ids.length}\nfunction attachBehaviour(player){if(!behStore||player.behaviour)return player;\n const{ids,lanes,mask}=behStore;\n let lo=0,hi=ids.length-1;\n while(lo<=hi){const mid=(lo+hi)>>1;\n  if(ids[mid]===player.id){\n   if(mask[mid]){const b={},KEYS=["shot","takeOn","longPass","cross"];\n    KEYS.forEach((k,j)=>{if(mask[mid]>>j&1)b[k]=lanes[mid*4+j]/1e3});\n    player.behaviour=b}\n   return player}\n  if(ids[mid]<player.id)lo=mid+1;else hi=mid-1}\n return player}\nfunction freePacks(store){try{\n  const seen=new Set();\n  const clear=(obj,key)=>{try{const t=obj?.[key];\n    if(t&&typeof t==="object"&&!seen.has(t)){seen.add(t);\n     if(plainPlayers(t.players))t.players={}}}catch{}};\n  const worlds=[];\n  try{worlds.push(store?.activeMods?.().merged?.world)}catch{}\n  for(const p of store?.modPacks||[])worlds.push(p?.world,p);\n  worlds.push(store?.ownWorldFiles);\n  let cat;try{cat=md().abilityProfiles}catch{}\n  for(const w of worlds){if(!w||typeof w!=="object")continue;\n   clear(w,"behaviours");\n   if(catalogSlimmed&&w.abilityProfiles&&w.abilityProfiles!==cat)\n    clear(w,"abilityProfiles")}\n }catch{}}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweep(state,budget=12000){if(!state?.teams||!state?.playersMap||!gate())return null;\n let left=budget,deferred=0;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,deferred:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(isRef(player.abilityProfile)){const mk=player.abilityProfile;\n   const kk=Object.keys(mk.values||{}).length+Object.keys(mk.components||{}).length;\n   if((mk.full===1||kk>=8)&&!playerIdx.has(player.id)){\n    if(left>0){left--;const full=expand(player.id,mk,!1);\n     if(full){const slim=storeExpensive(player,full,mk);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}}}\n    else deferred++}}\n  else if(player.abilityProfile){\n   if(left>0){left--;if(compact(player))st.compacted++}else deferred++}\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n st.deferred=deferred;deferredCount=deferred;\n if(!deferred){st.catalogSlimmed=slimCatalog();st.behavioursFreed=freeBehaviours()}\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n if(deferred)scheduleDeferred(state);\n return st}\nfunction loadPlayers(state,catalogFn){\n playerIdx.clear();PStore.reset();saveMemo.clear();\n cache=new WeakMap();cachePrev=new WeakMap();cacheCount=0;\n let left=12000,deferred=0;\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,load:!0,deferred:0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){\n    const marker=player.abilityProfile;\n    const keys=Object.keys(marker.values||{}).length+\n     Object.keys(marker.components||{}).length;\n    if(marker.full===1||keys>=8){\n     if(left<=0){deferred++;st.markers++;return}\n     left--;\n     const full=expand(player.id,marker,!1);\n     if(full){const slim=storeExpensive(player,full,marker);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}}}\n    st.markers++;return}\n   let full;\n   if(catalogSlimmed)full=expand(player.id,player.abilityProfile,!1);\n   else{try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n    if(!full)full=fullRef(player.abilityProfile)}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&left>0){left--;\n   if(compact(player))st.compacted++;else if(player.abilityProfile)st.keptFull++}\n  else if(mobile&&country&&!inTier&&!keep.has(player.id)&&\n   player.abilityProfile&&!isRef(player.abilityProfile)){deferred++;st.keptFull++}\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile)){st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n st.deferred=deferred;deferredCount=deferred;\n if(mobile&&country){if(!deferred){st.catalogSlimmed=slimCatalog();\n   st.behavioursFreed=freeBehaviours()}\n  lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n  if(deferred)scheduleDeferred(state)}\n crumbEvent(state,"load");\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\n\nfunction scheduleDeferred(state){pendingState=state;\n if(pendingTimer||typeof setTimeout!=="function")return;\n pendingTimer=setTimeout(()=>{pendingTimer=0;\n  if(pendingState&&deferredCount>0)sweep(pendingState,8000)},400)}\n/* ---- breadcrumb leve L5: localStorage, so eventos, try/catch em tudo ---- */\nconst CRUMB_KEY="wlf:crumb:v1";let crumb=null,crumbEvicts=0;\nfunction crumbSave(){try{if(!crumb)return;let t=JSON.stringify(crumb);\n if(t.length>1000)t=JSON.stringify({...crumb,ring:[]});\n localStorage.setItem(CRUMB_KEY,t)}catch{}}\nfunction crumbSnap(state,act){const st=lastStats||{};\n return{view:state?.currentView||crumb?.last?.view||"?",act,\n  date:state?.calendarDate||crumb?.last?.date||null,\n  season:state?.seasonYear??crumb?.last?.season??null,ts:Date.now(),\n  markers:st.markers??null,stored:playerIdx.size,cache:cacheCount,\n  deferred:deferredCount,evicts:crumbEvicts,\n  imgs:typeof document!=="undefined"?document.images?.length??null:null}}\nfunction crumbEvent(state,act){try{if(!crumb)return;\n  crumb.last=crumbSnap(state,act);crumb.clean=!1;\n  crumb.ring=[...(crumb.ring||[]),{view:crumb.last.view,act,\n   date:crumb.last.date,ts:crumb.last.ts}].slice(-8);\n  crumbSave()}catch{}}\nfunction crumbBanner(prev){try{\n  if(typeof document==="undefined"||!document.body)return;\n  if(document.getElementById("wlf-crumb"))return;\n  const d=document.createElement("div");d.id="wlf-crumb";\n  d.style.cssText="position:fixed;left:8px;right:8px;bottom:8px;z-index:99999;"+\n   "background:#1c1c22;color:#fff;border:1px solid #555;border-radius:10px;"+\n   "padding:10px 12px;font:13px system-ui,sans-serif";\n  const l=prev.last||{};\n  d.textContent=`Fechou sem sair limpo: tela ${l.view||"?"}, dia ${l.date||"?"} `+\n   `temporada ${l.season??"?"}, ação ${l.act||"?"}, ${l.markers??"?"} marcadores, `+\n   `${l.cache??"?"} expandidos em cache, ${l.deferred??0} compactações pendentes, `+\n   `boot nº ${prev.boots}. `;\n  const b=document.createElement("button");b.textContent="OK";\n  b.onclick=()=>{try{crumb.ack=prev.boots;crumbSave()}catch{}d.remove()};\n  d.append(b);document.body.append(d)}catch{}}\nfunction crumbInit(){try{\n  if(typeof localStorage==="undefined")return;\n  let prev=null;try{prev=JSON.parse(localStorage.getItem(CRUMB_KEY)||"null")}catch{}\n  const crashed=prev&&prev.clean===!1&&prev.boots>=1&&prev.ack!==prev.boots;\n  crumb={boots:(prev?.boots||0)+1,clean:!1,last:prev?.last||null,\n   ring:prev?.ring||[],ack:prev?.ack||0};\n  crumbSave();\n  if(typeof addEventListener==="function"){\n   addEventListener("pagehide",()=>{try{crumb.clean=!0;crumbSave()}catch{}});\n   addEventListener("visibilitychange",()=>{try{\n     if(document.visibilityState==="hidden"){crumb.clean=!0;crumbSave()}\n     else{crumb.clean=!1;crumbSave()}}catch{}});\n   addEventListener("wlf:save",e=>crumbEvent(null,"save:"+(e?.detail?.phase||"?")))}\n  if(crashed&&typeof setTimeout==="function"){\n   setTimeout(()=>crumbBanner(prev),1500);\n   setTimeout(()=>crumbBanner(prev),5000)}\n }catch{}}\ncrumbInit();\nconst api={isRef,fullRef,expand,prof,profOf,catEntry,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,savePlayer,saveField,saveMarker,\n release:player=>releasePlayer(player?.id),slimCatalog,freeBehaviours,freePacks,\n attachBehaviour,\n clearCache(){/* L5: evict de navegacao nao limpa; teto e a rotacao */},\n crumbView:(view,state)=>crumbEvent(state,"view:"+view),\n crumbDay:state=>crumbEvent(state,"dia"),\n crumbEvict:()=>{crumbEvicts++},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode,\n storeStats:()=>({playerSlots:PStore.size(),catalogSlots:CStore.size(),\n  playerIdx:playerIdx.size,catalogSlimmed,behavioursFreed,cacheCount,deferredCount,\n  bytes:PStore.bytes()+CStore.bytes()})};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM')
ENXUTA_PATCHES_L1[2][0].append('function aRe(e){if(!e.abilityProfile)return;const __p=__wlfX.prof(e);if(__p!==e.abilityProfile)e=Dwe({...e,abilityProfile:__p},e);')
MAIN_PATCHES[34][0].append('bT()&&(Jk=null),JYo(),tla=new WeakMap,__wlfX.crumbEvict(),TBo(),__wlfX.clearCache(),Fte(),gte(),Mge(),Bge(!1),WQo(),F2n(),xna(),V0e(),this.tableCache.clear()')
ENXUTA_PATCHES_L5 = [[['/* WLF enxuta v16: store tipado onde o marcador v15 e caro + catalogo plain\n   liberado. Medido (V8): marcador delta v15 custa ~35 B/jogador incremental\n   (3,8 MB/107k) e ja e o minimo save-safe (ref:1/version/source/rating);\n   trocar por slot/shared economiza isso mas quebra save/GPa/versao ou exige\n   injecao em todo caminho de serializacao. O catalogo real do mod ja e\n   binario tipado (mobile-profiles.mjs, Proxy+bytes): duplicar os valores\n   fora da regiao num store novo + Map custa MAIS que o marcador. Por isso o\n   store tipado entra so onde ele ganha: (1) marcador caro (full:1 sem\n   catalogo/newgen ou delta com >=8 chaves) vira lanes tipadas + marcador\n   slim, com o save injetando o marcador v15 exato (delta ou full) no\n   savePreps; (2) catalogo abilityProfiles em objetos plain (sem binario)\n   vira lanes tipadas + entrada slim com slot, dya/fb materializam; (3)\n   catalogo behaviours plain e liberado apos anexar behaviour a todos\n   (nova carreira/aplicar mod recarregam, como o world.players da v13).\n   Float/fora de faixa nao entra no store: fica marcador v15. */\nconst __wlfX=(()=>{let cache=new WeakMap();const ids=new WeakMap();\nlet tierMode="region",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nlet catalogSlimmed=!1,behavioursFreed=!1;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nconst intLane=v=>Number.isInteger(v)&&v>=1&&v<=100;\n/* ---- store tipado generico (lanes do desenho: 24+9+mascaras+rating/refAge) ---- */\nfunction makeStore(){let cap=1024,n=0;const free=[];\n let vals=new Uint8Array(cap*24),comps=new Uint8Array(cap*9),\n  maskV=new Uint32Array(cap),maskC=new Uint16Array(cap),\n  rating=new Uint8Array(cap),refAge=new Uint8Array(cap),refAgeHas=new Uint8Array(cap);\n function grow(){const c2=cap*2;\n  const nv=new Uint8Array(c2*24);nv.set(vals);vals=nv;\n  const nc=new Uint8Array(c2*9);nc.set(comps);comps=nc;\n  const nmv=new Uint32Array(c2);nmv.set(maskV);maskV=nmv;\n  const nmc=new Uint16Array(c2);nmc.set(maskC);maskC=nmc;\n  const nr=new Uint8Array(c2);nr.set(rating);rating=nr;\n  const na=new Uint8Array(c2);na.set(refAge);refAge=na;\n  const nah=new Uint8Array(c2);nah.set(refAgeHas);refAgeHas=nah;cap=c2}\n function eligible(p){if(!p||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n  if(!intLane(p.rating))return!1;\n  if(p.referenceAge!==void 0&&!(Number.isInteger(p.referenceAge)&&p.referenceAge>=0&&p.referenceAge<=255))return!1;\n  for(const k of Object.keys(p))\n   if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n  for(const k of Object.keys(p.values))if(!_y.includes(k)||!intLane(p.values[k]))return!1;\n  if(p.components)for(const k of Object.keys(p.components))\n   if(!XD.includes(k)||!intLane(p.components[k]))return!1;\n  return!0}\n function write(slot,p){maskV[slot]=0;maskC[slot]=0;\n  _y.forEach((k,j)=>{const v=p.values[k];\n   if(v!==void 0){vals[slot*24+j]=v;maskV[slot]|=1<<j}});\n  XD.forEach((k,j)=>{const v=p.components?.[k];\n   if(v!==void 0){comps[slot*9+j]=v;maskC[slot]|=1<<j}});\n  rating[slot]=p.rating;\n  refAgeHas[slot]=p.referenceAge!==void 0?1:0;\n  refAge[slot]=p.referenceAge??0}\n function alloc(p,slot){if(!eligible(p))return-1;\n  if(slot===void 0||slot<0){slot=free.length?free.pop():n++;\n   if(slot>=cap)grow()}\n  write(slot,p);return slot}\n function materialize(slot,ratingOverride,refAgeOverride){\n  if(slot===void 0||slot<0||slot>=n)return;\n  const values={};_y.forEach((k,j)=>{if(maskV[slot]>>j&1)values[k]=vals[slot*24+j]});\n  const c={version:2,source:"wlf",\n   rating:ratingOverride!==void 0?ratingOverride:rating[slot],values};\n  if(maskC[slot]){const components={};\n   XD.forEach((k,j)=>{if(maskC[slot]>>j&1)components[k]=comps[slot*9+j]});\n   c.components=components}\n  const ra=refAgeOverride!==void 0?refAgeOverride:\n   refAgeHas[slot]?refAge[slot]:void 0;\n  if(ra!==void 0)c.referenceAge=ra;\n  return c}\n return{eligible,alloc,materialize,\n  release(slot){if(slot>=0&&slot<n)free.push(slot)},\n  reset(){n=0;free.length=0},\n  size:()=>n,bytes:()=>vals.byteLength+comps.byteLength+maskV.byteLength+\n   maskC.byteLength+rating.byteLength+refAge.byteLength+refAgeHas.byteLength}}\nconst PStore=makeStore(),CStore=makeStore();\nconst playerIdx=new Map();\nfunction releasePlayer(id){const s=playerIdx.get(id);\n if(s!==void 0){playerIdx.delete(id);PStore.release(s)}}\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction catSlot(id){try{const e=md().abilityProfiles?.players?.[id];\n  const s=e?.abilityProfile?.slot;\n  return Number.isInteger(s)?s:void 0}catch{return}}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p);if(hit)return hit}\n let full;\n if(Number.isInteger(p.slot))full=CStore.materialize(p.slot,p.rating);\n if(!full&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&playerIdx.has(id))\n  full=PStore.materialize(playerIdx.get(id),p.rating,p.referenceAge);\n if(!full&&catalogSlimmed){const s=catSlot(id);\n  if(s!==void 0){const base=CStore.materialize(s);\n   if(base){const values={...base.values,...p.values};\n    for(const k of p.dropV||[])delete values[k];\n    const components={...base.components,...p.components};\n    for(const k of p.dropC||[])delete components[k];\n    full={version:2,source:"wlf",rating:p.rating,values};\n    if(Object.keys(components).length)full.components=components;\n    if(p.referenceAge!==void 0)full.referenceAge=p.referenceAge}}}\n if(!full){try{full=J_n(id,p,md().abilityProfiles)}catch{}}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192){cache=new WeakMap();cacheCount=0}\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n if(Number.isInteger(p.slot))return CStore.materialize(p.slot,p.rating);\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction catEntry(id,entry){const s=entry?.abilityProfile?.slot;\n if(!Number.isInteger(s))return entry;\n const full=CStore.materialize(s,entry.abilityProfile.rating);\n return full?{...entry,abilityProfile:full}:entry}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction markerFor(player,p,cat){const marker={ref:1,version:2,source:"wlf",\n  rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n return marker}\nfunction storeExpensive(player,p,marker){\n const keys=Object.keys(marker.values||{}).length+\n  Object.keys(marker.components||{}).length;\n if(marker.full!==1&&keys<8)return null;\n if(!PStore.eligible(p))return null;\n const slot=PStore.alloc(p,playerIdx.get(player.id));\n if(slot<0)return null;\n const slim={ref:1,version:2,source:"wlf",rating:p.rating};\n if(p.referenceAge!==void 0)slim.referenceAge=p.referenceAge;\n if(!sameProfile(PStore.materialize(slot),p)){\n  if(!playerIdx.has(player.id))PStore.release(slot);return null}\n playerIdx.set(player.id,slot);\n return slim}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker=markerFor(player,p,cat);\n const slim=storeExpensive(player,p,marker);\n if(slim){ids.set(slim,player.id);player.abilityProfile=slim;return!0}\n releasePlayer(player.id);\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n releasePlayer(player.id);\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction saveMarker(id){const slot=playerIdx.get(id);\n if(slot===void 0)return;\n const p=PStore.materialize(slot);if(!p)return;\n let cat;try{cat=dya(id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n return markerFor({id},p,cat)}\nfunction isStoredMarker(p){return isRef(p)&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&\n ids.get(p)!==void 0&&playerIdx.has(ids.get(p))}\nfunction savePlayer(f,careerHistory){\n if(isStoredMarker(f.abilityProfile)){\n  const m=saveMarker(f.id);\n  if(m)return{...f,abilityProfile:m,\n   ...(careerHistory!==void 0?{careerHistory}:{})}}\n return careerHistory!==void 0?{...f,careerHistory}:f}\nfunction saveField(k,h,qje){\n if(k==="careerHistory"&&Array.isArray(h)&&h.length)return qje(h);\n if(k==="abilityProfile"&&isStoredMarker(h)){\n  const m=saveMarker(ids.get(h));if(m)return m}\n return h}\nfunction plainPlayers(obj){try{\n  if(!obj||typeof obj!=="object"||Array.isArray(obj))return!1;\n  const keys=Object.keys(obj);if(!keys.length)return!1;\n  const d=Object.getOwnPropertyDescriptor(obj,keys[0]);\n  return !!d&&typeof d.value==="object"&&d.value!==null}catch{return!1}}\nfunction slimCatalog(){if(catalogSlimmed||!gate())return 0;\n let cat;try{cat=md().abilityProfiles}catch{return 0}\n if(!cat||cat.version!==1||!plainPlayers(cat.players))return 0;\n try{const sample=Object.keys(cat.players)[0];\n  if(typeof scores==="function"&&scores(cat,sample))return 0}catch{}\n try{LFo()}catch{}\n let slimmed=0;\n for(const[id,entry]of Object.entries(cat.players)){\n  const p=entry?.abilityProfile;\n  if(!p||Number.isInteger(p.slot))continue;\n  const slot=CStore.alloc(p);\n  if(slot<0)continue;\n  entry.abilityProfile={ref:1,version:2,source:"wlf",rating:p.rating,slot};\n  slimmed++}\n if(slimmed){catalogSlimmed=!0;globalThis.__wlfWorldFreed=1}\n return slimmed}\nlet behStore=null;\nfunction freeBehaviours(){if(behavioursFreed||!gate())return 0;\n let beh;try{beh=md().behaviours}catch{return 0}\n if(!beh||beh.version!==1||!plainPlayers(beh.players))return 0;\n const ids=Object.keys(beh.players).sort();\n const lanes=new Int16Array(ids.length*4),mask=new Uint8Array(ids.length);\n const KEYS=["shot","takeOn","longPass","cross"];\n ids.forEach((id,i)=>{let b;try{b=$9o(beh.players[id])}catch{}\n  if(!b)return;\n  KEYS.forEach((k,j)=>{if(b[k]!==void 0){\n   lanes[i*4+j]=Math.round(b[k]*1e3);mask[i]|=1<<j}})});\n behStore={ids,lanes,mask};\n beh.players={};behavioursFreed=!0;globalThis.__wlfWorldFreed=1;\n return ids.length}\nfunction attachBehaviour(player){if(!behStore||player.behaviour)return player;\n const{ids,lanes,mask}=behStore;\n let lo=0,hi=ids.length-1;\n while(lo<=hi){const mid=(lo+hi)>>1;\n  if(ids[mid]===player.id){\n   if(mask[mid]){const b={},KEYS=["shot","takeOn","longPass","cross"];\n    KEYS.forEach((k,j)=>{if(mask[mid]>>j&1)b[k]=lanes[mid*4+j]/1e3});\n    player.behaviour=b}\n   return player}\n  if(ids[mid]<player.id)lo=mid+1;else hi=mid-1}\n return player}\nfunction freePacks(store){try{\n  const seen=new Set();\n  const clear=(obj,key)=>{try{const t=obj?.[key];\n    if(t&&typeof t==="object"&&!seen.has(t)){seen.add(t);\n     if(plainPlayers(t.players))t.players={}}}catch{}};\n  const worlds=[];\n  try{worlds.push(store?.activeMods?.().merged?.world)}catch{}\n  for(const p of store?.modPacks||[])worlds.push(p?.world,p);\n  worlds.push(store?.ownWorldFiles);\n  let cat;try{cat=md().abilityProfiles}catch{}\n  for(const w of worlds){if(!w||typeof w!=="object")continue;\n   clear(w,"behaviours");\n   if(catalogSlimmed&&w.abilityProfiles&&w.abilityProfiles!==cat)\n    clear(w,"abilityProfiles")}\n }catch{}}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweep(state){if(!state?.teams||!state?.playersMap||!gate())return null;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(compact(player))st.compacted++;\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n st.catalogSlimmed=slimCatalog();st.behavioursFreed=freeBehaviours();\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n return st}\nfunction loadPlayers(state,catalogFn){\n playerIdx.clear();PStore.reset();cache=new WeakMap();cacheCount=0;\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,load:!0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){\n    const marker=player.abilityProfile;\n    const keys=Object.keys(marker.values||{}).length+\n     Object.keys(marker.components||{}).length;\n    if(marker.full===1||keys>=8){\n     const full=expand(player.id,marker,!1);\n     if(full){const slim=storeExpensive(player,full,marker);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}}}\n    st.markers++;return}\n   let full;\n   if(catalogSlimmed)full=expand(player.id,player.abilityProfile,!1);\n   else{try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n    if(!full)full=fullRef(player.abilityProfile)}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&compact(player))st.compacted++;\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile)){st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n if(mobile&&country){st.catalogSlimmed=slimCatalog();\n  st.behavioursFreed=freeBehaviours();\n  lastSweepAt=Date.now();lastCountry=country;lastStats=st}\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\nconst api={isRef,fullRef,expand,prof,profOf,catEntry,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,savePlayer,saveField,saveMarker,\n release:player=>releasePlayer(player?.id),slimCatalog,freeBehaviours,freePacks,\n attachBehaviour,\n clearCache(){cache=new WeakMap();cacheCount=0},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode,\n storeStats:()=>({playerSlots:PStore.size(),catalogSlots:CStore.size(),\n  playerIdx:playerIdx.size,catalogSlimmed,behavioursFreed,\n  bytes:PStore.bytes()+CStore.bytes()})};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM'], '/* WLF enxuta v17 (L5 fechamento rapido sobre v16): cache de expandidos em\n   duas geracoes sem wipe (clearCache de navegacao nao limpa; teto=rotacao), saveMarker\n   memoizado por slot, compactacao/store no load e no sweep com orcamento\n   fatiado (resto em fatias via setTimeout, atributo exato igual), breadcrumb\n   leve em localStorage (ultima tela/acao/dia/contadores + banner se a sessao\n   anterior fechou sem sair limpo). aRe/tla/setView/saveAfterStep sao patches\n   L5 fora do helper. Historico v16: store tipado onde o marcador v15 e caro + catalogo plain\n   liberado. Medido (V8): marcador delta v15 custa ~35 B/jogador incremental\n   (3,8 MB/107k) e ja e o minimo save-safe (ref:1/version/source/rating);\n   trocar por slot/shared economiza isso mas quebra save/GPa/versao ou exige\n   injecao em todo caminho de serializacao. O catalogo real do mod ja e\n   binario tipado (mobile-profiles.mjs, Proxy+bytes): duplicar os valores\n   fora da regiao num store novo + Map custa MAIS que o marcador. Por isso o\n   store tipado entra so onde ele ganha: (1) marcador caro (full:1 sem\n   catalogo/newgen ou delta com >=8 chaves) vira lanes tipadas + marcador\n   slim, com o save injetando o marcador v15 exato (delta ou full) no\n   savePreps; (2) catalogo abilityProfiles em objetos plain (sem binario)\n   vira lanes tipadas + entrada slim com slot, dya/fb materializam; (3)\n   catalogo behaviours plain e liberado apos anexar behaviour a todos\n   (nova carreira/aplicar mod recarregam, como o world.players da v13).\n   Float/fora de faixa nao entra no store: fica marcador v15. */\nconst __wlfX=(()=>{let cache=new WeakMap(),cachePrev=new WeakMap();const ids=new WeakMap();\nconst saveMemo=new Map();let deferredCount=0,pendingState=null,pendingTimer=0;\nlet catalogSlimTried=!1,behavioursTried=!1;\nfunction rotateCache(){if(!cacheCount)return;cachePrev=cache;cache=new WeakMap();cacheCount=0}\nlet tierMode="region",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nlet catalogSlimmed=!1,behavioursFreed=!1;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nconst intLane=v=>Number.isInteger(v)&&v>=1&&v<=100;\n/* ---- store tipado generico (lanes do desenho: 24+9+mascaras+rating/refAge) ---- */\nfunction makeStore(){let cap=1024,n=0;const free=[];\n let vals=new Uint8Array(cap*24),comps=new Uint8Array(cap*9),\n  maskV=new Uint32Array(cap),maskC=new Uint16Array(cap),\n  rating=new Uint8Array(cap),refAge=new Uint8Array(cap),refAgeHas=new Uint8Array(cap);\n function grow(){const c2=cap*2;\n  const nv=new Uint8Array(c2*24);nv.set(vals);vals=nv;\n  const nc=new Uint8Array(c2*9);nc.set(comps);comps=nc;\n  const nmv=new Uint32Array(c2);nmv.set(maskV);maskV=nmv;\n  const nmc=new Uint16Array(c2);nmc.set(maskC);maskC=nmc;\n  const nr=new Uint8Array(c2);nr.set(rating);rating=nr;\n  const na=new Uint8Array(c2);na.set(refAge);refAge=na;\n  const nah=new Uint8Array(c2);nah.set(refAgeHas);refAgeHas=nah;cap=c2}\n function eligible(p){if(!p||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n  if(!intLane(p.rating))return!1;\n  if(p.referenceAge!==void 0&&!(Number.isInteger(p.referenceAge)&&p.referenceAge>=0&&p.referenceAge<=255))return!1;\n  for(const k of Object.keys(p))\n   if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n  for(const k of Object.keys(p.values))if(!_y.includes(k)||!intLane(p.values[k]))return!1;\n  if(p.components)for(const k of Object.keys(p.components))\n   if(!XD.includes(k)||!intLane(p.components[k]))return!1;\n  return!0}\n function write(slot,p){maskV[slot]=0;maskC[slot]=0;\n  _y.forEach((k,j)=>{const v=p.values[k];\n   if(v!==void 0){vals[slot*24+j]=v;maskV[slot]|=1<<j}});\n  XD.forEach((k,j)=>{const v=p.components?.[k];\n   if(v!==void 0){comps[slot*9+j]=v;maskC[slot]|=1<<j}});\n  rating[slot]=p.rating;\n  refAgeHas[slot]=p.referenceAge!==void 0?1:0;\n  refAge[slot]=p.referenceAge??0}\n function alloc(p,slot){if(!eligible(p))return-1;\n  if(slot===void 0||slot<0){slot=free.length?free.pop():n++;\n   if(slot>=cap)grow()}\n  write(slot,p);return slot}\n function materialize(slot,ratingOverride,refAgeOverride){\n  if(slot===void 0||slot<0||slot>=n)return;\n  const values={};_y.forEach((k,j)=>{if(maskV[slot]>>j&1)values[k]=vals[slot*24+j]});\n  const c={version:2,source:"wlf",\n   rating:ratingOverride!==void 0?ratingOverride:rating[slot],values};\n  if(maskC[slot]){const components={};\n   XD.forEach((k,j)=>{if(maskC[slot]>>j&1)components[k]=comps[slot*9+j]});\n   c.components=components}\n  const ra=refAgeOverride!==void 0?refAgeOverride:\n   refAgeHas[slot]?refAge[slot]:void 0;\n  if(ra!==void 0)c.referenceAge=ra;\n  return c}\n return{eligible,alloc,materialize,\n  release(slot){if(slot>=0&&slot<n)free.push(slot)},\n  reset(){n=0;free.length=0},\n  size:()=>n,bytes:()=>vals.byteLength+comps.byteLength+maskV.byteLength+\n   maskC.byteLength+rating.byteLength+refAge.byteLength+refAgeHas.byteLength}}\nconst PStore=makeStore(),CStore=makeStore();\nconst playerIdx=new Map();\nfunction releasePlayer(id){const s=playerIdx.get(id);\n if(s!==void 0){playerIdx.delete(id);saveMemo.delete(s);PStore.release(s)}}\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction catSlot(id){try{const e=md().abilityProfiles?.players?.[id];\n  const s=e?.abilityProfile?.slot;\n  return Number.isInteger(s)?s:void 0}catch{return}}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p)||cachePrev.get(p);if(hit)return hit}\n let full;\n if(Number.isInteger(p.slot))full=CStore.materialize(p.slot,p.rating);\n if(!full&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&playerIdx.has(id))\n  full=PStore.materialize(playerIdx.get(id),p.rating,p.referenceAge);\n if(!full&&catalogSlimmed){const s=catSlot(id);\n  if(s!==void 0){const base=CStore.materialize(s);\n   if(base){const values={...base.values,...p.values};\n    for(const k of p.dropV||[])delete values[k];\n    const components={...base.components,...p.components};\n    for(const k of p.dropC||[])delete components[k];\n    full={version:2,source:"wlf",rating:p.rating,values};\n    if(Object.keys(components).length)full.components=components;\n    if(p.referenceAge!==void 0)full.referenceAge=p.referenceAge}}}\n if(!full){try{full=J_n(id,p,md().abilityProfiles)}catch{}}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192)rotateCache(),cacheCount=1;\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n if(Number.isInteger(p.slot))return CStore.materialize(p.slot,p.rating);\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction catEntry(id,entry){const s=entry?.abilityProfile?.slot;\n if(!Number.isInteger(s))return entry;\n const full=CStore.materialize(s,entry.abilityProfile.rating);\n return full?{...entry,abilityProfile:full}:entry}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction markerFor(player,p,cat){const marker={ref:1,version:2,source:"wlf",\n  rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n return marker}\nfunction storeExpensive(player,p,marker){\n const keys=Object.keys(marker.values||{}).length+\n  Object.keys(marker.components||{}).length;\n if(marker.full!==1&&keys<8)return null;\n if(!PStore.eligible(p))return null;\n const slot=PStore.alloc(p,playerIdx.get(player.id));\n if(slot<0)return null;\n saveMemo.delete(slot);\n const slim={ref:1,version:2,source:"wlf",rating:p.rating};\n if(p.referenceAge!==void 0)slim.referenceAge=p.referenceAge;\n if(!sameProfile(PStore.materialize(slot),p)){\n  if(!playerIdx.has(player.id))PStore.release(slot);return null}\n playerIdx.set(player.id,slot);\n return slim}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker=markerFor(player,p,cat);\n const slim=storeExpensive(player,p,marker);\n if(slim){ids.set(slim,player.id);player.abilityProfile=slim;return!0}\n releasePlayer(player.id);\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n releasePlayer(player.id);\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction saveMarker(id){const slot=playerIdx.get(id);\n if(slot===void 0)return;\n let m=saveMemo.get(slot);\n if(!m){const p=PStore.materialize(slot);if(!p)return;\n  let cat;try{cat=dya(id)?.abilityProfile}catch{}\n  if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n  m=markerFor({id},p,cat);saveMemo.set(slot,m)}\n return{...m,...m.values?{values:{...m.values}}:{},\n  ...m.components?{components:{...m.components}}:{},\n  ...m.dropV?{dropV:[...m.dropV]}:{},...m.dropC?{dropC:[...m.dropC]}:{}}}\nfunction isStoredMarker(p){return isRef(p)&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&\n ids.get(p)!==void 0&&playerIdx.has(ids.get(p))}\nfunction savePlayer(f,careerHistory){\n if(isStoredMarker(f.abilityProfile)){\n  const m=saveMarker(f.id);\n  if(m)return{...f,abilityProfile:m,\n   ...(careerHistory!==void 0?{careerHistory}:{})}}\n return careerHistory!==void 0?{...f,careerHistory}:f}\nfunction saveField(k,h,qje){\n if(k==="careerHistory"&&Array.isArray(h)&&h.length)return qje(h);\n if(k==="abilityProfile"&&isStoredMarker(h)){\n  const m=saveMarker(ids.get(h));if(m)return m}\n return h}\nfunction plainPlayers(obj){try{\n  if(!obj||typeof obj!=="object"||Array.isArray(obj))return!1;\n  let first;for(const k in obj){first=k;break}\n  if(first===void 0)return!1;\n  const d=Object.getOwnPropertyDescriptor(obj,first);\n  return !!d&&typeof d.value==="object"&&d.value!==null}catch{return!1}}\nfunction slimCatalog(){if(catalogSlimmed||catalogSlimTried||!gate())return 0;\n let cat;try{cat=md().abilityProfiles}catch{return 0}\n if(!cat||cat.version!==1)return 0;\n if(!plainPlayers(cat.players)){catalogSlimTried=!0;return 0}\n try{const sample=Object.keys(cat.players)[0];\n  if(typeof scores==="function"&&scores(cat,sample)){catalogSlimTried=!0;return 0}}catch{}\n try{LFo()}catch{}\n let slimmed=0;\n for(const[id,entry]of Object.entries(cat.players)){\n  const p=entry?.abilityProfile;\n  if(!p||Number.isInteger(p.slot))continue;\n  const slot=CStore.alloc(p);\n  if(slot<0)continue;\n  entry.abilityProfile={ref:1,version:2,source:"wlf",rating:p.rating,slot};\n  slimmed++}\n if(slimmed){catalogSlimmed=!0;globalThis.__wlfWorldFreed=1}\n return slimmed}\nlet behStore=null;\nfunction freeBehaviours(){if(behavioursFreed||behavioursTried||!gate())return 0;\n let beh;try{beh=md().behaviours}catch{return 0}\n if(!beh||beh.version!==1)return 0;\n if(!plainPlayers(beh.players)){behavioursTried=!0;return 0}\n const ids=Object.keys(beh.players).sort();\n const lanes=new Int16Array(ids.length*4),mask=new Uint8Array(ids.length);\n const KEYS=["shot","takeOn","longPass","cross"];\n ids.forEach((id,i)=>{let b;try{b=$9o(beh.players[id])}catch{}\n  if(!b)return;\n  KEYS.forEach((k,j)=>{if(b[k]!==void 0){\n   lanes[i*4+j]=Math.round(b[k]*1e3);mask[i]|=1<<j}})});\n behStore={ids,lanes,mask};\n beh.players={};behavioursFreed=!0;globalThis.__wlfWorldFreed=1;\n return ids.length}\nfunction attachBehaviour(player){if(!behStore||player.behaviour)return player;\n const{ids,lanes,mask}=behStore;\n let lo=0,hi=ids.length-1;\n while(lo<=hi){const mid=(lo+hi)>>1;\n  if(ids[mid]===player.id){\n   if(mask[mid]){const b={},KEYS=["shot","takeOn","longPass","cross"];\n    KEYS.forEach((k,j)=>{if(mask[mid]>>j&1)b[k]=lanes[mid*4+j]/1e3});\n    player.behaviour=b}\n   return player}\n  if(ids[mid]<player.id)lo=mid+1;else hi=mid-1}\n return player}\nfunction freePacks(store){try{\n  const seen=new Set();\n  const clear=(obj,key)=>{try{const t=obj?.[key];\n    if(t&&typeof t==="object"&&!seen.has(t)){seen.add(t);\n     if(plainPlayers(t.players))t.players={}}}catch{}};\n  const worlds=[];\n  try{worlds.push(store?.activeMods?.().merged?.world)}catch{}\n  for(const p of store?.modPacks||[])worlds.push(p?.world,p);\n  worlds.push(store?.ownWorldFiles);\n  let cat;try{cat=md().abilityProfiles}catch{}\n  for(const w of worlds){if(!w||typeof w!=="object")continue;\n   clear(w,"behaviours");\n   if(catalogSlimmed&&w.abilityProfiles&&w.abilityProfiles!==cat)\n    clear(w,"abilityProfiles")}\n }catch{}}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweep(state,budget=12000){if(!state?.teams||!state?.playersMap||!gate())return null;\n let left=budget,deferred=0;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,deferred:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(isRef(player.abilityProfile)){const mk=player.abilityProfile;\n   const kk=Object.keys(mk.values||{}).length+Object.keys(mk.components||{}).length;\n   if((mk.full===1||kk>=8)&&!playerIdx.has(player.id)){\n    if(left>0){left--;const full=expand(player.id,mk,!1);\n     if(full){const slim=storeExpensive(player,full,mk);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}}}\n    else deferred++}}\n  else if(player.abilityProfile){\n   if(left>0){left--;if(compact(player))st.compacted++}else deferred++}\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n st.deferred=deferred;deferredCount=deferred;\n if(!deferred){st.catalogSlimmed=slimCatalog();st.behavioursFreed=freeBehaviours()}\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n if(deferred)scheduleDeferred(state);\n return st}\nfunction loadPlayers(state,catalogFn){\n playerIdx.clear();PStore.reset();saveMemo.clear();\n cache=new WeakMap();cachePrev=new WeakMap();cacheCount=0;\n let left=12000,deferred=0;\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,load:!0,deferred:0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){\n    const marker=player.abilityProfile;\n    const keys=Object.keys(marker.values||{}).length+\n     Object.keys(marker.components||{}).length;\n    if(marker.full===1||keys>=8){\n     if(left<=0){deferred++;st.markers++;return}\n     left--;\n     const full=expand(player.id,marker,!1);\n     if(full){const slim=storeExpensive(player,full,marker);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}}}\n    st.markers++;return}\n   let full;\n   if(catalogSlimmed)full=expand(player.id,player.abilityProfile,!1);\n   else{try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n    if(!full)full=fullRef(player.abilityProfile)}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&left>0){left--;\n   if(compact(player))st.compacted++;else if(player.abilityProfile)st.keptFull++}\n  else if(mobile&&country&&!inTier&&!keep.has(player.id)&&\n   player.abilityProfile&&!isRef(player.abilityProfile)){deferred++;st.keptFull++}\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile)){st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n st.deferred=deferred;deferredCount=deferred;\n if(mobile&&country){if(!deferred){st.catalogSlimmed=slimCatalog();\n   st.behavioursFreed=freeBehaviours()}\n  lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n  if(deferred)scheduleDeferred(state)}\n crumbEvent(state,"load");\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\n\nfunction scheduleDeferred(state){pendingState=state;\n if(pendingTimer||typeof setTimeout!=="function")return;\n pendingTimer=setTimeout(()=>{pendingTimer=0;\n  if(pendingState&&deferredCount>0)sweep(pendingState,8000)},400)}\n/* ---- breadcrumb leve L5: localStorage, so eventos, try/catch em tudo ---- */\nconst CRUMB_KEY="wlf:crumb:v1";let crumb=null,crumbEvicts=0;\nfunction crumbSave(){try{if(!crumb)return;let t=JSON.stringify(crumb);\n if(t.length>1000)t=JSON.stringify({...crumb,ring:[]});\n localStorage.setItem(CRUMB_KEY,t)}catch{}}\nfunction crumbSnap(state,act){const st=lastStats||{};\n return{view:state?.currentView||crumb?.last?.view||"?",act,\n  date:state?.calendarDate||crumb?.last?.date||null,\n  season:state?.seasonYear??crumb?.last?.season??null,ts:Date.now(),\n  markers:st.markers??null,stored:playerIdx.size,cache:cacheCount,\n  deferred:deferredCount,evicts:crumbEvicts,\n  imgs:typeof document!=="undefined"?document.images?.length??null:null}}\nfunction crumbEvent(state,act){try{if(!crumb)return;\n  crumb.last=crumbSnap(state,act);crumb.clean=!1;\n  crumb.ring=[...(crumb.ring||[]),{view:crumb.last.view,act,\n   date:crumb.last.date,ts:crumb.last.ts}].slice(-8);\n  crumbSave()}catch{}}\nfunction crumbBanner(prev){try{\n  if(typeof document==="undefined"||!document.body)return;\n  if(document.getElementById("wlf-crumb"))return;\n  const d=document.createElement("div");d.id="wlf-crumb";\n  d.style.cssText="position:fixed;left:8px;right:8px;bottom:8px;z-index:99999;"+\n   "background:#1c1c22;color:#fff;border:1px solid #555;border-radius:10px;"+\n   "padding:10px 12px;font:13px system-ui,sans-serif";\n  const l=prev.last||{};\n  d.textContent=`Fechou sem sair limpo: tela ${l.view||"?"}, dia ${l.date||"?"} `+\n   `temporada ${l.season??"?"}, ação ${l.act||"?"}, ${l.markers??"?"} marcadores, `+\n   `${l.cache??"?"} expandidos em cache, ${l.deferred??0} compactações pendentes, `+\n   `boot nº ${prev.boots}. `;\n  const b=document.createElement("button");b.textContent="OK";\n  b.onclick=()=>{try{crumb.ack=prev.boots;crumbSave()}catch{}d.remove()};\n  d.append(b);document.body.append(d)}catch{}}\nfunction crumbInit(){try{\n  if(typeof localStorage==="undefined")return;\n  let prev=null;try{prev=JSON.parse(localStorage.getItem(CRUMB_KEY)||"null")}catch{}\n  const crashed=prev&&prev.clean===!1&&prev.boots>=1&&prev.ack!==prev.boots;\n  crumb={boots:(prev?.boots||0)+1,clean:!1,last:prev?.last||null,\n   ring:prev?.ring||[],ack:prev?.ack||0};\n  crumbSave();\n  if(typeof addEventListener==="function"){\n   addEventListener("pagehide",()=>{try{crumb.clean=!0;crumbSave()}catch{}});\n   addEventListener("visibilitychange",()=>{try{\n     if(document.visibilityState==="hidden"){crumb.clean=!0;crumbSave()}\n     else{crumb.clean=!1;crumbSave()}}catch{}});\n   addEventListener("wlf:save",e=>crumbEvent(null,"save:"+(e?.detail?.phase||"?")))}\n  if(crashed&&typeof setTimeout==="function"){\n   setTimeout(()=>crumbBanner(prev),1500);\n   setTimeout(()=>crumbBanner(prev),5000)}\n }catch{}}\ncrumbInit();\nconst api={isRef,fullRef,expand,prof,profOf,catEntry,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,savePlayer,saveField,saveMarker,\n release:player=>releasePlayer(player?.id),slimCatalog,freeBehaviours,freePacks,\n attachBehaviour,\n clearCache(){/* L5: evict de navegacao nao limpa; teto e a rotacao */},\n crumbView:(view,state)=>crumbEvent(state,"view:"+view),\n crumbDay:state=>crumbEvent(state,"dia"),\n crumbEvict:()=>{crumbEvicts++},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode,\n storeStats:()=>({playerSlots:PStore.size(),catalogSlots:CStore.size(),\n  playerIdx:playerIdx.size,catalogSlimmed,behavioursFreed,cacheCount,deferredCount,\n  bytes:PStore.bytes()+CStore.bytes()})};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM', 1], [['function aRe(e){if(!e.abilityProfile)return;const __p=__wlfX.prof(e);if(__p!==e.abilityProfile)e={...e,abilityProfile:__p};'], 'function aRe(e){if(!e.abilityProfile)return;const __p=__wlfX.prof(e);if(__p!==e.abilityProfile)e=Dwe({...e,abilityProfile:__p},e);', 1], [['const tla=new WeakMap;'], 'let tla=new WeakMap;', 1], [['JYo(),TBo(),__wlfX.clearCache(),Fte(),gte(),'], 'JYo(),tla=new WeakMap,__wlfX.crumbEvict(),TBo(),__wlfX.clearCache(),Fte(),gte(),', 1], [['this.viewOnly=!0;try{this.notify()}finally{this.viewOnly=!1}}}'], '__wlfX.crumbView(a,this.state),this.viewOnly=!0;try{this.notify()}finally{this.viewOnly=!1}}}', 1], [['return __wlfX.freePacks(this),__wlfX.maybeRetier(this.state,this.placeholder),H9n(),!0}static saveAfterStep'], '__wlfX.crumbDay(this.state);return __wlfX.freePacks(this),__wlfX.maybeRetier(this.state,this.placeholder),H9n(),!0}static saveAfterStep', 1]]
MAIN_PATCHES = MAIN_PATCHES + ENXUTA_PATCHES_L5


# ===== WLF v19 Nova carreira L6 (ver docstring) =====
# idempotencia: L1 aceita helper v19 como old e volta a forma v16,
# L5 reaplica v17 e a L6 reaplica v19 (net byte a byte)
ENXUTA_PATCHES_L1[0][0].append('/* WLF enxuta v17 (L5 fechamento rapido sobre v16): cache de expandidos em\n   duas geracoes sem wipe (clearCache de navegacao nao limpa; teto=rotacao), saveMarker\n   memoizado por slot, compactacao/store no load e no sweep com orcamento\n   fatiado (resto em fatias via setTimeout, atributo exato igual), breadcrumb\n   leve em localStorage (ultima tela/acao/dia/contadores + banner se a sessao\n   anterior fechou sem sair limpo). aRe/tla/setView/saveAfterStep sao patches\n   L5 fora do helper. Historico v16: store tipado onde o marcador v15 e caro + catalogo plain\n   liberado. Medido (V8): marcador delta v15 custa ~35 B/jogador incremental\n   (3,8 MB/107k) e ja e o minimo save-safe (ref:1/version/source/rating);\n   trocar por slot/shared economiza isso mas quebra save/GPa/versao ou exige\n   injecao em todo caminho de serializacao. O catalogo real do mod ja e\n   binario tipado (mobile-profiles.mjs, Proxy+bytes): duplicar os valores\n   fora da regiao num store novo + Map custa MAIS que o marcador. Por isso o\n   store tipado entra so onde ele ganha: (1) marcador caro (full:1 sem\n   catalogo/newgen ou delta com >=8 chaves) vira lanes tipadas + marcador\n   slim, com o save injetando o marcador v15 exato (delta ou full) no\n   savePreps; (2) catalogo abilityProfiles em objetos plain (sem binario)\n   vira lanes tipadas + entrada slim com slot, dya/fb materializam; (3)\n   catalogo behaviours plain e liberado apos anexar behaviour a todos\n   (nova carreira/aplicar mod recarregam, como o world.players da v13).\n   Float/fora de faixa nao entra no store: fica marcador v15. */\nconst __wlfX=(()=>{let cache=new WeakMap(),cachePrev=new WeakMap();const ids=new WeakMap();\nconst saveMemo=new Map();let deferredCount=0,pendingState=null,pendingTimer=0;\nlet catalogSlimTried=!1,behavioursTried=!1;const compactFailed=new Set();\nfunction rotateCache(){if(!cacheCount)return;cachePrev=cache;cache=new WeakMap();cacheCount=0}\nlet tierMode="region",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nlet catalogSlimmed=!1,behavioursFreed=!1;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nconst intLane=v=>Number.isInteger(v)&&v>=1&&v<=100;\n/* ---- store tipado generico (lanes do desenho: 24+9+mascaras+rating/refAge) ---- */\nfunction makeStore(){let cap=1024,n=0;const free=[];\n let vals=new Uint8Array(cap*24),comps=new Uint8Array(cap*9),\n  maskV=new Uint32Array(cap),maskC=new Uint16Array(cap),\n  rating=new Uint8Array(cap),refAge=new Uint8Array(cap),refAgeHas=new Uint8Array(cap);\n function grow(){const c2=cap*2;\n  const nv=new Uint8Array(c2*24);nv.set(vals);vals=nv;\n  const nc=new Uint8Array(c2*9);nc.set(comps);comps=nc;\n  const nmv=new Uint32Array(c2);nmv.set(maskV);maskV=nmv;\n  const nmc=new Uint16Array(c2);nmc.set(maskC);maskC=nmc;\n  const nr=new Uint8Array(c2);nr.set(rating);rating=nr;\n  const na=new Uint8Array(c2);na.set(refAge);refAge=na;\n  const nah=new Uint8Array(c2);nah.set(refAgeHas);refAgeHas=nah;cap=c2}\n function eligible(p){if(!p||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n  if(!intLane(p.rating))return!1;\n  if(p.referenceAge!==void 0&&!(Number.isInteger(p.referenceAge)&&p.referenceAge>=0&&p.referenceAge<=255))return!1;\n  for(const k of Object.keys(p))\n   if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n  for(const k of Object.keys(p.values))if(!_y.includes(k)||!intLane(p.values[k]))return!1;\n  if(p.components)for(const k of Object.keys(p.components))\n   if(!XD.includes(k)||!intLane(p.components[k]))return!1;\n  return!0}\n function write(slot,p){maskV[slot]=0;maskC[slot]=0;\n  _y.forEach((k,j)=>{const v=p.values[k];\n   if(v!==void 0){vals[slot*24+j]=v;maskV[slot]|=1<<j}});\n  XD.forEach((k,j)=>{const v=p.components?.[k];\n   if(v!==void 0){comps[slot*9+j]=v;maskC[slot]|=1<<j}});\n  rating[slot]=p.rating;\n  refAgeHas[slot]=p.referenceAge!==void 0?1:0;\n  refAge[slot]=p.referenceAge??0}\n function alloc(p,slot){if(!eligible(p))return-1;\n  if(slot===void 0||slot<0){slot=free.length?free.pop():n++;\n   if(slot>=cap)grow()}\n  write(slot,p);return slot}\n function materialize(slot,ratingOverride,refAgeOverride){\n  if(slot===void 0||slot<0||slot>=n)return;\n  const values={};_y.forEach((k,j)=>{if(maskV[slot]>>j&1)values[k]=vals[slot*24+j]});\n  const c={version:2,source:"wlf",\n   rating:ratingOverride!==void 0?ratingOverride:rating[slot],values};\n  if(maskC[slot]){const components={};\n   XD.forEach((k,j)=>{if(maskC[slot]>>j&1)components[k]=comps[slot*9+j]});\n   c.components=components}\n  const ra=refAgeOverride!==void 0?refAgeOverride:\n   refAgeHas[slot]?refAge[slot]:void 0;\n  if(ra!==void 0)c.referenceAge=ra;\n  return c}\n return{eligible,alloc,materialize,\n  release(slot){if(slot>=0&&slot<n)free.push(slot)},\n  reset(){n=0;free.length=0},\n  size:()=>n,bytes:()=>vals.byteLength+comps.byteLength+maskV.byteLength+\n   maskC.byteLength+rating.byteLength+refAge.byteLength+refAgeHas.byteLength}}\nconst PStore=makeStore(),CStore=makeStore();\nconst playerIdx=new Map();\nfunction releasePlayer(id){const s=playerIdx.get(id);\n if(s!==void 0){playerIdx.delete(id);saveMemo.delete(s);PStore.release(s)}}\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction catSlot(id){try{const e=md().abilityProfiles?.players?.[id];\n  const s=e?.abilityProfile?.slot;\n  return Number.isInteger(s)?s:void 0}catch{return}}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p)||cachePrev.get(p);if(hit)return hit}\n let full;\n if(Number.isInteger(p.slot))full=CStore.materialize(p.slot,p.rating);\n if(!full&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&playerIdx.has(id))\n  full=PStore.materialize(playerIdx.get(id),p.rating,p.referenceAge);\n if(!full&&catalogSlimmed){const s=catSlot(id);\n  if(s!==void 0){const base=CStore.materialize(s);\n   if(base){const values={...base.values,...p.values};\n    for(const k of p.dropV||[])delete values[k];\n    const components={...base.components,...p.components};\n    for(const k of p.dropC||[])delete components[k];\n    full={version:2,source:"wlf",rating:p.rating,values};\n    if(Object.keys(components).length)full.components=components;\n    if(p.referenceAge!==void 0)full.referenceAge=p.referenceAge}}}\n if(!full){try{full=J_n(id,p,md().abilityProfiles)}catch{}}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192)rotateCache(),cacheCount=1;\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n if(Number.isInteger(p.slot))return CStore.materialize(p.slot,p.rating);\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction catEntry(id,entry){const s=entry?.abilityProfile?.slot;\n if(!Number.isInteger(s))return entry;\n const full=CStore.materialize(s,entry.abilityProfile.rating);\n return full?{...entry,abilityProfile:full}:entry}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction markerFor(player,p,cat){const marker={ref:1,version:2,source:"wlf",\n  rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n return marker}\nfunction storeExpensive(player,p,marker){\n const keys=Object.keys(marker.values||{}).length+\n  Object.keys(marker.components||{}).length;\n if(marker.full!==1&&keys<8)return null;\n if(!PStore.eligible(p))return null;\n const slot=PStore.alloc(p,playerIdx.get(player.id));\n if(slot<0)return null;\n saveMemo.delete(slot);\n const slim={ref:1,version:2,source:"wlf",rating:p.rating};\n if(p.referenceAge!==void 0)slim.referenceAge=p.referenceAge;\n if(!sameProfile(PStore.materialize(slot),p)){\n  if(!playerIdx.has(player.id))PStore.release(slot);return null}\n playerIdx.set(player.id,slot);\n return slim}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker=markerFor(player,p,cat);\n const slim=storeExpensive(player,p,marker);\n if(slim){ids.set(slim,player.id);player.abilityProfile=slim;return!0}\n releasePlayer(player.id);\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n releasePlayer(player.id);\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction saveMarker(id){const slot=playerIdx.get(id);\n if(slot===void 0)return;\n let m=saveMemo.get(slot);\n if(!m){const p=PStore.materialize(slot);if(!p)return;\n  let cat;try{cat=dya(id)?.abilityProfile}catch{}\n  if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n  m=markerFor({id},p,cat);saveMemo.set(slot,m)}\n return{...m,...m.values?{values:{...m.values}}:{},\n  ...m.components?{components:{...m.components}}:{},\n  ...m.dropV?{dropV:[...m.dropV]}:{},...m.dropC?{dropC:[...m.dropC]}:{}}}\nfunction isStoredMarker(p){return isRef(p)&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&\n ids.get(p)!==void 0&&playerIdx.has(ids.get(p))}\nfunction savePlayer(f,careerHistory){\n if(isStoredMarker(f.abilityProfile)){\n  const m=saveMarker(f.id);\n  if(m)return{...f,abilityProfile:m,\n   ...(careerHistory!==void 0?{careerHistory}:{})}}\n return careerHistory!==void 0?{...f,careerHistory}:f}\nfunction saveField(k,h,qje){\n if(k==="careerHistory"&&Array.isArray(h)&&h.length)return qje(h);\n if(k==="abilityProfile"&&isStoredMarker(h)){\n  const m=saveMarker(ids.get(h));if(m)return m}\n return h}\nfunction plainPlayers(obj){try{\n  if(!obj||typeof obj!=="object"||Array.isArray(obj))return!1;\n  let first;for(const k in obj){first=k;break}\n  if(first===void 0)return!1;\n  const d=Object.getOwnPropertyDescriptor(obj,first);\n  return !!d&&typeof d.value==="object"&&d.value!==null}catch{return!1}}\nfunction slimCatalog(){if(catalogSlimmed||catalogSlimTried||!gate())return 0;\n let cat;try{cat=md().abilityProfiles}catch{return 0}\n if(!cat||cat.version!==1)return 0;\n if(!plainPlayers(cat.players)){catalogSlimTried=!0;return 0}\n try{const sample=Object.keys(cat.players)[0];\n  if(typeof scores==="function"&&scores(cat,sample)){catalogSlimTried=!0;return 0}}catch{}\n try{LFo()}catch{}\n let slimmed=0;\n for(const[id,entry]of Object.entries(cat.players)){\n  const p=entry?.abilityProfile;\n  if(!p||Number.isInteger(p.slot))continue;\n  const slot=CStore.alloc(p);\n  if(slot<0)continue;\n  entry.abilityProfile={ref:1,version:2,source:"wlf",rating:p.rating,slot};\n  slimmed++}\n if(slimmed){catalogSlimmed=!0;globalThis.__wlfCatalogFreed=1}\n return slimmed}\nlet behStore=null;\nfunction freeBehaviours(){if(behavioursFreed||behavioursTried||!gate())return 0;\n let beh;try{beh=md().behaviours}catch{return 0}\n if(!beh||beh.version!==1)return 0;\n if(!plainPlayers(beh.players)){behavioursTried=!0;return 0}\n const ids=Object.keys(beh.players).sort();\n const lanes=new Int16Array(ids.length*4),mask=new Uint8Array(ids.length);\n const KEYS=["shot","takeOn","longPass","cross"];\n ids.forEach((id,i)=>{let b;try{b=$9o(beh.players[id])}catch{}\n  if(!b)return;\n  KEYS.forEach((k,j)=>{if(b[k]!==void 0){\n   lanes[i*4+j]=Math.round(b[k]*1e3);mask[i]|=1<<j}})});\n behStore={ids,lanes,mask};\n beh.players={};behavioursFreed=!0;globalThis.__wlfCatalogFreed=1;\n return ids.length}\nfunction attachBehaviour(player){if(!behStore||player.behaviour)return player;\n const{ids,lanes,mask}=behStore;\n let lo=0,hi=ids.length-1;\n while(lo<=hi){const mid=(lo+hi)>>1;\n  if(ids[mid]===player.id){\n   if(mask[mid]){const b={},KEYS=["shot","takeOn","longPass","cross"];\n    KEYS.forEach((k,j)=>{if(mask[mid]>>j&1)b[k]=lanes[mid*4+j]/1e3});\n    player.behaviour=b}\n   return player}\n  if(ids[mid]<player.id)lo=mid+1;else hi=mid-1}\n return player}\nfunction freePacks(store){try{\n  const seen=new Set();\n  const clear=(obj,key)=>{try{const t=obj?.[key];\n    if(t&&typeof t==="object"&&!seen.has(t)){seen.add(t);\n     if(plainPlayers(t.players))t.players={}}}catch{}};\n  const worlds=[];\n  try{worlds.push(store?.activeMods?.().merged?.world)}catch{}\n  for(const p of store?.modPacks||[])worlds.push(p?.world,p);\n  worlds.push(store?.ownWorldFiles);\n  let cat;try{cat=md().abilityProfiles}catch{}\n  for(const w of worlds){if(!w||typeof w!=="object")continue;\n   clear(w,"behaviours");\n   if(catalogSlimmed&&w.abilityProfiles&&w.abilityProfiles!==cat)\n    clear(w,"abilityProfiles")}\n }catch{}}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweep(state,budget=12000){if(!state?.teams||!state?.playersMap||!gate())return null;\n let left=budget,deferred=0;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,deferred:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour&&(inTier||keep.has(player.id)))try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(isRef(player.abilityProfile)){const mk=player.abilityProfile;\n   const kk=Object.keys(mk.values||{}).length+Object.keys(mk.components||{}).length;\n   if((mk.full===1||kk>=8)&&!playerIdx.has(player.id)&&!compactFailed.has(player.id)){\n    if(left>0){left--;const full=expand(player.id,mk,!1);\n     if(full){const slim=storeExpensive(player,full,mk);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}\n      else compactFailed.add(player.id)}\n     else compactFailed.add(player.id)}\n    else deferred++}}\n  else if(player.abilityProfile&&!compactFailed.has(player.id)){\n   if(left>0){left--;if(compact(player))st.compacted++;\n    else compactFailed.add(player.id)}else deferred++}\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n st.deferred=deferred;deferredCount=deferred;\n if(!deferred){st.catalogSlimmed=slimCatalog();st.behavioursFreed=freeBehaviours()}\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n if(deferred)scheduleDeferred(state);\n return st}\nfunction loadPlayers(state,catalogFn){\n playerIdx.clear();PStore.reset();saveMemo.clear();\n cache=new WeakMap();cachePrev=new WeakMap();cacheCount=0;\n let left=12000,deferred=0;\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,load:!0,deferred:0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour&&(inTier||keep.has(player.id)))try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){\n    const marker=player.abilityProfile;\n    const keys=Object.keys(marker.values||{}).length+\n     Object.keys(marker.components||{}).length;\n    if((marker.full===1||keys>=8)&&!compactFailed.has(player.id)){\n     if(left<=0){deferred++;st.markers++;return}\n     left--;\n     const full=expand(player.id,marker,!1);\n     if(full){const slim=storeExpensive(player,full,marker);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}\n      else compactFailed.add(player.id)}\n     else compactFailed.add(player.id)}\n    st.markers++;return}\n   let full;\n   if(catalogSlimmed)full=expand(player.id,player.abilityProfile,!1);\n   else{try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n    if(!full)full=fullRef(player.abilityProfile)}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&left>0){left--;\n   if(compact(player))st.compacted++;else if(player.abilityProfile)st.keptFull++}\n  else if(mobile&&country&&!inTier&&!keep.has(player.id)&&\n   player.abilityProfile&&!isRef(player.abilityProfile)){deferred++;st.keptFull++}\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile)){st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n st.deferred=deferred;deferredCount=deferred;\n if(mobile&&country){if(!deferred){st.catalogSlimmed=slimCatalog();\n   st.behavioursFreed=freeBehaviours()}\n  lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n  if(deferred)scheduleDeferred(state)}\n crumbEvent(state,"load");\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\n\nfunction scheduleDeferred(state){pendingState=state;\n if(pendingTimer||typeof setTimeout!=="function")return;\n pendingTimer=setTimeout(()=>{pendingTimer=0;\n  if(!pendingState||deferredCount<=0)return;\n  const v=pendingState.currentView;\n  if(v==="MAIN_MENU"||v==="NEW_GAME"){scheduleDeferred(pendingState);return}\n  sweep(pendingState,4000)},600)}\n/* ---- breadcrumb leve L5: localStorage, so eventos, try/catch em tudo ---- */\nconst CRUMB_KEY="wlf:crumb:v1";let crumb=null,crumbEvicts=0;\nfunction crumbSave(){try{if(!crumb)return;let t=JSON.stringify(crumb);\n if(t.length>1000)t=JSON.stringify({...crumb,ring:[]});\n localStorage.setItem(CRUMB_KEY,t)}catch{}}\nfunction crumbSnap(state,act){const st=lastStats||{};\n return{view:state?.currentView||crumb?.last?.view||"?",act,\n  date:state?.calendarDate||crumb?.last?.date||null,\n  season:state?.seasonYear??crumb?.last?.season??null,ts:Date.now(),\n  markers:st.markers??null,stored:playerIdx.size,cache:cacheCount,\n  deferred:deferredCount,evicts:crumbEvicts,\n  imgs:typeof document!=="undefined"?document.images?.length??null:null}}\nfunction crumbEvent(state,act){try{if(!crumb)return;\n  crumb.last=crumbSnap(state,act);crumb.clean=!1;\n  crumb.ring=[...(crumb.ring||[]),{view:crumb.last.view,act,\n   date:crumb.last.date,ts:crumb.last.ts}].slice(-8);\n  crumbSave()}catch{}}\nfunction crumbBanner(prev){try{\n  if(typeof document==="undefined"||!document.body)return;\n  if(document.getElementById("wlf-crumb"))return;\n  const d=document.createElement("div");d.id="wlf-crumb";\n  d.style.cssText="position:fixed;left:8px;right:8px;bottom:8px;z-index:99999;"+\n   "background:#1c1c22;color:#fff;border:1px solid #555;border-radius:10px;"+\n   "padding:10px 12px;font:13px system-ui,sans-serif";\n  const l=prev.last||{};\n  d.textContent=`Fechou sem sair limpo: tela ${l.view||"?"}, dia ${l.date||"?"} `+\n   `temporada ${l.season??"?"}, ação ${l.act||"?"}, ${l.markers??"?"} marcadores, `+\n   `${l.cache??"?"} expandidos em cache, ${l.deferred??0} compactações pendentes, `+\n   `boot nº ${prev.boots}. `;\n  const b=document.createElement("button");b.textContent="OK";\n  b.onclick=()=>{try{crumb.ack=prev.boots;crumbSave()}catch{}d.remove()};\n  d.append(b);document.body.append(d)}catch{}}\nfunction crumbInit(){try{\n  if(typeof localStorage==="undefined")return;\n  let prev=null;try{prev=JSON.parse(localStorage.getItem(CRUMB_KEY)||"null")}catch{}\n  const crashed=prev&&prev.clean===!1&&prev.boots>=1&&prev.ack!==prev.boots;\n  crumb={boots:(prev?.boots||0)+1,clean:!1,last:prev?.last||null,\n   ring:prev?.ring||[],ack:prev?.ack||0};\n  crumbSave();\n  if(typeof addEventListener==="function"){\n   addEventListener("pagehide",()=>{try{crumb.clean=!0;crumbSave()}catch{}});\n   addEventListener("visibilitychange",()=>{try{\n     if(document.visibilityState==="hidden"){crumb.clean=!0;crumbSave()}\n     else{crumb.clean=!1;crumbSave()}}catch{}});\n   addEventListener("wlf:save",e=>crumbEvent(null,"save:"+(e?.detail?.phase||"?")))}\n  if(crashed&&typeof setTimeout==="function"){\n   setTimeout(()=>crumbBanner(prev),1500);\n   setTimeout(()=>crumbBanner(prev),5000)}\n }catch{}}\ncrumbInit();\nconst api={isRef,fullRef,expand,prof,profOf,catEntry,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,savePlayer,saveField,saveMarker,\n release:player=>releasePlayer(player?.id),slimCatalog,freeBehaviours,freePacks,\n attachBehaviour,\n clearCache(){/* L5: evict de navegacao nao limpa; teto e a rotacao */},\n crumbView:(view,state)=>crumbEvent(state,"view:"+view),\n crumbDay:state=>crumbEvent(state,"dia"),\n crumbEvict:()=>{crumbEvicts++},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode,\n storeStats:()=>({playerSlots:PStore.size(),catalogSlots:CStore.size(),\n  playerIdx:playerIdx.size,catalogSlimmed,behavioursFreed,cacheCount,deferredCount,\n  bytes:PStore.bytes()+CStore.bytes()})};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM')
ENXUTA_PATCHES_L6 = [[['/* WLF enxuta v17 (L5 fechamento rapido sobre v16): cache de expandidos em\n   duas geracoes sem wipe (clearCache de navegacao nao limpa; teto=rotacao), saveMarker\n   memoizado por slot, compactacao/store no load e no sweep com orcamento\n   fatiado (resto em fatias via setTimeout, atributo exato igual), breadcrumb\n   leve em localStorage (ultima tela/acao/dia/contadores + banner se a sessao\n   anterior fechou sem sair limpo). aRe/tla/setView/saveAfterStep sao patches\n   L5 fora do helper. Historico v16: store tipado onde o marcador v15 e caro + catalogo plain\n   liberado. Medido (V8): marcador delta v15 custa ~35 B/jogador incremental\n   (3,8 MB/107k) e ja e o minimo save-safe (ref:1/version/source/rating);\n   trocar por slot/shared economiza isso mas quebra save/GPa/versao ou exige\n   injecao em todo caminho de serializacao. O catalogo real do mod ja e\n   binario tipado (mobile-profiles.mjs, Proxy+bytes): duplicar os valores\n   fora da regiao num store novo + Map custa MAIS que o marcador. Por isso o\n   store tipado entra so onde ele ganha: (1) marcador caro (full:1 sem\n   catalogo/newgen ou delta com >=8 chaves) vira lanes tipadas + marcador\n   slim, com o save injetando o marcador v15 exato (delta ou full) no\n   savePreps; (2) catalogo abilityProfiles em objetos plain (sem binario)\n   vira lanes tipadas + entrada slim com slot, dya/fb materializam; (3)\n   catalogo behaviours plain e liberado apos anexar behaviour a todos\n   (nova carreira/aplicar mod recarregam, como o world.players da v13).\n   Float/fora de faixa nao entra no store: fica marcador v15. */\nconst __wlfX=(()=>{let cache=new WeakMap(),cachePrev=new WeakMap();const ids=new WeakMap();\nconst saveMemo=new Map();let deferredCount=0,pendingState=null,pendingTimer=0;\nlet catalogSlimTried=!1,behavioursTried=!1;\nfunction rotateCache(){if(!cacheCount)return;cachePrev=cache;cache=new WeakMap();cacheCount=0}\nlet tierMode="region",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nlet catalogSlimmed=!1,behavioursFreed=!1;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nconst intLane=v=>Number.isInteger(v)&&v>=1&&v<=100;\n/* ---- store tipado generico (lanes do desenho: 24+9+mascaras+rating/refAge) ---- */\nfunction makeStore(){let cap=1024,n=0;const free=[];\n let vals=new Uint8Array(cap*24),comps=new Uint8Array(cap*9),\n  maskV=new Uint32Array(cap),maskC=new Uint16Array(cap),\n  rating=new Uint8Array(cap),refAge=new Uint8Array(cap),refAgeHas=new Uint8Array(cap);\n function grow(){const c2=cap*2;\n  const nv=new Uint8Array(c2*24);nv.set(vals);vals=nv;\n  const nc=new Uint8Array(c2*9);nc.set(comps);comps=nc;\n  const nmv=new Uint32Array(c2);nmv.set(maskV);maskV=nmv;\n  const nmc=new Uint16Array(c2);nmc.set(maskC);maskC=nmc;\n  const nr=new Uint8Array(c2);nr.set(rating);rating=nr;\n  const na=new Uint8Array(c2);na.set(refAge);refAge=na;\n  const nah=new Uint8Array(c2);nah.set(refAgeHas);refAgeHas=nah;cap=c2}\n function eligible(p){if(!p||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n  if(!intLane(p.rating))return!1;\n  if(p.referenceAge!==void 0&&!(Number.isInteger(p.referenceAge)&&p.referenceAge>=0&&p.referenceAge<=255))return!1;\n  for(const k of Object.keys(p))\n   if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n  for(const k of Object.keys(p.values))if(!_y.includes(k)||!intLane(p.values[k]))return!1;\n  if(p.components)for(const k of Object.keys(p.components))\n   if(!XD.includes(k)||!intLane(p.components[k]))return!1;\n  return!0}\n function write(slot,p){maskV[slot]=0;maskC[slot]=0;\n  _y.forEach((k,j)=>{const v=p.values[k];\n   if(v!==void 0){vals[slot*24+j]=v;maskV[slot]|=1<<j}});\n  XD.forEach((k,j)=>{const v=p.components?.[k];\n   if(v!==void 0){comps[slot*9+j]=v;maskC[slot]|=1<<j}});\n  rating[slot]=p.rating;\n  refAgeHas[slot]=p.referenceAge!==void 0?1:0;\n  refAge[slot]=p.referenceAge??0}\n function alloc(p,slot){if(!eligible(p))return-1;\n  if(slot===void 0||slot<0){slot=free.length?free.pop():n++;\n   if(slot>=cap)grow()}\n  write(slot,p);return slot}\n function materialize(slot,ratingOverride,refAgeOverride){\n  if(slot===void 0||slot<0||slot>=n)return;\n  const values={};_y.forEach((k,j)=>{if(maskV[slot]>>j&1)values[k]=vals[slot*24+j]});\n  const c={version:2,source:"wlf",\n   rating:ratingOverride!==void 0?ratingOverride:rating[slot],values};\n  if(maskC[slot]){const components={};\n   XD.forEach((k,j)=>{if(maskC[slot]>>j&1)components[k]=comps[slot*9+j]});\n   c.components=components}\n  const ra=refAgeOverride!==void 0?refAgeOverride:\n   refAgeHas[slot]?refAge[slot]:void 0;\n  if(ra!==void 0)c.referenceAge=ra;\n  return c}\n return{eligible,alloc,materialize,\n  release(slot){if(slot>=0&&slot<n)free.push(slot)},\n  reset(){n=0;free.length=0},\n  size:()=>n,bytes:()=>vals.byteLength+comps.byteLength+maskV.byteLength+\n   maskC.byteLength+rating.byteLength+refAge.byteLength+refAgeHas.byteLength}}\nconst PStore=makeStore(),CStore=makeStore();\nconst playerIdx=new Map();\nfunction releasePlayer(id){const s=playerIdx.get(id);\n if(s!==void 0){playerIdx.delete(id);saveMemo.delete(s);PStore.release(s)}}\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction catSlot(id){try{const e=md().abilityProfiles?.players?.[id];\n  const s=e?.abilityProfile?.slot;\n  return Number.isInteger(s)?s:void 0}catch{return}}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p)||cachePrev.get(p);if(hit)return hit}\n let full;\n if(Number.isInteger(p.slot))full=CStore.materialize(p.slot,p.rating);\n if(!full&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&playerIdx.has(id))\n  full=PStore.materialize(playerIdx.get(id),p.rating,p.referenceAge);\n if(!full&&catalogSlimmed){const s=catSlot(id);\n  if(s!==void 0){const base=CStore.materialize(s);\n   if(base){const values={...base.values,...p.values};\n    for(const k of p.dropV||[])delete values[k];\n    const components={...base.components,...p.components};\n    for(const k of p.dropC||[])delete components[k];\n    full={version:2,source:"wlf",rating:p.rating,values};\n    if(Object.keys(components).length)full.components=components;\n    if(p.referenceAge!==void 0)full.referenceAge=p.referenceAge}}}\n if(!full){try{full=J_n(id,p,md().abilityProfiles)}catch{}}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192)rotateCache(),cacheCount=1;\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n if(Number.isInteger(p.slot))return CStore.materialize(p.slot,p.rating);\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction catEntry(id,entry){const s=entry?.abilityProfile?.slot;\n if(!Number.isInteger(s))return entry;\n const full=CStore.materialize(s,entry.abilityProfile.rating);\n return full?{...entry,abilityProfile:full}:entry}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction markerFor(player,p,cat){const marker={ref:1,version:2,source:"wlf",\n  rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n return marker}\nfunction storeExpensive(player,p,marker){\n const keys=Object.keys(marker.values||{}).length+\n  Object.keys(marker.components||{}).length;\n if(marker.full!==1&&keys<8)return null;\n if(!PStore.eligible(p))return null;\n const slot=PStore.alloc(p,playerIdx.get(player.id));\n if(slot<0)return null;\n saveMemo.delete(slot);\n const slim={ref:1,version:2,source:"wlf",rating:p.rating};\n if(p.referenceAge!==void 0)slim.referenceAge=p.referenceAge;\n if(!sameProfile(PStore.materialize(slot),p)){\n  if(!playerIdx.has(player.id))PStore.release(slot);return null}\n playerIdx.set(player.id,slot);\n return slim}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker=markerFor(player,p,cat);\n const slim=storeExpensive(player,p,marker);\n if(slim){ids.set(slim,player.id);player.abilityProfile=slim;return!0}\n releasePlayer(player.id);\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n releasePlayer(player.id);\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction saveMarker(id){const slot=playerIdx.get(id);\n if(slot===void 0)return;\n let m=saveMemo.get(slot);\n if(!m){const p=PStore.materialize(slot);if(!p)return;\n  let cat;try{cat=dya(id)?.abilityProfile}catch{}\n  if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n  m=markerFor({id},p,cat);saveMemo.set(slot,m)}\n return{...m,...m.values?{values:{...m.values}}:{},\n  ...m.components?{components:{...m.components}}:{},\n  ...m.dropV?{dropV:[...m.dropV]}:{},...m.dropC?{dropC:[...m.dropC]}:{}}}\nfunction isStoredMarker(p){return isRef(p)&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&\n ids.get(p)!==void 0&&playerIdx.has(ids.get(p))}\nfunction savePlayer(f,careerHistory){\n if(isStoredMarker(f.abilityProfile)){\n  const m=saveMarker(f.id);\n  if(m)return{...f,abilityProfile:m,\n   ...(careerHistory!==void 0?{careerHistory}:{})}}\n return careerHistory!==void 0?{...f,careerHistory}:f}\nfunction saveField(k,h,qje){\n if(k==="careerHistory"&&Array.isArray(h)&&h.length)return qje(h);\n if(k==="abilityProfile"&&isStoredMarker(h)){\n  const m=saveMarker(ids.get(h));if(m)return m}\n return h}\nfunction plainPlayers(obj){try{\n  if(!obj||typeof obj!=="object"||Array.isArray(obj))return!1;\n  let first;for(const k in obj){first=k;break}\n  if(first===void 0)return!1;\n  const d=Object.getOwnPropertyDescriptor(obj,first);\n  return !!d&&typeof d.value==="object"&&d.value!==null}catch{return!1}}\nfunction slimCatalog(){if(catalogSlimmed||catalogSlimTried||!gate())return 0;\n let cat;try{cat=md().abilityProfiles}catch{return 0}\n if(!cat||cat.version!==1)return 0;\n if(!plainPlayers(cat.players)){catalogSlimTried=!0;return 0}\n try{const sample=Object.keys(cat.players)[0];\n  if(typeof scores==="function"&&scores(cat,sample)){catalogSlimTried=!0;return 0}}catch{}\n try{LFo()}catch{}\n let slimmed=0;\n for(const[id,entry]of Object.entries(cat.players)){\n  const p=entry?.abilityProfile;\n  if(!p||Number.isInteger(p.slot))continue;\n  const slot=CStore.alloc(p);\n  if(slot<0)continue;\n  entry.abilityProfile={ref:1,version:2,source:"wlf",rating:p.rating,slot};\n  slimmed++}\n if(slimmed){catalogSlimmed=!0;globalThis.__wlfWorldFreed=1}\n return slimmed}\nlet behStore=null;\nfunction freeBehaviours(){if(behavioursFreed||behavioursTried||!gate())return 0;\n let beh;try{beh=md().behaviours}catch{return 0}\n if(!beh||beh.version!==1)return 0;\n if(!plainPlayers(beh.players)){behavioursTried=!0;return 0}\n const ids=Object.keys(beh.players).sort();\n const lanes=new Int16Array(ids.length*4),mask=new Uint8Array(ids.length);\n const KEYS=["shot","takeOn","longPass","cross"];\n ids.forEach((id,i)=>{let b;try{b=$9o(beh.players[id])}catch{}\n  if(!b)return;\n  KEYS.forEach((k,j)=>{if(b[k]!==void 0){\n   lanes[i*4+j]=Math.round(b[k]*1e3);mask[i]|=1<<j}})});\n behStore={ids,lanes,mask};\n beh.players={};behavioursFreed=!0;globalThis.__wlfWorldFreed=1;\n return ids.length}\nfunction attachBehaviour(player){if(!behStore||player.behaviour)return player;\n const{ids,lanes,mask}=behStore;\n let lo=0,hi=ids.length-1;\n while(lo<=hi){const mid=(lo+hi)>>1;\n  if(ids[mid]===player.id){\n   if(mask[mid]){const b={},KEYS=["shot","takeOn","longPass","cross"];\n    KEYS.forEach((k,j)=>{if(mask[mid]>>j&1)b[k]=lanes[mid*4+j]/1e3});\n    player.behaviour=b}\n   return player}\n  if(ids[mid]<player.id)lo=mid+1;else hi=mid-1}\n return player}\nfunction freePacks(store){try{\n  const seen=new Set();\n  const clear=(obj,key)=>{try{const t=obj?.[key];\n    if(t&&typeof t==="object"&&!seen.has(t)){seen.add(t);\n     if(plainPlayers(t.players))t.players={}}}catch{}};\n  const worlds=[];\n  try{worlds.push(store?.activeMods?.().merged?.world)}catch{}\n  for(const p of store?.modPacks||[])worlds.push(p?.world,p);\n  worlds.push(store?.ownWorldFiles);\n  let cat;try{cat=md().abilityProfiles}catch{}\n  for(const w of worlds){if(!w||typeof w!=="object")continue;\n   clear(w,"behaviours");\n   if(catalogSlimmed&&w.abilityProfiles&&w.abilityProfiles!==cat)\n    clear(w,"abilityProfiles")}\n }catch{}}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweep(state,budget=12000){if(!state?.teams||!state?.playersMap||!gate())return null;\n let left=budget,deferred=0;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,deferred:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(isRef(player.abilityProfile)){const mk=player.abilityProfile;\n   const kk=Object.keys(mk.values||{}).length+Object.keys(mk.components||{}).length;\n   if((mk.full===1||kk>=8)&&!playerIdx.has(player.id)){\n    if(left>0){left--;const full=expand(player.id,mk,!1);\n     if(full){const slim=storeExpensive(player,full,mk);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}}}\n    else deferred++}}\n  else if(player.abilityProfile){\n   if(left>0){left--;if(compact(player))st.compacted++}else deferred++}\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n st.deferred=deferred;deferredCount=deferred;\n if(!deferred){st.catalogSlimmed=slimCatalog();st.behavioursFreed=freeBehaviours()}\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n if(deferred)scheduleDeferred(state);\n return st}\nfunction loadPlayers(state,catalogFn){\n playerIdx.clear();PStore.reset();saveMemo.clear();\n cache=new WeakMap();cachePrev=new WeakMap();cacheCount=0;\n let left=12000,deferred=0;\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,load:!0,deferred:0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour)try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){\n    const marker=player.abilityProfile;\n    const keys=Object.keys(marker.values||{}).length+\n     Object.keys(marker.components||{}).length;\n    if(marker.full===1||keys>=8){\n     if(left<=0){deferred++;st.markers++;return}\n     left--;\n     const full=expand(player.id,marker,!1);\n     if(full){const slim=storeExpensive(player,full,marker);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}}}\n    st.markers++;return}\n   let full;\n   if(catalogSlimmed)full=expand(player.id,player.abilityProfile,!1);\n   else{try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n    if(!full)full=fullRef(player.abilityProfile)}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&left>0){left--;\n   if(compact(player))st.compacted++;else if(player.abilityProfile)st.keptFull++}\n  else if(mobile&&country&&!inTier&&!keep.has(player.id)&&\n   player.abilityProfile&&!isRef(player.abilityProfile)){deferred++;st.keptFull++}\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile)){st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n st.deferred=deferred;deferredCount=deferred;\n if(mobile&&country){if(!deferred){st.catalogSlimmed=slimCatalog();\n   st.behavioursFreed=freeBehaviours()}\n  lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n  if(deferred)scheduleDeferred(state)}\n crumbEvent(state,"load");\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\n\nfunction scheduleDeferred(state){pendingState=state;\n if(pendingTimer||typeof setTimeout!=="function")return;\n pendingTimer=setTimeout(()=>{pendingTimer=0;\n  if(pendingState&&deferredCount>0)sweep(pendingState,8000)},400)}\n/* ---- breadcrumb leve L5: localStorage, so eventos, try/catch em tudo ---- */\nconst CRUMB_KEY="wlf:crumb:v1";let crumb=null,crumbEvicts=0;\nfunction crumbSave(){try{if(!crumb)return;let t=JSON.stringify(crumb);\n if(t.length>1000)t=JSON.stringify({...crumb,ring:[]});\n localStorage.setItem(CRUMB_KEY,t)}catch{}}\nfunction crumbSnap(state,act){const st=lastStats||{};\n return{view:state?.currentView||crumb?.last?.view||"?",act,\n  date:state?.calendarDate||crumb?.last?.date||null,\n  season:state?.seasonYear??crumb?.last?.season??null,ts:Date.now(),\n  markers:st.markers??null,stored:playerIdx.size,cache:cacheCount,\n  deferred:deferredCount,evicts:crumbEvicts,\n  imgs:typeof document!=="undefined"?document.images?.length??null:null}}\nfunction crumbEvent(state,act){try{if(!crumb)return;\n  crumb.last=crumbSnap(state,act);crumb.clean=!1;\n  crumb.ring=[...(crumb.ring||[]),{view:crumb.last.view,act,\n   date:crumb.last.date,ts:crumb.last.ts}].slice(-8);\n  crumbSave()}catch{}}\nfunction crumbBanner(prev){try{\n  if(typeof document==="undefined"||!document.body)return;\n  if(document.getElementById("wlf-crumb"))return;\n  const d=document.createElement("div");d.id="wlf-crumb";\n  d.style.cssText="position:fixed;left:8px;right:8px;bottom:8px;z-index:99999;"+\n   "background:#1c1c22;color:#fff;border:1px solid #555;border-radius:10px;"+\n   "padding:10px 12px;font:13px system-ui,sans-serif";\n  const l=prev.last||{};\n  d.textContent=`Fechou sem sair limpo: tela ${l.view||"?"}, dia ${l.date||"?"} `+\n   `temporada ${l.season??"?"}, ação ${l.act||"?"}, ${l.markers??"?"} marcadores, `+\n   `${l.cache??"?"} expandidos em cache, ${l.deferred??0} compactações pendentes, `+\n   `boot nº ${prev.boots}. `;\n  const b=document.createElement("button");b.textContent="OK";\n  b.onclick=()=>{try{crumb.ack=prev.boots;crumbSave()}catch{}d.remove()};\n  d.append(b);document.body.append(d)}catch{}}\nfunction crumbInit(){try{\n  if(typeof localStorage==="undefined")return;\n  let prev=null;try{prev=JSON.parse(localStorage.getItem(CRUMB_KEY)||"null")}catch{}\n  const crashed=prev&&prev.clean===!1&&prev.boots>=1&&prev.ack!==prev.boots;\n  crumb={boots:(prev?.boots||0)+1,clean:!1,last:prev?.last||null,\n   ring:prev?.ring||[],ack:prev?.ack||0};\n  crumbSave();\n  if(typeof addEventListener==="function"){\n   addEventListener("pagehide",()=>{try{crumb.clean=!0;crumbSave()}catch{}});\n   addEventListener("visibilitychange",()=>{try{\n     if(document.visibilityState==="hidden"){crumb.clean=!0;crumbSave()}\n     else{crumb.clean=!1;crumbSave()}}catch{}});\n   addEventListener("wlf:save",e=>crumbEvent(null,"save:"+(e?.detail?.phase||"?")))}\n  if(crashed&&typeof setTimeout==="function"){\n   setTimeout(()=>crumbBanner(prev),1500);\n   setTimeout(()=>crumbBanner(prev),5000)}\n }catch{}}\ncrumbInit();\nconst api={isRef,fullRef,expand,prof,profOf,catEntry,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,savePlayer,saveField,saveMarker,\n release:player=>releasePlayer(player?.id),slimCatalog,freeBehaviours,freePacks,\n attachBehaviour,\n clearCache(){/* L5: evict de navegacao nao limpa; teto e a rotacao */},\n crumbView:(view,state)=>crumbEvent(state,"view:"+view),\n crumbDay:state=>crumbEvent(state,"dia"),\n crumbEvict:()=>{crumbEvicts++},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode,\n storeStats:()=>({playerSlots:PStore.size(),catalogSlots:CStore.size(),\n  playerIdx:playerIdx.size,catalogSlimmed,behavioursFreed,cacheCount,deferredCount,\n  bytes:PStore.bytes()+CStore.bytes()})};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM'], '/* WLF enxuta v17 (L5 fechamento rapido sobre v16): cache de expandidos em\n   duas geracoes sem wipe (clearCache de navegacao nao limpa; teto=rotacao), saveMarker\n   memoizado por slot, compactacao/store no load e no sweep com orcamento\n   fatiado (resto em fatias via setTimeout, atributo exato igual), breadcrumb\n   leve em localStorage (ultima tela/acao/dia/contadores + banner se a sessao\n   anterior fechou sem sair limpo). aRe/tla/setView/saveAfterStep sao patches\n   L5 fora do helper. Historico v16: store tipado onde o marcador v15 e caro + catalogo plain\n   liberado. Medido (V8): marcador delta v15 custa ~35 B/jogador incremental\n   (3,8 MB/107k) e ja e o minimo save-safe (ref:1/version/source/rating);\n   trocar por slot/shared economiza isso mas quebra save/GPa/versao ou exige\n   injecao em todo caminho de serializacao. O catalogo real do mod ja e\n   binario tipado (mobile-profiles.mjs, Proxy+bytes): duplicar os valores\n   fora da regiao num store novo + Map custa MAIS que o marcador. Por isso o\n   store tipado entra so onde ele ganha: (1) marcador caro (full:1 sem\n   catalogo/newgen ou delta com >=8 chaves) vira lanes tipadas + marcador\n   slim, com o save injetando o marcador v15 exato (delta ou full) no\n   savePreps; (2) catalogo abilityProfiles em objetos plain (sem binario)\n   vira lanes tipadas + entrada slim com slot, dya/fb materializam; (3)\n   catalogo behaviours plain e liberado apos anexar behaviour a todos\n   (nova carreira/aplicar mod recarregam, como o world.players da v13).\n   Float/fora de faixa nao entra no store: fica marcador v15. */\nconst __wlfX=(()=>{let cache=new WeakMap(),cachePrev=new WeakMap();const ids=new WeakMap();\nconst saveMemo=new Map();let deferredCount=0,pendingState=null,pendingTimer=0;\nlet catalogSlimTried=!1,behavioursTried=!1;const compactFailed=new Set();\nfunction rotateCache(){if(!cacheCount)return;cachePrev=cache;cache=new WeakMap();cacheCount=0}\nlet tierMode="region",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nlet catalogSlimmed=!1,behavioursFreed=!1;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nconst intLane=v=>Number.isInteger(v)&&v>=1&&v<=100;\n/* ---- store tipado generico (lanes do desenho: 24+9+mascaras+rating/refAge) ---- */\nfunction makeStore(){let cap=1024,n=0;const free=[];\n let vals=new Uint8Array(cap*24),comps=new Uint8Array(cap*9),\n  maskV=new Uint32Array(cap),maskC=new Uint16Array(cap),\n  rating=new Uint8Array(cap),refAge=new Uint8Array(cap),refAgeHas=new Uint8Array(cap);\n function grow(){const c2=cap*2;\n  const nv=new Uint8Array(c2*24);nv.set(vals);vals=nv;\n  const nc=new Uint8Array(c2*9);nc.set(comps);comps=nc;\n  const nmv=new Uint32Array(c2);nmv.set(maskV);maskV=nmv;\n  const nmc=new Uint16Array(c2);nmc.set(maskC);maskC=nmc;\n  const nr=new Uint8Array(c2);nr.set(rating);rating=nr;\n  const na=new Uint8Array(c2);na.set(refAge);refAge=na;\n  const nah=new Uint8Array(c2);nah.set(refAgeHas);refAgeHas=nah;cap=c2}\n function eligible(p){if(!p||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n  if(!intLane(p.rating))return!1;\n  if(p.referenceAge!==void 0&&!(Number.isInteger(p.referenceAge)&&p.referenceAge>=0&&p.referenceAge<=255))return!1;\n  for(const k of Object.keys(p))\n   if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n  for(const k of Object.keys(p.values))if(!_y.includes(k)||!intLane(p.values[k]))return!1;\n  if(p.components)for(const k of Object.keys(p.components))\n   if(!XD.includes(k)||!intLane(p.components[k]))return!1;\n  return!0}\n function write(slot,p){maskV[slot]=0;maskC[slot]=0;\n  _y.forEach((k,j)=>{const v=p.values[k];\n   if(v!==void 0){vals[slot*24+j]=v;maskV[slot]|=1<<j}});\n  XD.forEach((k,j)=>{const v=p.components?.[k];\n   if(v!==void 0){comps[slot*9+j]=v;maskC[slot]|=1<<j}});\n  rating[slot]=p.rating;\n  refAgeHas[slot]=p.referenceAge!==void 0?1:0;\n  refAge[slot]=p.referenceAge??0}\n function alloc(p,slot){if(!eligible(p))return-1;\n  if(slot===void 0||slot<0){slot=free.length?free.pop():n++;\n   if(slot>=cap)grow()}\n  write(slot,p);return slot}\n function materialize(slot,ratingOverride,refAgeOverride){\n  if(slot===void 0||slot<0||slot>=n)return;\n  const values={};_y.forEach((k,j)=>{if(maskV[slot]>>j&1)values[k]=vals[slot*24+j]});\n  const c={version:2,source:"wlf",\n   rating:ratingOverride!==void 0?ratingOverride:rating[slot],values};\n  if(maskC[slot]){const components={};\n   XD.forEach((k,j)=>{if(maskC[slot]>>j&1)components[k]=comps[slot*9+j]});\n   c.components=components}\n  const ra=refAgeOverride!==void 0?refAgeOverride:\n   refAgeHas[slot]?refAge[slot]:void 0;\n  if(ra!==void 0)c.referenceAge=ra;\n  return c}\n return{eligible,alloc,materialize,\n  release(slot){if(slot>=0&&slot<n)free.push(slot)},\n  reset(){n=0;free.length=0},\n  size:()=>n,bytes:()=>vals.byteLength+comps.byteLength+maskV.byteLength+\n   maskC.byteLength+rating.byteLength+refAge.byteLength+refAgeHas.byteLength}}\nconst PStore=makeStore(),CStore=makeStore();\nconst playerIdx=new Map();\nfunction releasePlayer(id){const s=playerIdx.get(id);\n if(s!==void 0){playerIdx.delete(id);saveMemo.delete(s);PStore.release(s)}}\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction catSlot(id){try{const e=md().abilityProfiles?.players?.[id];\n  const s=e?.abilityProfile?.slot;\n  return Number.isInteger(s)?s:void 0}catch{return}}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p)||cachePrev.get(p);if(hit)return hit}\n let full;\n if(Number.isInteger(p.slot))full=CStore.materialize(p.slot,p.rating);\n if(!full&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&playerIdx.has(id))\n  full=PStore.materialize(playerIdx.get(id),p.rating,p.referenceAge);\n if(!full&&catalogSlimmed){const s=catSlot(id);\n  if(s!==void 0){const base=CStore.materialize(s);\n   if(base){const values={...base.values,...p.values};\n    for(const k of p.dropV||[])delete values[k];\n    const components={...base.components,...p.components};\n    for(const k of p.dropC||[])delete components[k];\n    full={version:2,source:"wlf",rating:p.rating,values};\n    if(Object.keys(components).length)full.components=components;\n    if(p.referenceAge!==void 0)full.referenceAge=p.referenceAge}}}\n if(!full){try{full=J_n(id,p,md().abilityProfiles)}catch{}}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192)rotateCache(),cacheCount=1;\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n if(Number.isInteger(p.slot))return CStore.materialize(p.slot,p.rating);\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction catEntry(id,entry){const s=entry?.abilityProfile?.slot;\n if(!Number.isInteger(s))return entry;\n const full=CStore.materialize(s,entry.abilityProfile.rating);\n return full?{...entry,abilityProfile:full}:entry}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction markerFor(player,p,cat){const marker={ref:1,version:2,source:"wlf",\n  rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n return marker}\nfunction storeExpensive(player,p,marker){\n const keys=Object.keys(marker.values||{}).length+\n  Object.keys(marker.components||{}).length;\n if(marker.full!==1&&keys<8)return null;\n if(!PStore.eligible(p))return null;\n const slot=PStore.alloc(p,playerIdx.get(player.id));\n if(slot<0)return null;\n saveMemo.delete(slot);\n const slim={ref:1,version:2,source:"wlf",rating:p.rating};\n if(p.referenceAge!==void 0)slim.referenceAge=p.referenceAge;\n if(!sameProfile(PStore.materialize(slot),p)){\n  if(!playerIdx.has(player.id))PStore.release(slot);return null}\n playerIdx.set(player.id,slot);\n return slim}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker=markerFor(player,p,cat);\n const slim=storeExpensive(player,p,marker);\n if(slim){ids.set(slim,player.id);player.abilityProfile=slim;return!0}\n releasePlayer(player.id);\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n releasePlayer(player.id);\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction saveMarker(id){const slot=playerIdx.get(id);\n if(slot===void 0)return;\n let m=saveMemo.get(slot);\n if(!m){const p=PStore.materialize(slot);if(!p)return;\n  let cat;try{cat=dya(id)?.abilityProfile}catch{}\n  if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n  m=markerFor({id},p,cat);saveMemo.set(slot,m)}\n return{...m,...m.values?{values:{...m.values}}:{},\n  ...m.components?{components:{...m.components}}:{},\n  ...m.dropV?{dropV:[...m.dropV]}:{},...m.dropC?{dropC:[...m.dropC]}:{}}}\nfunction isStoredMarker(p){return isRef(p)&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&\n ids.get(p)!==void 0&&playerIdx.has(ids.get(p))}\nfunction savePlayer(f,careerHistory){\n if(isStoredMarker(f.abilityProfile)){\n  const m=saveMarker(f.id);\n  if(m)return{...f,abilityProfile:m,\n   ...(careerHistory!==void 0?{careerHistory}:{})}}\n return careerHistory!==void 0?{...f,careerHistory}:f}\nfunction saveField(k,h,qje){\n if(k==="careerHistory"&&Array.isArray(h)&&h.length)return qje(h);\n if(k==="abilityProfile"&&isStoredMarker(h)){\n  const m=saveMarker(ids.get(h));if(m)return m}\n return h}\nfunction plainPlayers(obj){try{\n  if(!obj||typeof obj!=="object"||Array.isArray(obj))return!1;\n  let first;for(const k in obj){first=k;break}\n  if(first===void 0)return!1;\n  const d=Object.getOwnPropertyDescriptor(obj,first);\n  return !!d&&typeof d.value==="object"&&d.value!==null}catch{return!1}}\nfunction slimCatalog(){if(catalogSlimmed||catalogSlimTried||!gate())return 0;\n let cat;try{cat=md().abilityProfiles}catch{return 0}\n if(!cat||cat.version!==1)return 0;\n if(!plainPlayers(cat.players)){catalogSlimTried=!0;return 0}\n try{const sample=Object.keys(cat.players)[0];\n  if(typeof scores==="function"&&scores(cat,sample)){catalogSlimTried=!0;return 0}}catch{}\n try{LFo()}catch{}\n let slimmed=0;\n for(const[id,entry]of Object.entries(cat.players)){\n  const p=entry?.abilityProfile;\n  if(!p||Number.isInteger(p.slot))continue;\n  const slot=CStore.alloc(p);\n  if(slot<0)continue;\n  entry.abilityProfile={ref:1,version:2,source:"wlf",rating:p.rating,slot};\n  slimmed++}\n if(slimmed){catalogSlimmed=!0;globalThis.__wlfCatalogFreed=1}\n return slimmed}\nlet behStore=null;\nfunction freeBehaviours(){if(behavioursFreed||behavioursTried||!gate())return 0;\n let beh;try{beh=md().behaviours}catch{return 0}\n if(!beh||beh.version!==1)return 0;\n if(!plainPlayers(beh.players)){behavioursTried=!0;return 0}\n const ids=Object.keys(beh.players).sort();\n const lanes=new Int16Array(ids.length*4),mask=new Uint8Array(ids.length);\n const KEYS=["shot","takeOn","longPass","cross"];\n ids.forEach((id,i)=>{let b;try{b=$9o(beh.players[id])}catch{}\n  if(!b)return;\n  KEYS.forEach((k,j)=>{if(b[k]!==void 0){\n   lanes[i*4+j]=Math.round(b[k]*1e3);mask[i]|=1<<j}})});\n behStore={ids,lanes,mask};\n beh.players={};behavioursFreed=!0;globalThis.__wlfCatalogFreed=1;\n return ids.length}\nfunction attachBehaviour(player){if(!behStore||player.behaviour)return player;\n const{ids,lanes,mask}=behStore;\n let lo=0,hi=ids.length-1;\n while(lo<=hi){const mid=(lo+hi)>>1;\n  if(ids[mid]===player.id){\n   if(mask[mid]){const b={},KEYS=["shot","takeOn","longPass","cross"];\n    KEYS.forEach((k,j)=>{if(mask[mid]>>j&1)b[k]=lanes[mid*4+j]/1e3});\n    player.behaviour=b}\n   return player}\n  if(ids[mid]<player.id)lo=mid+1;else hi=mid-1}\n return player}\nfunction freePacks(store){try{\n  const seen=new Set();\n  const clear=(obj,key)=>{try{const t=obj?.[key];\n    if(t&&typeof t==="object"&&!seen.has(t)){seen.add(t);\n     if(plainPlayers(t.players))t.players={}}}catch{}};\n  const worlds=[];\n  try{worlds.push(store?.activeMods?.().merged?.world)}catch{}\n  for(const p of store?.modPacks||[])worlds.push(p?.world,p);\n  worlds.push(store?.ownWorldFiles);\n  let cat;try{cat=md().abilityProfiles}catch{}\n  for(const w of worlds){if(!w||typeof w!=="object")continue;\n   clear(w,"behaviours");\n   if(catalogSlimmed&&w.abilityProfiles&&w.abilityProfiles!==cat)\n    clear(w,"abilityProfiles")}\n }catch{}}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweep(state,budget=12000){if(!state?.teams||!state?.playersMap||!gate())return null;\n let left=budget,deferred=0;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,deferred:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour&&(inTier||keep.has(player.id)))try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(isRef(player.abilityProfile)){const mk=player.abilityProfile;\n   const kk=Object.keys(mk.values||{}).length+Object.keys(mk.components||{}).length;\n   if((mk.full===1||kk>=8)&&!playerIdx.has(player.id)&&!compactFailed.has(player.id)){\n    if(left>0){left--;const full=expand(player.id,mk,!1);\n     if(full){const slim=storeExpensive(player,full,mk);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}\n      else compactFailed.add(player.id)}\n     else compactFailed.add(player.id)}\n    else deferred++}}\n  else if(player.abilityProfile&&!compactFailed.has(player.id)){\n   if(left>0){left--;if(compact(player))st.compacted++;\n    else compactFailed.add(player.id)}else deferred++}\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n st.deferred=deferred;deferredCount=deferred;\n if(!deferred){st.catalogSlimmed=slimCatalog();st.behavioursFreed=freeBehaviours()}\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n if(deferred)scheduleDeferred(state);\n return st}\nfunction loadPlayers(state,catalogFn){\n playerIdx.clear();PStore.reset();saveMemo.clear();\n cache=new WeakMap();cachePrev=new WeakMap();cacheCount=0;\n let left=12000,deferred=0;\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,load:!0,deferred:0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour&&(inTier||keep.has(player.id)))try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){\n    const marker=player.abilityProfile;\n    const keys=Object.keys(marker.values||{}).length+\n     Object.keys(marker.components||{}).length;\n    if((marker.full===1||keys>=8)&&!compactFailed.has(player.id)){\n     if(left<=0){deferred++;st.markers++;return}\n     left--;\n     const full=expand(player.id,marker,!1);\n     if(full){const slim=storeExpensive(player,full,marker);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}\n      else compactFailed.add(player.id)}\n     else compactFailed.add(player.id)}\n    st.markers++;return}\n   let full;\n   if(catalogSlimmed)full=expand(player.id,player.abilityProfile,!1);\n   else{try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n    if(!full)full=fullRef(player.abilityProfile)}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&left>0){left--;\n   if(compact(player))st.compacted++;else if(player.abilityProfile)st.keptFull++}\n  else if(mobile&&country&&!inTier&&!keep.has(player.id)&&\n   player.abilityProfile&&!isRef(player.abilityProfile)){deferred++;st.keptFull++}\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile)){st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n st.deferred=deferred;deferredCount=deferred;\n if(mobile&&country){if(!deferred){st.catalogSlimmed=slimCatalog();\n   st.behavioursFreed=freeBehaviours()}\n  lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n  if(deferred)scheduleDeferred(state)}\n crumbEvent(state,"load");\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\n\nfunction scheduleDeferred(state){pendingState=state;\n if(pendingTimer||typeof setTimeout!=="function")return;\n pendingTimer=setTimeout(()=>{pendingTimer=0;\n  if(!pendingState||deferredCount<=0)return;\n  const v=pendingState.currentView;\n  if(v==="MAIN_MENU"||v==="NEW_GAME"){scheduleDeferred(pendingState);return}\n  sweep(pendingState,4000)},600)}\n/* ---- breadcrumb leve L5: localStorage, so eventos, try/catch em tudo ---- */\nconst CRUMB_KEY="wlf:crumb:v1";let crumb=null,crumbEvicts=0;\nfunction crumbSave(){try{if(!crumb)return;let t=JSON.stringify(crumb);\n if(t.length>1000)t=JSON.stringify({...crumb,ring:[]});\n localStorage.setItem(CRUMB_KEY,t)}catch{}}\nfunction crumbSnap(state,act){const st=lastStats||{};\n return{view:state?.currentView||crumb?.last?.view||"?",act,\n  date:state?.calendarDate||crumb?.last?.date||null,\n  season:state?.seasonYear??crumb?.last?.season??null,ts:Date.now(),\n  markers:st.markers??null,stored:playerIdx.size,cache:cacheCount,\n  deferred:deferredCount,evicts:crumbEvicts,\n  imgs:typeof document!=="undefined"?document.images?.length??null:null}}\nfunction crumbEvent(state,act){try{if(!crumb)return;\n  crumb.last=crumbSnap(state,act);crumb.clean=!1;\n  crumb.ring=[...(crumb.ring||[]),{view:crumb.last.view,act,\n   date:crumb.last.date,ts:crumb.last.ts}].slice(-8);\n  crumbSave()}catch{}}\nfunction crumbBanner(prev){try{\n  if(typeof document==="undefined"||!document.body)return;\n  if(document.getElementById("wlf-crumb"))return;\n  const d=document.createElement("div");d.id="wlf-crumb";\n  d.style.cssText="position:fixed;left:8px;right:8px;bottom:8px;z-index:99999;"+\n   "background:#1c1c22;color:#fff;border:1px solid #555;border-radius:10px;"+\n   "padding:10px 12px;font:13px system-ui,sans-serif";\n  const l=prev.last||{};\n  d.textContent=`Fechou sem sair limpo: tela ${l.view||"?"}, dia ${l.date||"?"} `+\n   `temporada ${l.season??"?"}, ação ${l.act||"?"}, ${l.markers??"?"} marcadores, `+\n   `${l.cache??"?"} expandidos em cache, ${l.deferred??0} compactações pendentes, `+\n   `boot nº ${prev.boots}. `;\n  const b=document.createElement("button");b.textContent="OK";\n  b.onclick=()=>{try{crumb.ack=prev.boots;crumbSave()}catch{}d.remove()};\n  d.append(b);document.body.append(d)}catch{}}\nfunction crumbInit(){try{\n  if(typeof localStorage==="undefined")return;\n  let prev=null;try{prev=JSON.parse(localStorage.getItem(CRUMB_KEY)||"null")}catch{}\n  const crashed=prev&&prev.clean===!1&&prev.boots>=1&&prev.ack!==prev.boots;\n  crumb={boots:(prev?.boots||0)+1,clean:!1,last:prev?.last||null,\n   ring:prev?.ring||[],ack:prev?.ack||0};\n  crumbSave();\n  if(typeof addEventListener==="function"){\n   addEventListener("pagehide",()=>{try{crumb.clean=!0;crumbSave()}catch{}});\n   addEventListener("visibilitychange",()=>{try{\n     if(document.visibilityState==="hidden"){crumb.clean=!0;crumbSave()}\n     else{crumb.clean=!1;crumbSave()}}catch{}});\n   addEventListener("wlf:save",e=>crumbEvent(null,"save:"+(e?.detail?.phase||"?")))}\n  if(crashed&&typeof setTimeout==="function"){\n   setTimeout(()=>crumbBanner(prev),1500);\n   setTimeout(()=>crumbBanner(prev),5000)}\n }catch{}}\ncrumbInit();\nconst api={isRef,fullRef,expand,prof,profOf,catEntry,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,savePlayer,saveField,saveMarker,\n release:player=>releasePlayer(player?.id),slimCatalog,freeBehaviours,freePacks,\n attachBehaviour,\n clearCache(){/* L5: evict de navegacao nao limpa; teto e a rotacao */},\n crumbView:(view,state)=>crumbEvent(state,"view:"+view),\n crumbDay:state=>crumbEvent(state,"dia"),\n crumbEvict:()=>{crumbEvicts++},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode,\n storeStats:()=>({playerSlots:PStore.size(),catalogSlots:CStore.size(),\n  playerIdx:playerIdx.size,catalogSlimmed,behavioursFreed,cacheCount,deferredCount,\n  bytes:PStore.bytes()+CStore.bytes()})};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM', 1]]
MAIN_PATCHES = MAIN_PATCHES + ENXUTA_PATCHES_L6


# ===== WLF v20 Criacao L7 (ver docstring) =====
ENXUTA_PATCHES_L1[0][0].append('/* WLF enxuta v20 (L7 criacao: sweep/load nunca derrubam o jogo;\n   erro da enxuta vai p/ breadcrumb e a criacao segue com perfil cheio;\n   fatias deferred menores). Historico v17 (L5 fechamento rapido sobre v16): cache de expandidos em\n   duas geracoes sem wipe (clearCache de navegacao nao limpa; teto=rotacao), saveMarker\n   memoizado por slot, compactacao/store no load e no sweep com orcamento\n   fatiado (resto em fatias via setTimeout, atributo exato igual), breadcrumb\n   leve em localStorage (ultima tela/acao/dia/contadores + banner se a sessao\n   anterior fechou sem sair limpo). aRe/tla/setView/saveAfterStep sao patches\n   L5 fora do helper. Historico v16: store tipado onde o marcador v15 e caro + catalogo plain\n   liberado. Medido (V8): marcador delta v15 custa ~35 B/jogador incremental\n   (3,8 MB/107k) e ja e o minimo save-safe (ref:1/version/source/rating);\n   trocar por slot/shared economiza isso mas quebra save/GPa/versao ou exige\n   injecao em todo caminho de serializacao. O catalogo real do mod ja e\n   binario tipado (mobile-profiles.mjs, Proxy+bytes): duplicar os valores\n   fora da regiao num store novo + Map custa MAIS que o marcador. Por isso o\n   store tipado entra so onde ele ganha: (1) marcador caro (full:1 sem\n   catalogo/newgen ou delta com >=8 chaves) vira lanes tipadas + marcador\n   slim, com o save injetando o marcador v15 exato (delta ou full) no\n   savePreps; (2) catalogo abilityProfiles em objetos plain (sem binario)\n   vira lanes tipadas + entrada slim com slot, dya/fb materializam; (3)\n   catalogo behaviours plain e liberado apos anexar behaviour a todos\n   (nova carreira/aplicar mod recarregam, como o world.players da v13).\n   Float/fora de faixa nao entra no store: fica marcador v15. */\nconst __wlfX=(()=>{let cache=new WeakMap(),cachePrev=new WeakMap();const ids=new WeakMap();\nconst saveMemo=new Map();let deferredCount=0,pendingState=null,pendingTimer=0;\nlet catalogSlimTried=!1,behavioursTried=!1;const compactFailed=new Set();\nfunction rotateCache(){if(!cacheCount)return;cachePrev=cache;cache=new WeakMap();cacheCount=0}\nlet tierMode="region",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nlet catalogSlimmed=!1,behavioursFreed=!1;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nconst intLane=v=>Number.isInteger(v)&&v>=1&&v<=100;\n/* ---- store tipado generico (lanes do desenho: 24+9+mascaras+rating/refAge) ---- */\nfunction makeStore(){let cap=1024,n=0;const free=[];\n let vals=new Uint8Array(cap*24),comps=new Uint8Array(cap*9),\n  maskV=new Uint32Array(cap),maskC=new Uint16Array(cap),\n  rating=new Uint8Array(cap),refAge=new Uint8Array(cap),refAgeHas=new Uint8Array(cap);\n function grow(){const c2=cap*2;\n  const nv=new Uint8Array(c2*24);nv.set(vals);vals=nv;\n  const nc=new Uint8Array(c2*9);nc.set(comps);comps=nc;\n  const nmv=new Uint32Array(c2);nmv.set(maskV);maskV=nmv;\n  const nmc=new Uint16Array(c2);nmc.set(maskC);maskC=nmc;\n  const nr=new Uint8Array(c2);nr.set(rating);rating=nr;\n  const na=new Uint8Array(c2);na.set(refAge);refAge=na;\n  const nah=new Uint8Array(c2);nah.set(refAgeHas);refAgeHas=nah;cap=c2}\n function eligible(p){if(!p||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n  if(!intLane(p.rating))return!1;\n  if(p.referenceAge!==void 0&&!(Number.isInteger(p.referenceAge)&&p.referenceAge>=0&&p.referenceAge<=255))return!1;\n  for(const k of Object.keys(p))\n   if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n  for(const k of Object.keys(p.values))if(!_y.includes(k)||!intLane(p.values[k]))return!1;\n  if(p.components)for(const k of Object.keys(p.components))\n   if(!XD.includes(k)||!intLane(p.components[k]))return!1;\n  return!0}\n function write(slot,p){maskV[slot]=0;maskC[slot]=0;\n  _y.forEach((k,j)=>{const v=p.values[k];\n   if(v!==void 0){vals[slot*24+j]=v;maskV[slot]|=1<<j}});\n  XD.forEach((k,j)=>{const v=p.components?.[k];\n   if(v!==void 0){comps[slot*9+j]=v;maskC[slot]|=1<<j}});\n  rating[slot]=p.rating;\n  refAgeHas[slot]=p.referenceAge!==void 0?1:0;\n  refAge[slot]=p.referenceAge??0}\n function alloc(p,slot){if(!eligible(p))return-1;\n  if(slot===void 0||slot<0){slot=free.length?free.pop():n++;\n   if(slot>=cap)grow()}\n  write(slot,p);return slot}\n function materialize(slot,ratingOverride,refAgeOverride){\n  if(slot===void 0||slot<0||slot>=n)return;\n  const values={};_y.forEach((k,j)=>{if(maskV[slot]>>j&1)values[k]=vals[slot*24+j]});\n  const c={version:2,source:"wlf",\n   rating:ratingOverride!==void 0?ratingOverride:rating[slot],values};\n  if(maskC[slot]){const components={};\n   XD.forEach((k,j)=>{if(maskC[slot]>>j&1)components[k]=comps[slot*9+j]});\n   c.components=components}\n  const ra=refAgeOverride!==void 0?refAgeOverride:\n   refAgeHas[slot]?refAge[slot]:void 0;\n  if(ra!==void 0)c.referenceAge=ra;\n  return c}\n return{eligible,alloc,materialize,\n  release(slot){if(slot>=0&&slot<n)free.push(slot)},\n  reset(){n=0;free.length=0},\n  size:()=>n,bytes:()=>vals.byteLength+comps.byteLength+maskV.byteLength+\n   maskC.byteLength+rating.byteLength+refAge.byteLength+refAgeHas.byteLength}}\nconst PStore=makeStore(),CStore=makeStore();\nconst playerIdx=new Map();\nfunction releasePlayer(id){const s=playerIdx.get(id);\n if(s!==void 0){playerIdx.delete(id);saveMemo.delete(s);PStore.release(s)}}\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction catSlot(id){try{const e=md().abilityProfiles?.players?.[id];\n  const s=e?.abilityProfile?.slot;\n  return Number.isInteger(s)?s:void 0}catch{return}}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p)||cachePrev.get(p);if(hit)return hit}\n let full;\n if(Number.isInteger(p.slot))full=CStore.materialize(p.slot,p.rating);\n if(!full&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&playerIdx.has(id))\n  full=PStore.materialize(playerIdx.get(id),p.rating,p.referenceAge);\n if(!full&&catalogSlimmed){const s=catSlot(id);\n  if(s!==void 0){const base=CStore.materialize(s);\n   if(base){const values={...base.values,...p.values};\n    for(const k of p.dropV||[])delete values[k];\n    const components={...base.components,...p.components};\n    for(const k of p.dropC||[])delete components[k];\n    full={version:2,source:"wlf",rating:p.rating,values};\n    if(Object.keys(components).length)full.components=components;\n    if(p.referenceAge!==void 0)full.referenceAge=p.referenceAge}}}\n if(!full){try{full=J_n(id,p,md().abilityProfiles)}catch{}}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192)rotateCache(),cacheCount=1;\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n if(Number.isInteger(p.slot))return CStore.materialize(p.slot,p.rating);\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction catEntry(id,entry){const s=entry?.abilityProfile?.slot;\n if(!Number.isInteger(s))return entry;\n const full=CStore.materialize(s,entry.abilityProfile.rating);\n return full?{...entry,abilityProfile:full}:entry}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction markerFor(player,p,cat){const marker={ref:1,version:2,source:"wlf",\n  rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n return marker}\nfunction storeExpensive(player,p,marker){\n const keys=Object.keys(marker.values||{}).length+\n  Object.keys(marker.components||{}).length;\n if(marker.full!==1&&keys<8)return null;\n if(!PStore.eligible(p))return null;\n const slot=PStore.alloc(p,playerIdx.get(player.id));\n if(slot<0)return null;\n saveMemo.delete(slot);\n const slim={ref:1,version:2,source:"wlf",rating:p.rating};\n if(p.referenceAge!==void 0)slim.referenceAge=p.referenceAge;\n if(!sameProfile(PStore.materialize(slot),p)){\n  if(!playerIdx.has(player.id))PStore.release(slot);return null}\n playerIdx.set(player.id,slot);\n return slim}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker=markerFor(player,p,cat);\n const slim=storeExpensive(player,p,marker);\n if(slim){ids.set(slim,player.id);player.abilityProfile=slim;return!0}\n releasePlayer(player.id);\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n releasePlayer(player.id);\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction saveMarker(id){const slot=playerIdx.get(id);\n if(slot===void 0)return;\n let m=saveMemo.get(slot);\n if(!m){const p=PStore.materialize(slot);if(!p)return;\n  let cat;try{cat=dya(id)?.abilityProfile}catch{}\n  if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n  m=markerFor({id},p,cat);saveMemo.set(slot,m)}\n return{...m,...m.values?{values:{...m.values}}:{},\n  ...m.components?{components:{...m.components}}:{},\n  ...m.dropV?{dropV:[...m.dropV]}:{},...m.dropC?{dropC:[...m.dropC]}:{}}}\nfunction isStoredMarker(p){return isRef(p)&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&\n ids.get(p)!==void 0&&playerIdx.has(ids.get(p))}\nfunction savePlayer(f,careerHistory){\n if(isStoredMarker(f.abilityProfile)){\n  const m=saveMarker(f.id);\n  if(m)return{...f,abilityProfile:m,\n   ...(careerHistory!==void 0?{careerHistory}:{})}}\n return careerHistory!==void 0?{...f,careerHistory}:f}\nfunction saveField(k,h,qje){\n if(k==="careerHistory"&&Array.isArray(h)&&h.length)return qje(h);\n if(k==="abilityProfile"&&isStoredMarker(h)){\n  const m=saveMarker(ids.get(h));if(m)return m}\n return h}\nfunction plainPlayers(obj){try{\n  if(!obj||typeof obj!=="object"||Array.isArray(obj))return!1;\n  let first;for(const k in obj){first=k;break}\n  if(first===void 0)return!1;\n  const d=Object.getOwnPropertyDescriptor(obj,first);\n  return !!d&&typeof d.value==="object"&&d.value!==null}catch{return!1}}\nfunction slimCatalog(){if(catalogSlimmed||catalogSlimTried||!gate())return 0;\n let cat;try{cat=md().abilityProfiles}catch{return 0}\n if(!cat||cat.version!==1)return 0;\n if(!plainPlayers(cat.players)){catalogSlimTried=!0;return 0}\n try{const sample=Object.keys(cat.players)[0];\n  if(typeof scores==="function"&&scores(cat,sample)){catalogSlimTried=!0;return 0}}catch{}\n try{LFo()}catch{}\n let slimmed=0;\n for(const[id,entry]of Object.entries(cat.players)){\n  const p=entry?.abilityProfile;\n  if(!p||Number.isInteger(p.slot))continue;\n  const slot=CStore.alloc(p);\n  if(slot<0)continue;\n  entry.abilityProfile={ref:1,version:2,source:"wlf",rating:p.rating,slot};\n  slimmed++}\n if(slimmed){catalogSlimmed=!0;globalThis.__wlfCatalogFreed=1}\n return slimmed}\nlet behStore=null;\nfunction freeBehaviours(){if(behavioursFreed||behavioursTried||!gate())return 0;\n let beh;try{beh=md().behaviours}catch{return 0}\n if(!beh||beh.version!==1)return 0;\n if(!plainPlayers(beh.players)){behavioursTried=!0;return 0}\n const ids=Object.keys(beh.players).sort();\n const lanes=new Int16Array(ids.length*4),mask=new Uint8Array(ids.length);\n const KEYS=["shot","takeOn","longPass","cross"];\n ids.forEach((id,i)=>{let b;try{b=$9o(beh.players[id])}catch{}\n  if(!b)return;\n  KEYS.forEach((k,j)=>{if(b[k]!==void 0){\n   lanes[i*4+j]=Math.round(b[k]*1e3);mask[i]|=1<<j}})});\n behStore={ids,lanes,mask};\n beh.players={};behavioursFreed=!0;globalThis.__wlfCatalogFreed=1;\n return ids.length}\nfunction attachBehaviour(player){if(!behStore||player.behaviour)return player;\n const{ids,lanes,mask}=behStore;\n let lo=0,hi=ids.length-1;\n while(lo<=hi){const mid=(lo+hi)>>1;\n  if(ids[mid]===player.id){\n   if(mask[mid]){const b={},KEYS=["shot","takeOn","longPass","cross"];\n    KEYS.forEach((k,j)=>{if(mask[mid]>>j&1)b[k]=lanes[mid*4+j]/1e3});\n    player.behaviour=b}\n   return player}\n  if(ids[mid]<player.id)lo=mid+1;else hi=mid-1}\n return player}\nfunction freePacks(store){try{\n  const seen=new Set();\n  const clear=(obj,key)=>{try{const t=obj?.[key];\n    if(t&&typeof t==="object"&&!seen.has(t)){seen.add(t);\n     if(plainPlayers(t.players))t.players={}}}catch{}};\n  const worlds=[];\n  try{worlds.push(store?.activeMods?.().merged?.world)}catch{}\n  for(const p of store?.modPacks||[])worlds.push(p?.world,p);\n  worlds.push(store?.ownWorldFiles);\n  let cat;try{cat=md().abilityProfiles}catch{}\n  for(const w of worlds){if(!w||typeof w!=="object")continue;\n   clear(w,"behaviours");\n   if(catalogSlimmed&&w.abilityProfiles&&w.abilityProfiles!==cat)\n    clear(w,"abilityProfiles")}\n }catch{}}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweepInner(state,budget=4000){if(!state?.teams||!state?.playersMap||!gate())return null;\n let left=budget,deferred=0;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,deferred:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour&&(inTier||keep.has(player.id)))try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(isRef(player.abilityProfile)){const mk=player.abilityProfile;\n   const kk=Object.keys(mk.values||{}).length+Object.keys(mk.components||{}).length;\n   if((mk.full===1||kk>=8)&&!playerIdx.has(player.id)&&!compactFailed.has(player.id)){\n    if(left>0){left--;const full=expand(player.id,mk,!1);\n     if(full){const slim=storeExpensive(player,full,mk);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}\n      else compactFailed.add(player.id)}\n     else compactFailed.add(player.id)}\n    else deferred++}}\n  else if(player.abilityProfile&&!compactFailed.has(player.id)){\n   if(left>0){left--;if(compact(player))st.compacted++;\n    else compactFailed.add(player.id)}else deferred++}\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n st.deferred=deferred;deferredCount=deferred;\n if(!deferred){st.catalogSlimmed=slimCatalog();st.behavioursFreed=freeBehaviours()}\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n if(deferred)scheduleDeferred(state);\n return st}\nfunction loadPlayersInner(state,catalogFn){\n playerIdx.clear();PStore.reset();saveMemo.clear();\n cache=new WeakMap();cachePrev=new WeakMap();cacheCount=0;\n let left=12000,deferred=0;\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,load:!0,deferred:0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour&&(inTier||keep.has(player.id)))try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){\n    const marker=player.abilityProfile;\n    const keys=Object.keys(marker.values||{}).length+\n     Object.keys(marker.components||{}).length;\n    if((marker.full===1||keys>=8)&&!compactFailed.has(player.id)){\n     if(left<=0){deferred++;st.markers++;return}\n     left--;\n     const full=expand(player.id,marker,!1);\n     if(full){const slim=storeExpensive(player,full,marker);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}\n      else compactFailed.add(player.id)}\n     else compactFailed.add(player.id)}\n    st.markers++;return}\n   let full;\n   if(catalogSlimmed)full=expand(player.id,player.abilityProfile,!1);\n   else{try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n    if(!full)full=fullRef(player.abilityProfile)}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&left>0){left--;\n   if(compact(player))st.compacted++;else if(player.abilityProfile)st.keptFull++}\n  else if(mobile&&country&&!inTier&&!keep.has(player.id)&&\n   player.abilityProfile&&!isRef(player.abilityProfile)){deferred++;st.keptFull++}\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile)){st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n st.deferred=deferred;deferredCount=deferred;\n if(mobile&&country){if(!deferred){st.catalogSlimmed=slimCatalog();\n   st.behavioursFreed=freeBehaviours()}\n  lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n  if(deferred)scheduleDeferred(state)}\n crumbEvent(state,"load");\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\n\nfunction recordErr(e,src){try{const m=String(e?.message||e).slice(0,220);\n globalThis.__wlfLastError=src+": "+m;\n if(crumb){crumb.err={src,msg:m,ts:Date.now()};crumbSave()}}catch{}}\nfunction sweep(state,budget){try{return sweepInner(state,budget)}\n catch(e){recordErr(e,"sweep");deferredCount=0;return null}}\nfunction loadPlayers(state,catalogFn){try{return loadPlayersInner(state,catalogFn)}\n catch(e){recordErr(e,"loadPlayers");return null}}\nfunction scheduleDeferred(state){pendingState=state;\n if(pendingTimer||typeof setTimeout!=="function")return;\n pendingTimer=setTimeout(()=>{pendingTimer=0;\n  if(!pendingState||deferredCount<=0)return;\n  const v=pendingState.currentView;\n  if(v==="MAIN_MENU"||v==="NEW_GAME"){scheduleDeferred(pendingState);return}\n  sweep(pendingState,2000)},900)}\n/* ---- breadcrumb leve L5: localStorage, so eventos, try/catch em tudo ---- */\nconst CRUMB_KEY="wlf:crumb:v1";let crumb=null,crumbEvicts=0;\nfunction crumbSave(){try{if(!crumb)return;let t=JSON.stringify(crumb);\n if(t.length>1000)t=JSON.stringify({...crumb,ring:[]});\n localStorage.setItem(CRUMB_KEY,t)}catch{}}\nfunction crumbSnap(state,act){const st=lastStats||{};\n return{view:state?.currentView||crumb?.last?.view||"?",act,\n  date:state?.calendarDate||crumb?.last?.date||null,\n  season:state?.seasonYear??crumb?.last?.season??null,ts:Date.now(),\n  markers:st.markers??null,stored:playerIdx.size,cache:cacheCount,\n  deferred:deferredCount,evicts:crumbEvicts,\n  imgs:typeof document!=="undefined"?document.images?.length??null:null}}\nfunction crumbEvent(state,act){try{if(!crumb)return;\n  crumb.last=crumbSnap(state,act);crumb.clean=!1;\n  crumb.ring=[...(crumb.ring||[]),{view:crumb.last.view,act,\n   date:crumb.last.date,ts:crumb.last.ts}].slice(-8);\n  crumbSave()}catch{}}\nfunction crumbBanner(prev){try{\n  if(typeof document==="undefined"||!document.body)return;\n  if(document.getElementById("wlf-crumb"))return;\n  const d=document.createElement("div");d.id="wlf-crumb";\n  d.style.cssText="position:fixed;left:8px;right:8px;bottom:8px;z-index:99999;"+\n   "background:#1c1c22;color:#fff;border:1px solid #555;border-radius:10px;"+\n   "padding:10px 12px;font:13px system-ui,sans-serif";\n  const l=prev.last||{};\n  d.textContent=`Fechou sem sair limpo: tela ${l.view||"?"}, dia ${l.date||"?"} `+\n   `temporada ${l.season??"?"}, ação ${l.act||"?"}, ${l.markers??"?"} marcadores, `+\n   `${l.cache??"?"} expandidos em cache, ${l.deferred??0} compactações pendentes, `+\n   `boot nº ${prev.boots}. `+(prev.err?`Erro: ${prev.err.src}: ${prev.err.msg} `:"");\n  const b=document.createElement("button");b.textContent="OK";\n  b.onclick=()=>{try{crumb.ack=prev.boots;crumbSave()}catch{}d.remove()};\n  d.append(b);document.body.append(d)}catch{}}\nfunction crumbInit(){try{\n  if(typeof localStorage==="undefined")return;\n  let prev=null;try{prev=JSON.parse(localStorage.getItem(CRUMB_KEY)||"null")}catch{}\n  const crashed=prev&&prev.clean===!1&&prev.boots>=1&&prev.ack!==prev.boots;\n  crumb={boots:(prev?.boots||0)+1,clean:!1,last:prev?.last||null,\n   ring:prev?.ring||[],ack:prev?.ack||0};\n  crumbSave();\n  if(typeof addEventListener==="function"){\n   addEventListener("pagehide",()=>{try{crumb.clean=!0;crumbSave()}catch{}});\n   addEventListener("visibilitychange",()=>{try{\n     if(document.visibilityState==="hidden"){crumb.clean=!0;crumbSave()}\n     else{crumb.clean=!1;crumbSave()}}catch{}});\n   addEventListener("wlf:save",e=>crumbEvent(null,"save:"+(e?.detail?.phase||"?")))}\n  if(crashed&&typeof setTimeout==="function"){\n   setTimeout(()=>crumbBanner(prev),1500);\n   setTimeout(()=>crumbBanner(prev),5000)}\n }catch{}}\ncrumbInit();\nconst api={isRef,fullRef,expand,prof,profOf,catEntry,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,savePlayer,saveField,saveMarker,\n release:player=>releasePlayer(player?.id),slimCatalog,freeBehaviours,freePacks,\n attachBehaviour,recordErr,\n clearCache(){/* L5: evict de navegacao nao limpa; teto e a rotacao */},\n crumbView:(view,state)=>crumbEvent(state,"view:"+view),\n crumbDay:state=>crumbEvent(state,"dia"),\n crumbEvict:()=>{crumbEvicts++},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode,\n storeStats:()=>({playerSlots:PStore.size(),catalogSlots:CStore.size(),\n  playerIdx:playerIdx.size,catalogSlimmed,behavioursFreed,cacheCount,deferredCount,\n  bytes:PStore.bytes()+CStore.bytes()})};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM')
ENXUTA_PATCHES_L7 = [[['/* WLF enxuta v17 (L5 fechamento rapido sobre v16): cache de expandidos em\n   duas geracoes sem wipe (clearCache de navegacao nao limpa; teto=rotacao), saveMarker\n   memoizado por slot, compactacao/store no load e no sweep com orcamento\n   fatiado (resto em fatias via setTimeout, atributo exato igual), breadcrumb\n   leve em localStorage (ultima tela/acao/dia/contadores + banner se a sessao\n   anterior fechou sem sair limpo). aRe/tla/setView/saveAfterStep sao patches\n   L5 fora do helper. Historico v16: store tipado onde o marcador v15 e caro + catalogo plain\n   liberado. Medido (V8): marcador delta v15 custa ~35 B/jogador incremental\n   (3,8 MB/107k) e ja e o minimo save-safe (ref:1/version/source/rating);\n   trocar por slot/shared economiza isso mas quebra save/GPa/versao ou exige\n   injecao em todo caminho de serializacao. O catalogo real do mod ja e\n   binario tipado (mobile-profiles.mjs, Proxy+bytes): duplicar os valores\n   fora da regiao num store novo + Map custa MAIS que o marcador. Por isso o\n   store tipado entra so onde ele ganha: (1) marcador caro (full:1 sem\n   catalogo/newgen ou delta com >=8 chaves) vira lanes tipadas + marcador\n   slim, com o save injetando o marcador v15 exato (delta ou full) no\n   savePreps; (2) catalogo abilityProfiles em objetos plain (sem binario)\n   vira lanes tipadas + entrada slim com slot, dya/fb materializam; (3)\n   catalogo behaviours plain e liberado apos anexar behaviour a todos\n   (nova carreira/aplicar mod recarregam, como o world.players da v13).\n   Float/fora de faixa nao entra no store: fica marcador v15. */\nconst __wlfX=(()=>{let cache=new WeakMap(),cachePrev=new WeakMap();const ids=new WeakMap();\nconst saveMemo=new Map();let deferredCount=0,pendingState=null,pendingTimer=0;\nlet catalogSlimTried=!1,behavioursTried=!1;const compactFailed=new Set();\nfunction rotateCache(){if(!cacheCount)return;cachePrev=cache;cache=new WeakMap();cacheCount=0}\nlet tierMode="region",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nlet catalogSlimmed=!1,behavioursFreed=!1;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nconst intLane=v=>Number.isInteger(v)&&v>=1&&v<=100;\n/* ---- store tipado generico (lanes do desenho: 24+9+mascaras+rating/refAge) ---- */\nfunction makeStore(){let cap=1024,n=0;const free=[];\n let vals=new Uint8Array(cap*24),comps=new Uint8Array(cap*9),\n  maskV=new Uint32Array(cap),maskC=new Uint16Array(cap),\n  rating=new Uint8Array(cap),refAge=new Uint8Array(cap),refAgeHas=new Uint8Array(cap);\n function grow(){const c2=cap*2;\n  const nv=new Uint8Array(c2*24);nv.set(vals);vals=nv;\n  const nc=new Uint8Array(c2*9);nc.set(comps);comps=nc;\n  const nmv=new Uint32Array(c2);nmv.set(maskV);maskV=nmv;\n  const nmc=new Uint16Array(c2);nmc.set(maskC);maskC=nmc;\n  const nr=new Uint8Array(c2);nr.set(rating);rating=nr;\n  const na=new Uint8Array(c2);na.set(refAge);refAge=na;\n  const nah=new Uint8Array(c2);nah.set(refAgeHas);refAgeHas=nah;cap=c2}\n function eligible(p){if(!p||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n  if(!intLane(p.rating))return!1;\n  if(p.referenceAge!==void 0&&!(Number.isInteger(p.referenceAge)&&p.referenceAge>=0&&p.referenceAge<=255))return!1;\n  for(const k of Object.keys(p))\n   if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n  for(const k of Object.keys(p.values))if(!_y.includes(k)||!intLane(p.values[k]))return!1;\n  if(p.components)for(const k of Object.keys(p.components))\n   if(!XD.includes(k)||!intLane(p.components[k]))return!1;\n  return!0}\n function write(slot,p){maskV[slot]=0;maskC[slot]=0;\n  _y.forEach((k,j)=>{const v=p.values[k];\n   if(v!==void 0){vals[slot*24+j]=v;maskV[slot]|=1<<j}});\n  XD.forEach((k,j)=>{const v=p.components?.[k];\n   if(v!==void 0){comps[slot*9+j]=v;maskC[slot]|=1<<j}});\n  rating[slot]=p.rating;\n  refAgeHas[slot]=p.referenceAge!==void 0?1:0;\n  refAge[slot]=p.referenceAge??0}\n function alloc(p,slot){if(!eligible(p))return-1;\n  if(slot===void 0||slot<0){slot=free.length?free.pop():n++;\n   if(slot>=cap)grow()}\n  write(slot,p);return slot}\n function materialize(slot,ratingOverride,refAgeOverride){\n  if(slot===void 0||slot<0||slot>=n)return;\n  const values={};_y.forEach((k,j)=>{if(maskV[slot]>>j&1)values[k]=vals[slot*24+j]});\n  const c={version:2,source:"wlf",\n   rating:ratingOverride!==void 0?ratingOverride:rating[slot],values};\n  if(maskC[slot]){const components={};\n   XD.forEach((k,j)=>{if(maskC[slot]>>j&1)components[k]=comps[slot*9+j]});\n   c.components=components}\n  const ra=refAgeOverride!==void 0?refAgeOverride:\n   refAgeHas[slot]?refAge[slot]:void 0;\n  if(ra!==void 0)c.referenceAge=ra;\n  return c}\n return{eligible,alloc,materialize,\n  release(slot){if(slot>=0&&slot<n)free.push(slot)},\n  reset(){n=0;free.length=0},\n  size:()=>n,bytes:()=>vals.byteLength+comps.byteLength+maskV.byteLength+\n   maskC.byteLength+rating.byteLength+refAge.byteLength+refAgeHas.byteLength}}\nconst PStore=makeStore(),CStore=makeStore();\nconst playerIdx=new Map();\nfunction releasePlayer(id){const s=playerIdx.get(id);\n if(s!==void 0){playerIdx.delete(id);saveMemo.delete(s);PStore.release(s)}}\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction catSlot(id){try{const e=md().abilityProfiles?.players?.[id];\n  const s=e?.abilityProfile?.slot;\n  return Number.isInteger(s)?s:void 0}catch{return}}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p)||cachePrev.get(p);if(hit)return hit}\n let full;\n if(Number.isInteger(p.slot))full=CStore.materialize(p.slot,p.rating);\n if(!full&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&playerIdx.has(id))\n  full=PStore.materialize(playerIdx.get(id),p.rating,p.referenceAge);\n if(!full&&catalogSlimmed){const s=catSlot(id);\n  if(s!==void 0){const base=CStore.materialize(s);\n   if(base){const values={...base.values,...p.values};\n    for(const k of p.dropV||[])delete values[k];\n    const components={...base.components,...p.components};\n    for(const k of p.dropC||[])delete components[k];\n    full={version:2,source:"wlf",rating:p.rating,values};\n    if(Object.keys(components).length)full.components=components;\n    if(p.referenceAge!==void 0)full.referenceAge=p.referenceAge}}}\n if(!full){try{full=J_n(id,p,md().abilityProfiles)}catch{}}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192)rotateCache(),cacheCount=1;\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n if(Number.isInteger(p.slot))return CStore.materialize(p.slot,p.rating);\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction catEntry(id,entry){const s=entry?.abilityProfile?.slot;\n if(!Number.isInteger(s))return entry;\n const full=CStore.materialize(s,entry.abilityProfile.rating);\n return full?{...entry,abilityProfile:full}:entry}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction markerFor(player,p,cat){const marker={ref:1,version:2,source:"wlf",\n  rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n return marker}\nfunction storeExpensive(player,p,marker){\n const keys=Object.keys(marker.values||{}).length+\n  Object.keys(marker.components||{}).length;\n if(marker.full!==1&&keys<8)return null;\n if(!PStore.eligible(p))return null;\n const slot=PStore.alloc(p,playerIdx.get(player.id));\n if(slot<0)return null;\n saveMemo.delete(slot);\n const slim={ref:1,version:2,source:"wlf",rating:p.rating};\n if(p.referenceAge!==void 0)slim.referenceAge=p.referenceAge;\n if(!sameProfile(PStore.materialize(slot),p)){\n  if(!playerIdx.has(player.id))PStore.release(slot);return null}\n playerIdx.set(player.id,slot);\n return slim}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker=markerFor(player,p,cat);\n const slim=storeExpensive(player,p,marker);\n if(slim){ids.set(slim,player.id);player.abilityProfile=slim;return!0}\n releasePlayer(player.id);\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n releasePlayer(player.id);\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction saveMarker(id){const slot=playerIdx.get(id);\n if(slot===void 0)return;\n let m=saveMemo.get(slot);\n if(!m){const p=PStore.materialize(slot);if(!p)return;\n  let cat;try{cat=dya(id)?.abilityProfile}catch{}\n  if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n  m=markerFor({id},p,cat);saveMemo.set(slot,m)}\n return{...m,...m.values?{values:{...m.values}}:{},\n  ...m.components?{components:{...m.components}}:{},\n  ...m.dropV?{dropV:[...m.dropV]}:{},...m.dropC?{dropC:[...m.dropC]}:{}}}\nfunction isStoredMarker(p){return isRef(p)&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&\n ids.get(p)!==void 0&&playerIdx.has(ids.get(p))}\nfunction savePlayer(f,careerHistory){\n if(isStoredMarker(f.abilityProfile)){\n  const m=saveMarker(f.id);\n  if(m)return{...f,abilityProfile:m,\n   ...(careerHistory!==void 0?{careerHistory}:{})}}\n return careerHistory!==void 0?{...f,careerHistory}:f}\nfunction saveField(k,h,qje){\n if(k==="careerHistory"&&Array.isArray(h)&&h.length)return qje(h);\n if(k==="abilityProfile"&&isStoredMarker(h)){\n  const m=saveMarker(ids.get(h));if(m)return m}\n return h}\nfunction plainPlayers(obj){try{\n  if(!obj||typeof obj!=="object"||Array.isArray(obj))return!1;\n  let first;for(const k in obj){first=k;break}\n  if(first===void 0)return!1;\n  const d=Object.getOwnPropertyDescriptor(obj,first);\n  return !!d&&typeof d.value==="object"&&d.value!==null}catch{return!1}}\nfunction slimCatalog(){if(catalogSlimmed||catalogSlimTried||!gate())return 0;\n let cat;try{cat=md().abilityProfiles}catch{return 0}\n if(!cat||cat.version!==1)return 0;\n if(!plainPlayers(cat.players)){catalogSlimTried=!0;return 0}\n try{const sample=Object.keys(cat.players)[0];\n  if(typeof scores==="function"&&scores(cat,sample)){catalogSlimTried=!0;return 0}}catch{}\n try{LFo()}catch{}\n let slimmed=0;\n for(const[id,entry]of Object.entries(cat.players)){\n  const p=entry?.abilityProfile;\n  if(!p||Number.isInteger(p.slot))continue;\n  const slot=CStore.alloc(p);\n  if(slot<0)continue;\n  entry.abilityProfile={ref:1,version:2,source:"wlf",rating:p.rating,slot};\n  slimmed++}\n if(slimmed){catalogSlimmed=!0;globalThis.__wlfCatalogFreed=1}\n return slimmed}\nlet behStore=null;\nfunction freeBehaviours(){if(behavioursFreed||behavioursTried||!gate())return 0;\n let beh;try{beh=md().behaviours}catch{return 0}\n if(!beh||beh.version!==1)return 0;\n if(!plainPlayers(beh.players)){behavioursTried=!0;return 0}\n const ids=Object.keys(beh.players).sort();\n const lanes=new Int16Array(ids.length*4),mask=new Uint8Array(ids.length);\n const KEYS=["shot","takeOn","longPass","cross"];\n ids.forEach((id,i)=>{let b;try{b=$9o(beh.players[id])}catch{}\n  if(!b)return;\n  KEYS.forEach((k,j)=>{if(b[k]!==void 0){\n   lanes[i*4+j]=Math.round(b[k]*1e3);mask[i]|=1<<j}})});\n behStore={ids,lanes,mask};\n beh.players={};behavioursFreed=!0;globalThis.__wlfCatalogFreed=1;\n return ids.length}\nfunction attachBehaviour(player){if(!behStore||player.behaviour)return player;\n const{ids,lanes,mask}=behStore;\n let lo=0,hi=ids.length-1;\n while(lo<=hi){const mid=(lo+hi)>>1;\n  if(ids[mid]===player.id){\n   if(mask[mid]){const b={},KEYS=["shot","takeOn","longPass","cross"];\n    KEYS.forEach((k,j)=>{if(mask[mid]>>j&1)b[k]=lanes[mid*4+j]/1e3});\n    player.behaviour=b}\n   return player}\n  if(ids[mid]<player.id)lo=mid+1;else hi=mid-1}\n return player}\nfunction freePacks(store){try{\n  const seen=new Set();\n  const clear=(obj,key)=>{try{const t=obj?.[key];\n    if(t&&typeof t==="object"&&!seen.has(t)){seen.add(t);\n     if(plainPlayers(t.players))t.players={}}}catch{}};\n  const worlds=[];\n  try{worlds.push(store?.activeMods?.().merged?.world)}catch{}\n  for(const p of store?.modPacks||[])worlds.push(p?.world,p);\n  worlds.push(store?.ownWorldFiles);\n  let cat;try{cat=md().abilityProfiles}catch{}\n  for(const w of worlds){if(!w||typeof w!=="object")continue;\n   clear(w,"behaviours");\n   if(catalogSlimmed&&w.abilityProfiles&&w.abilityProfiles!==cat)\n    clear(w,"abilityProfiles")}\n }catch{}}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweep(state,budget=12000){if(!state?.teams||!state?.playersMap||!gate())return null;\n let left=budget,deferred=0;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,deferred:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour&&(inTier||keep.has(player.id)))try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(isRef(player.abilityProfile)){const mk=player.abilityProfile;\n   const kk=Object.keys(mk.values||{}).length+Object.keys(mk.components||{}).length;\n   if((mk.full===1||kk>=8)&&!playerIdx.has(player.id)&&!compactFailed.has(player.id)){\n    if(left>0){left--;const full=expand(player.id,mk,!1);\n     if(full){const slim=storeExpensive(player,full,mk);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}\n      else compactFailed.add(player.id)}\n     else compactFailed.add(player.id)}\n    else deferred++}}\n  else if(player.abilityProfile&&!compactFailed.has(player.id)){\n   if(left>0){left--;if(compact(player))st.compacted++;\n    else compactFailed.add(player.id)}else deferred++}\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n st.deferred=deferred;deferredCount=deferred;\n if(!deferred){st.catalogSlimmed=slimCatalog();st.behavioursFreed=freeBehaviours()}\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n if(deferred)scheduleDeferred(state);\n return st}\nfunction loadPlayers(state,catalogFn){\n playerIdx.clear();PStore.reset();saveMemo.clear();\n cache=new WeakMap();cachePrev=new WeakMap();cacheCount=0;\n let left=12000,deferred=0;\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,load:!0,deferred:0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour&&(inTier||keep.has(player.id)))try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){\n    const marker=player.abilityProfile;\n    const keys=Object.keys(marker.values||{}).length+\n     Object.keys(marker.components||{}).length;\n    if((marker.full===1||keys>=8)&&!compactFailed.has(player.id)){\n     if(left<=0){deferred++;st.markers++;return}\n     left--;\n     const full=expand(player.id,marker,!1);\n     if(full){const slim=storeExpensive(player,full,marker);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}\n      else compactFailed.add(player.id)}\n     else compactFailed.add(player.id)}\n    st.markers++;return}\n   let full;\n   if(catalogSlimmed)full=expand(player.id,player.abilityProfile,!1);\n   else{try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n    if(!full)full=fullRef(player.abilityProfile)}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&left>0){left--;\n   if(compact(player))st.compacted++;else if(player.abilityProfile)st.keptFull++}\n  else if(mobile&&country&&!inTier&&!keep.has(player.id)&&\n   player.abilityProfile&&!isRef(player.abilityProfile)){deferred++;st.keptFull++}\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile)){st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n st.deferred=deferred;deferredCount=deferred;\n if(mobile&&country){if(!deferred){st.catalogSlimmed=slimCatalog();\n   st.behavioursFreed=freeBehaviours()}\n  lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n  if(deferred)scheduleDeferred(state)}\n crumbEvent(state,"load");\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\n\nfunction scheduleDeferred(state){pendingState=state;\n if(pendingTimer||typeof setTimeout!=="function")return;\n pendingTimer=setTimeout(()=>{pendingTimer=0;\n  if(!pendingState||deferredCount<=0)return;\n  const v=pendingState.currentView;\n  if(v==="MAIN_MENU"||v==="NEW_GAME"){scheduleDeferred(pendingState);return}\n  sweep(pendingState,4000)},600)}\n/* ---- breadcrumb leve L5: localStorage, so eventos, try/catch em tudo ---- */\nconst CRUMB_KEY="wlf:crumb:v1";let crumb=null,crumbEvicts=0;\nfunction crumbSave(){try{if(!crumb)return;let t=JSON.stringify(crumb);\n if(t.length>1000)t=JSON.stringify({...crumb,ring:[]});\n localStorage.setItem(CRUMB_KEY,t)}catch{}}\nfunction crumbSnap(state,act){const st=lastStats||{};\n return{view:state?.currentView||crumb?.last?.view||"?",act,\n  date:state?.calendarDate||crumb?.last?.date||null,\n  season:state?.seasonYear??crumb?.last?.season??null,ts:Date.now(),\n  markers:st.markers??null,stored:playerIdx.size,cache:cacheCount,\n  deferred:deferredCount,evicts:crumbEvicts,\n  imgs:typeof document!=="undefined"?document.images?.length??null:null}}\nfunction crumbEvent(state,act){try{if(!crumb)return;\n  crumb.last=crumbSnap(state,act);crumb.clean=!1;\n  crumb.ring=[...(crumb.ring||[]),{view:crumb.last.view,act,\n   date:crumb.last.date,ts:crumb.last.ts}].slice(-8);\n  crumbSave()}catch{}}\nfunction crumbBanner(prev){try{\n  if(typeof document==="undefined"||!document.body)return;\n  if(document.getElementById("wlf-crumb"))return;\n  const d=document.createElement("div");d.id="wlf-crumb";\n  d.style.cssText="position:fixed;left:8px;right:8px;bottom:8px;z-index:99999;"+\n   "background:#1c1c22;color:#fff;border:1px solid #555;border-radius:10px;"+\n   "padding:10px 12px;font:13px system-ui,sans-serif";\n  const l=prev.last||{};\n  d.textContent=`Fechou sem sair limpo: tela ${l.view||"?"}, dia ${l.date||"?"} `+\n   `temporada ${l.season??"?"}, ação ${l.act||"?"}, ${l.markers??"?"} marcadores, `+\n   `${l.cache??"?"} expandidos em cache, ${l.deferred??0} compactações pendentes, `+\n   `boot nº ${prev.boots}. `;\n  const b=document.createElement("button");b.textContent="OK";\n  b.onclick=()=>{try{crumb.ack=prev.boots;crumbSave()}catch{}d.remove()};\n  d.append(b);document.body.append(d)}catch{}}\nfunction crumbInit(){try{\n  if(typeof localStorage==="undefined")return;\n  let prev=null;try{prev=JSON.parse(localStorage.getItem(CRUMB_KEY)||"null")}catch{}\n  const crashed=prev&&prev.clean===!1&&prev.boots>=1&&prev.ack!==prev.boots;\n  crumb={boots:(prev?.boots||0)+1,clean:!1,last:prev?.last||null,\n   ring:prev?.ring||[],ack:prev?.ack||0};\n  crumbSave();\n  if(typeof addEventListener==="function"){\n   addEventListener("pagehide",()=>{try{crumb.clean=!0;crumbSave()}catch{}});\n   addEventListener("visibilitychange",()=>{try{\n     if(document.visibilityState==="hidden"){crumb.clean=!0;crumbSave()}\n     else{crumb.clean=!1;crumbSave()}}catch{}});\n   addEventListener("wlf:save",e=>crumbEvent(null,"save:"+(e?.detail?.phase||"?")))}\n  if(crashed&&typeof setTimeout==="function"){\n   setTimeout(()=>crumbBanner(prev),1500);\n   setTimeout(()=>crumbBanner(prev),5000)}\n }catch{}}\ncrumbInit();\nconst api={isRef,fullRef,expand,prof,profOf,catEntry,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,savePlayer,saveField,saveMarker,\n release:player=>releasePlayer(player?.id),slimCatalog,freeBehaviours,freePacks,\n attachBehaviour,\n clearCache(){/* L5: evict de navegacao nao limpa; teto e a rotacao */},\n crumbView:(view,state)=>crumbEvent(state,"view:"+view),\n crumbDay:state=>crumbEvent(state,"dia"),\n crumbEvict:()=>{crumbEvicts++},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode,\n storeStats:()=>({playerSlots:PStore.size(),catalogSlots:CStore.size(),\n  playerIdx:playerIdx.size,catalogSlimmed,behavioursFreed,cacheCount,deferredCount,\n  bytes:PStore.bytes()+CStore.bytes()})};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM'], '/* WLF enxuta v20 (L7 criacao: sweep/load nunca derrubam o jogo;\n   erro da enxuta vai p/ breadcrumb e a criacao segue com perfil cheio;\n   fatias deferred menores). Historico v17 (L5 fechamento rapido sobre v16): cache de expandidos em\n   duas geracoes sem wipe (clearCache de navegacao nao limpa; teto=rotacao), saveMarker\n   memoizado por slot, compactacao/store no load e no sweep com orcamento\n   fatiado (resto em fatias via setTimeout, atributo exato igual), breadcrumb\n   leve em localStorage (ultima tela/acao/dia/contadores + banner se a sessao\n   anterior fechou sem sair limpo). aRe/tla/setView/saveAfterStep sao patches\n   L5 fora do helper. Historico v16: store tipado onde o marcador v15 e caro + catalogo plain\n   liberado. Medido (V8): marcador delta v15 custa ~35 B/jogador incremental\n   (3,8 MB/107k) e ja e o minimo save-safe (ref:1/version/source/rating);\n   trocar por slot/shared economiza isso mas quebra save/GPa/versao ou exige\n   injecao em todo caminho de serializacao. O catalogo real do mod ja e\n   binario tipado (mobile-profiles.mjs, Proxy+bytes): duplicar os valores\n   fora da regiao num store novo + Map custa MAIS que o marcador. Por isso o\n   store tipado entra so onde ele ganha: (1) marcador caro (full:1 sem\n   catalogo/newgen ou delta com >=8 chaves) vira lanes tipadas + marcador\n   slim, com o save injetando o marcador v15 exato (delta ou full) no\n   savePreps; (2) catalogo abilityProfiles em objetos plain (sem binario)\n   vira lanes tipadas + entrada slim com slot, dya/fb materializam; (3)\n   catalogo behaviours plain e liberado apos anexar behaviour a todos\n   (nova carreira/aplicar mod recarregam, como o world.players da v13).\n   Float/fora de faixa nao entra no store: fica marcador v15. */\nconst __wlfX=(()=>{let cache=new WeakMap(),cachePrev=new WeakMap();const ids=new WeakMap();\nconst saveMemo=new Map();let deferredCount=0,pendingState=null,pendingTimer=0;\nlet catalogSlimTried=!1,behavioursTried=!1;const compactFailed=new Set();\nfunction rotateCache(){if(!cacheCount)return;cachePrev=cache;cache=new WeakMap();cacheCount=0}\nlet tierMode="region",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nlet catalogSlimmed=!1,behavioursFreed=!1;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nconst intLane=v=>Number.isInteger(v)&&v>=1&&v<=100;\n/* ---- store tipado generico (lanes do desenho: 24+9+mascaras+rating/refAge) ---- */\nfunction makeStore(){let cap=1024,n=0;const free=[];\n let vals=new Uint8Array(cap*24),comps=new Uint8Array(cap*9),\n  maskV=new Uint32Array(cap),maskC=new Uint16Array(cap),\n  rating=new Uint8Array(cap),refAge=new Uint8Array(cap),refAgeHas=new Uint8Array(cap);\n function grow(){const c2=cap*2;\n  const nv=new Uint8Array(c2*24);nv.set(vals);vals=nv;\n  const nc=new Uint8Array(c2*9);nc.set(comps);comps=nc;\n  const nmv=new Uint32Array(c2);nmv.set(maskV);maskV=nmv;\n  const nmc=new Uint16Array(c2);nmc.set(maskC);maskC=nmc;\n  const nr=new Uint8Array(c2);nr.set(rating);rating=nr;\n  const na=new Uint8Array(c2);na.set(refAge);refAge=na;\n  const nah=new Uint8Array(c2);nah.set(refAgeHas);refAgeHas=nah;cap=c2}\n function eligible(p){if(!p||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n  if(!intLane(p.rating))return!1;\n  if(p.referenceAge!==void 0&&!(Number.isInteger(p.referenceAge)&&p.referenceAge>=0&&p.referenceAge<=255))return!1;\n  for(const k of Object.keys(p))\n   if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n  for(const k of Object.keys(p.values))if(!_y.includes(k)||!intLane(p.values[k]))return!1;\n  if(p.components)for(const k of Object.keys(p.components))\n   if(!XD.includes(k)||!intLane(p.components[k]))return!1;\n  return!0}\n function write(slot,p){maskV[slot]=0;maskC[slot]=0;\n  _y.forEach((k,j)=>{const v=p.values[k];\n   if(v!==void 0){vals[slot*24+j]=v;maskV[slot]|=1<<j}});\n  XD.forEach((k,j)=>{const v=p.components?.[k];\n   if(v!==void 0){comps[slot*9+j]=v;maskC[slot]|=1<<j}});\n  rating[slot]=p.rating;\n  refAgeHas[slot]=p.referenceAge!==void 0?1:0;\n  refAge[slot]=p.referenceAge??0}\n function alloc(p,slot){if(!eligible(p))return-1;\n  if(slot===void 0||slot<0){slot=free.length?free.pop():n++;\n   if(slot>=cap)grow()}\n  write(slot,p);return slot}\n function materialize(slot,ratingOverride,refAgeOverride){\n  if(slot===void 0||slot<0||slot>=n)return;\n  const values={};_y.forEach((k,j)=>{if(maskV[slot]>>j&1)values[k]=vals[slot*24+j]});\n  const c={version:2,source:"wlf",\n   rating:ratingOverride!==void 0?ratingOverride:rating[slot],values};\n  if(maskC[slot]){const components={};\n   XD.forEach((k,j)=>{if(maskC[slot]>>j&1)components[k]=comps[slot*9+j]});\n   c.components=components}\n  const ra=refAgeOverride!==void 0?refAgeOverride:\n   refAgeHas[slot]?refAge[slot]:void 0;\n  if(ra!==void 0)c.referenceAge=ra;\n  return c}\n return{eligible,alloc,materialize,\n  release(slot){if(slot>=0&&slot<n)free.push(slot)},\n  reset(){n=0;free.length=0},\n  size:()=>n,bytes:()=>vals.byteLength+comps.byteLength+maskV.byteLength+\n   maskC.byteLength+rating.byteLength+refAge.byteLength+refAgeHas.byteLength}}\nconst PStore=makeStore(),CStore=makeStore();\nconst playerIdx=new Map();\nfunction releasePlayer(id){const s=playerIdx.get(id);\n if(s!==void 0){playerIdx.delete(id);saveMemo.delete(s);PStore.release(s)}}\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction catSlot(id){try{const e=md().abilityProfiles?.players?.[id];\n  const s=e?.abilityProfile?.slot;\n  return Number.isInteger(s)?s:void 0}catch{return}}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p)||cachePrev.get(p);if(hit)return hit}\n let full;\n if(Number.isInteger(p.slot))full=CStore.materialize(p.slot,p.rating);\n if(!full&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&playerIdx.has(id))\n  full=PStore.materialize(playerIdx.get(id),p.rating,p.referenceAge);\n if(!full&&catalogSlimmed){const s=catSlot(id);\n  if(s!==void 0){const base=CStore.materialize(s);\n   if(base){const values={...base.values,...p.values};\n    for(const k of p.dropV||[])delete values[k];\n    const components={...base.components,...p.components};\n    for(const k of p.dropC||[])delete components[k];\n    full={version:2,source:"wlf",rating:p.rating,values};\n    if(Object.keys(components).length)full.components=components;\n    if(p.referenceAge!==void 0)full.referenceAge=p.referenceAge}}}\n if(!full){try{full=J_n(id,p,md().abilityProfiles)}catch{}}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192)rotateCache(),cacheCount=1;\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n if(Number.isInteger(p.slot))return CStore.materialize(p.slot,p.rating);\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction catEntry(id,entry){const s=entry?.abilityProfile?.slot;\n if(!Number.isInteger(s))return entry;\n const full=CStore.materialize(s,entry.abilityProfile.rating);\n return full?{...entry,abilityProfile:full}:entry}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction markerFor(player,p,cat){const marker={ref:1,version:2,source:"wlf",\n  rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n return marker}\nfunction storeExpensive(player,p,marker){\n const keys=Object.keys(marker.values||{}).length+\n  Object.keys(marker.components||{}).length;\n if(marker.full!==1&&keys<8)return null;\n if(!PStore.eligible(p))return null;\n const slot=PStore.alloc(p,playerIdx.get(player.id));\n if(slot<0)return null;\n saveMemo.delete(slot);\n const slim={ref:1,version:2,source:"wlf",rating:p.rating};\n if(p.referenceAge!==void 0)slim.referenceAge=p.referenceAge;\n if(!sameProfile(PStore.materialize(slot),p)){\n  if(!playerIdx.has(player.id))PStore.release(slot);return null}\n playerIdx.set(player.id,slot);\n return slim}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker=markerFor(player,p,cat);\n const slim=storeExpensive(player,p,marker);\n if(slim){ids.set(slim,player.id);player.abilityProfile=slim;return!0}\n releasePlayer(player.id);\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n releasePlayer(player.id);\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction saveMarker(id){const slot=playerIdx.get(id);\n if(slot===void 0)return;\n let m=saveMemo.get(slot);\n if(!m){const p=PStore.materialize(slot);if(!p)return;\n  let cat;try{cat=dya(id)?.abilityProfile}catch{}\n  if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n  m=markerFor({id},p,cat);saveMemo.set(slot,m)}\n return{...m,...m.values?{values:{...m.values}}:{},\n  ...m.components?{components:{...m.components}}:{},\n  ...m.dropV?{dropV:[...m.dropV]}:{},...m.dropC?{dropC:[...m.dropC]}:{}}}\nfunction isStoredMarker(p){return isRef(p)&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&\n ids.get(p)!==void 0&&playerIdx.has(ids.get(p))}\nfunction savePlayer(f,careerHistory){\n if(isStoredMarker(f.abilityProfile)){\n  const m=saveMarker(f.id);\n  if(m)return{...f,abilityProfile:m,\n   ...(careerHistory!==void 0?{careerHistory}:{})}}\n return careerHistory!==void 0?{...f,careerHistory}:f}\nfunction saveField(k,h,qje){\n if(k==="careerHistory"&&Array.isArray(h)&&h.length)return qje(h);\n if(k==="abilityProfile"&&isStoredMarker(h)){\n  const m=saveMarker(ids.get(h));if(m)return m}\n return h}\nfunction plainPlayers(obj){try{\n  if(!obj||typeof obj!=="object"||Array.isArray(obj))return!1;\n  let first;for(const k in obj){first=k;break}\n  if(first===void 0)return!1;\n  const d=Object.getOwnPropertyDescriptor(obj,first);\n  return !!d&&typeof d.value==="object"&&d.value!==null}catch{return!1}}\nfunction slimCatalog(){if(catalogSlimmed||catalogSlimTried||!gate())return 0;\n let cat;try{cat=md().abilityProfiles}catch{return 0}\n if(!cat||cat.version!==1)return 0;\n if(!plainPlayers(cat.players)){catalogSlimTried=!0;return 0}\n try{const sample=Object.keys(cat.players)[0];\n  if(typeof scores==="function"&&scores(cat,sample)){catalogSlimTried=!0;return 0}}catch{}\n try{LFo()}catch{}\n let slimmed=0;\n for(const[id,entry]of Object.entries(cat.players)){\n  const p=entry?.abilityProfile;\n  if(!p||Number.isInteger(p.slot))continue;\n  const slot=CStore.alloc(p);\n  if(slot<0)continue;\n  entry.abilityProfile={ref:1,version:2,source:"wlf",rating:p.rating,slot};\n  slimmed++}\n if(slimmed){catalogSlimmed=!0;globalThis.__wlfCatalogFreed=1}\n return slimmed}\nlet behStore=null;\nfunction freeBehaviours(){if(behavioursFreed||behavioursTried||!gate())return 0;\n let beh;try{beh=md().behaviours}catch{return 0}\n if(!beh||beh.version!==1)return 0;\n if(!plainPlayers(beh.players)){behavioursTried=!0;return 0}\n const ids=Object.keys(beh.players).sort();\n const lanes=new Int16Array(ids.length*4),mask=new Uint8Array(ids.length);\n const KEYS=["shot","takeOn","longPass","cross"];\n ids.forEach((id,i)=>{let b;try{b=$9o(beh.players[id])}catch{}\n  if(!b)return;\n  KEYS.forEach((k,j)=>{if(b[k]!==void 0){\n   lanes[i*4+j]=Math.round(b[k]*1e3);mask[i]|=1<<j}})});\n behStore={ids,lanes,mask};\n beh.players={};behavioursFreed=!0;globalThis.__wlfCatalogFreed=1;\n return ids.length}\nfunction attachBehaviour(player){if(!behStore||player.behaviour)return player;\n const{ids,lanes,mask}=behStore;\n let lo=0,hi=ids.length-1;\n while(lo<=hi){const mid=(lo+hi)>>1;\n  if(ids[mid]===player.id){\n   if(mask[mid]){const b={},KEYS=["shot","takeOn","longPass","cross"];\n    KEYS.forEach((k,j)=>{if(mask[mid]>>j&1)b[k]=lanes[mid*4+j]/1e3});\n    player.behaviour=b}\n   return player}\n  if(ids[mid]<player.id)lo=mid+1;else hi=mid-1}\n return player}\nfunction freePacks(store){try{\n  const seen=new Set();\n  const clear=(obj,key)=>{try{const t=obj?.[key];\n    if(t&&typeof t==="object"&&!seen.has(t)){seen.add(t);\n     if(plainPlayers(t.players))t.players={}}}catch{}};\n  const worlds=[];\n  try{worlds.push(store?.activeMods?.().merged?.world)}catch{}\n  for(const p of store?.modPacks||[])worlds.push(p?.world,p);\n  worlds.push(store?.ownWorldFiles);\n  let cat;try{cat=md().abilityProfiles}catch{}\n  for(const w of worlds){if(!w||typeof w!=="object")continue;\n   clear(w,"behaviours");\n   if(catalogSlimmed&&w.abilityProfiles&&w.abilityProfiles!==cat)\n    clear(w,"abilityProfiles")}\n }catch{}}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweepInner(state,budget=4000){if(!state?.teams||!state?.playersMap||!gate())return null;\n let left=budget,deferred=0;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,deferred:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour&&(inTier||keep.has(player.id)))try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(isRef(player.abilityProfile)){const mk=player.abilityProfile;\n   const kk=Object.keys(mk.values||{}).length+Object.keys(mk.components||{}).length;\n   if((mk.full===1||kk>=8)&&!playerIdx.has(player.id)&&!compactFailed.has(player.id)){\n    if(left>0){left--;const full=expand(player.id,mk,!1);\n     if(full){const slim=storeExpensive(player,full,mk);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}\n      else compactFailed.add(player.id)}\n     else compactFailed.add(player.id)}\n    else deferred++}}\n  else if(player.abilityProfile&&!compactFailed.has(player.id)){\n   if(left>0){left--;if(compact(player))st.compacted++;\n    else compactFailed.add(player.id)}else deferred++}\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n st.deferred=deferred;deferredCount=deferred;\n if(!deferred){st.catalogSlimmed=slimCatalog();st.behavioursFreed=freeBehaviours()}\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n if(deferred)scheduleDeferred(state);\n return st}\nfunction loadPlayersInner(state,catalogFn){\n playerIdx.clear();PStore.reset();saveMemo.clear();\n cache=new WeakMap();cachePrev=new WeakMap();cacheCount=0;\n let left=12000,deferred=0;\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,load:!0,deferred:0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour&&(inTier||keep.has(player.id)))try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){\n    const marker=player.abilityProfile;\n    const keys=Object.keys(marker.values||{}).length+\n     Object.keys(marker.components||{}).length;\n    if((marker.full===1||keys>=8)&&!compactFailed.has(player.id)){\n     if(left<=0){deferred++;st.markers++;return}\n     left--;\n     const full=expand(player.id,marker,!1);\n     if(full){const slim=storeExpensive(player,full,marker);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}\n      else compactFailed.add(player.id)}\n     else compactFailed.add(player.id)}\n    st.markers++;return}\n   let full;\n   if(catalogSlimmed)full=expand(player.id,player.abilityProfile,!1);\n   else{try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n    if(!full)full=fullRef(player.abilityProfile)}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&left>0){left--;\n   if(compact(player))st.compacted++;else if(player.abilityProfile)st.keptFull++}\n  else if(mobile&&country&&!inTier&&!keep.has(player.id)&&\n   player.abilityProfile&&!isRef(player.abilityProfile)){deferred++;st.keptFull++}\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile)){st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n st.deferred=deferred;deferredCount=deferred;\n if(mobile&&country){if(!deferred){st.catalogSlimmed=slimCatalog();\n   st.behavioursFreed=freeBehaviours()}\n  lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n  if(deferred)scheduleDeferred(state)}\n crumbEvent(state,"load");\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\n\nfunction recordErr(e,src){try{const m=String(e?.message||e).slice(0,220);\n globalThis.__wlfLastError=src+": "+m;\n if(crumb){crumb.err={src,msg:m,ts:Date.now()};crumbSave()}}catch{}}\nfunction sweep(state,budget){try{return sweepInner(state,budget)}\n catch(e){recordErr(e,"sweep");deferredCount=0;return null}}\nfunction loadPlayers(state,catalogFn){try{return loadPlayersInner(state,catalogFn)}\n catch(e){recordErr(e,"loadPlayers");return null}}\nfunction scheduleDeferred(state){pendingState=state;\n if(pendingTimer||typeof setTimeout!=="function")return;\n pendingTimer=setTimeout(()=>{pendingTimer=0;\n  if(!pendingState||deferredCount<=0)return;\n  const v=pendingState.currentView;\n  if(v==="MAIN_MENU"||v==="NEW_GAME"){scheduleDeferred(pendingState);return}\n  sweep(pendingState,2000)},900)}\n/* ---- breadcrumb leve L5: localStorage, so eventos, try/catch em tudo ---- */\nconst CRUMB_KEY="wlf:crumb:v1";let crumb=null,crumbEvicts=0;\nfunction crumbSave(){try{if(!crumb)return;let t=JSON.stringify(crumb);\n if(t.length>1000)t=JSON.stringify({...crumb,ring:[]});\n localStorage.setItem(CRUMB_KEY,t)}catch{}}\nfunction crumbSnap(state,act){const st=lastStats||{};\n return{view:state?.currentView||crumb?.last?.view||"?",act,\n  date:state?.calendarDate||crumb?.last?.date||null,\n  season:state?.seasonYear??crumb?.last?.season??null,ts:Date.now(),\n  markers:st.markers??null,stored:playerIdx.size,cache:cacheCount,\n  deferred:deferredCount,evicts:crumbEvicts,\n  imgs:typeof document!=="undefined"?document.images?.length??null:null}}\nfunction crumbEvent(state,act){try{if(!crumb)return;\n  crumb.last=crumbSnap(state,act);crumb.clean=!1;\n  crumb.ring=[...(crumb.ring||[]),{view:crumb.last.view,act,\n   date:crumb.last.date,ts:crumb.last.ts}].slice(-8);\n  crumbSave()}catch{}}\nfunction crumbBanner(prev){try{\n  if(typeof document==="undefined"||!document.body)return;\n  if(document.getElementById("wlf-crumb"))return;\n  const d=document.createElement("div");d.id="wlf-crumb";\n  d.style.cssText="position:fixed;left:8px;right:8px;bottom:8px;z-index:99999;"+\n   "background:#1c1c22;color:#fff;border:1px solid #555;border-radius:10px;"+\n   "padding:10px 12px;font:13px system-ui,sans-serif";\n  const l=prev.last||{};\n  d.textContent=`Fechou sem sair limpo: tela ${l.view||"?"}, dia ${l.date||"?"} `+\n   `temporada ${l.season??"?"}, ação ${l.act||"?"}, ${l.markers??"?"} marcadores, `+\n   `${l.cache??"?"} expandidos em cache, ${l.deferred??0} compactações pendentes, `+\n   `boot nº ${prev.boots}. `+(prev.err?`Erro: ${prev.err.src}: ${prev.err.msg} `:"");\n  const b=document.createElement("button");b.textContent="OK";\n  b.onclick=()=>{try{crumb.ack=prev.boots;crumbSave()}catch{}d.remove()};\n  d.append(b);document.body.append(d)}catch{}}\nfunction crumbInit(){try{\n  if(typeof localStorage==="undefined")return;\n  let prev=null;try{prev=JSON.parse(localStorage.getItem(CRUMB_KEY)||"null")}catch{}\n  const crashed=prev&&prev.clean===!1&&prev.boots>=1&&prev.ack!==prev.boots;\n  crumb={boots:(prev?.boots||0)+1,clean:!1,last:prev?.last||null,\n   ring:prev?.ring||[],ack:prev?.ack||0};\n  crumbSave();\n  if(typeof addEventListener==="function"){\n   addEventListener("pagehide",()=>{try{crumb.clean=!0;crumbSave()}catch{}});\n   addEventListener("visibilitychange",()=>{try{\n     if(document.visibilityState==="hidden"){crumb.clean=!0;crumbSave()}\n     else{crumb.clean=!1;crumbSave()}}catch{}});\n   addEventListener("wlf:save",e=>crumbEvent(null,"save:"+(e?.detail?.phase||"?")))}\n  if(crashed&&typeof setTimeout==="function"){\n   setTimeout(()=>crumbBanner(prev),1500);\n   setTimeout(()=>crumbBanner(prev),5000)}\n }catch{}}\ncrumbInit();\nconst api={isRef,fullRef,expand,prof,profOf,catEntry,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,savePlayer,saveField,saveMarker,\n release:player=>releasePlayer(player?.id),slimCatalog,freeBehaviours,freePacks,\n attachBehaviour,recordErr,\n clearCache(){/* L5: evict de navegacao nao limpa; teto e a rotacao */},\n crumbView:(view,state)=>crumbEvent(state,"view:"+view),\n crumbDay:state=>crumbEvent(state,"dia"),\n crumbEvict:()=>{crumbEvicts++},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode,\n storeStats:()=>({playerSlots:PStore.size(),catalogSlots:CStore.size(),\n  playerIdx:playerIdx.size,catalogSlimmed,behavioursFreed,cacheCount,deferredCount,\n  bytes:PStore.bytes()+CStore.bytes()})};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM', 1], [['return o}let UHe=-1/0;'], 'try{globalThis.__wlfLastError=a+": "+String(o.message).slice(0,220)}catch{}return o}let UHe=-1/0;', 1], [['const a=()=>{L5o(Date.now())&&e(w("crash.notice"))};'], 'const a=()=>{L5o(Date.now())&&e(w("crash.notice")+(globalThis.__wlfLastError?" ["+globalThis.__wlfLastError+"]":""))};', 1]]
MAIN_PATCHES = MAIN_PATCHES + ENXUTA_PATCHES_L7


# ===== WLF v21 Criacao completa L8 =====
ENXUTA_PATCHES_L1[0][0].append('/* WLF enxuta v21 (L8 criacao completa: sweep da criacao compacta tudo antes de state/save, sem deferred concorrendo; reset de stores da carreira antiga). Historico v20 (L7 criacao: sweep/load nunca derrubam o jogo;\n   erro da enxuta vai p/ breadcrumb e a criacao segue com perfil cheio;\n   fatias deferred menores). Historico v17 (L5 fechamento rapido sobre v16): cache de expandidos em\n   duas geracoes sem wipe (clearCache de navegacao nao limpa; teto=rotacao), saveMarker\n   memoizado por slot, compactacao/store no load e no sweep com orcamento\n   fatiado (resto em fatias via setTimeout, atributo exato igual), breadcrumb\n   leve em localStorage (ultima tela/acao/dia/contadores + banner se a sessao\n   anterior fechou sem sair limpo). aRe/tla/setView/saveAfterStep sao patches\n   L5 fora do helper. Historico v16: store tipado onde o marcador v15 e caro + catalogo plain\n   liberado. Medido (V8): marcador delta v15 custa ~35 B/jogador incremental\n   (3,8 MB/107k) e ja e o minimo save-safe (ref:1/version/source/rating);\n   trocar por slot/shared economiza isso mas quebra save/GPa/versao ou exige\n   injecao em todo caminho de serializacao. O catalogo real do mod ja e\n   binario tipado (mobile-profiles.mjs, Proxy+bytes): duplicar os valores\n   fora da regiao num store novo + Map custa MAIS que o marcador. Por isso o\n   store tipado entra so onde ele ganha: (1) marcador caro (full:1 sem\n   catalogo/newgen ou delta com >=8 chaves) vira lanes tipadas + marcador\n   slim, com o save injetando o marcador v15 exato (delta ou full) no\n   savePreps; (2) catalogo abilityProfiles em objetos plain (sem binario)\n   vira lanes tipadas + entrada slim com slot, dya/fb materializam; (3)\n   catalogo behaviours plain e liberado apos anexar behaviour a todos\n   (nova carreira/aplicar mod recarregam, como o world.players da v13).\n   Float/fora de faixa nao entra no store: fica marcador v15. */\nconst __wlfX=(()=>{let cache=new WeakMap(),cachePrev=new WeakMap();const ids=new WeakMap();\nconst saveMemo=new Map();let deferredCount=0,pendingState=null,pendingTimer=0;\nlet catalogSlimTried=!1,behavioursTried=!1;const compactFailed=new Set();\nfunction rotateCache(){if(!cacheCount)return;cachePrev=cache;cache=new WeakMap();cacheCount=0}\nlet tierMode="region",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nlet catalogSlimmed=!1,behavioursFreed=!1;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nconst intLane=v=>Number.isInteger(v)&&v>=1&&v<=100;\n/* ---- store tipado generico (lanes do desenho: 24+9+mascaras+rating/refAge) ---- */\nfunction makeStore(){let cap=1024,n=0;const free=[];\n let vals=new Uint8Array(cap*24),comps=new Uint8Array(cap*9),\n  maskV=new Uint32Array(cap),maskC=new Uint16Array(cap),\n  rating=new Uint8Array(cap),refAge=new Uint8Array(cap),refAgeHas=new Uint8Array(cap);\n function grow(){const c2=cap*2;\n  const nv=new Uint8Array(c2*24);nv.set(vals);vals=nv;\n  const nc=new Uint8Array(c2*9);nc.set(comps);comps=nc;\n  const nmv=new Uint32Array(c2);nmv.set(maskV);maskV=nmv;\n  const nmc=new Uint16Array(c2);nmc.set(maskC);maskC=nmc;\n  const nr=new Uint8Array(c2);nr.set(rating);rating=nr;\n  const na=new Uint8Array(c2);na.set(refAge);refAge=na;\n  const nah=new Uint8Array(c2);nah.set(refAgeHas);refAgeHas=nah;cap=c2}\n function eligible(p){if(!p||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n  if(!intLane(p.rating))return!1;\n  if(p.referenceAge!==void 0&&!(Number.isInteger(p.referenceAge)&&p.referenceAge>=0&&p.referenceAge<=255))return!1;\n  for(const k of Object.keys(p))\n   if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n  for(const k of Object.keys(p.values))if(!_y.includes(k)||!intLane(p.values[k]))return!1;\n  if(p.components)for(const k of Object.keys(p.components))\n   if(!XD.includes(k)||!intLane(p.components[k]))return!1;\n  return!0}\n function write(slot,p){maskV[slot]=0;maskC[slot]=0;\n  _y.forEach((k,j)=>{const v=p.values[k];\n   if(v!==void 0){vals[slot*24+j]=v;maskV[slot]|=1<<j}});\n  XD.forEach((k,j)=>{const v=p.components?.[k];\n   if(v!==void 0){comps[slot*9+j]=v;maskC[slot]|=1<<j}});\n  rating[slot]=p.rating;\n  refAgeHas[slot]=p.referenceAge!==void 0?1:0;\n  refAge[slot]=p.referenceAge??0}\n function alloc(p,slot){if(!eligible(p))return-1;\n  if(slot===void 0||slot<0){slot=free.length?free.pop():n++;\n   if(slot>=cap)grow()}\n  write(slot,p);return slot}\n function materialize(slot,ratingOverride,refAgeOverride){\n  if(slot===void 0||slot<0||slot>=n)return;\n  const values={};_y.forEach((k,j)=>{if(maskV[slot]>>j&1)values[k]=vals[slot*24+j]});\n  const c={version:2,source:"wlf",\n   rating:ratingOverride!==void 0?ratingOverride:rating[slot],values};\n  if(maskC[slot]){const components={};\n   XD.forEach((k,j)=>{if(maskC[slot]>>j&1)components[k]=comps[slot*9+j]});\n   c.components=components}\n  const ra=refAgeOverride!==void 0?refAgeOverride:\n   refAgeHas[slot]?refAge[slot]:void 0;\n  if(ra!==void 0)c.referenceAge=ra;\n  return c}\n return{eligible,alloc,materialize,\n  release(slot){if(slot>=0&&slot<n)free.push(slot)},\n  reset(){n=0;free.length=0},\n  size:()=>n,bytes:()=>vals.byteLength+comps.byteLength+maskV.byteLength+\n   maskC.byteLength+rating.byteLength+refAge.byteLength+refAgeHas.byteLength}}\nconst PStore=makeStore(),CStore=makeStore();\nconst playerIdx=new Map();\nfunction releasePlayer(id){const s=playerIdx.get(id);\n if(s!==void 0){playerIdx.delete(id);saveMemo.delete(s);PStore.release(s)}}\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction catSlot(id){try{const e=md().abilityProfiles?.players?.[id];\n  const s=e?.abilityProfile?.slot;\n  return Number.isInteger(s)?s:void 0}catch{return}}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p)||cachePrev.get(p);if(hit)return hit}\n let full;\n if(Number.isInteger(p.slot))full=CStore.materialize(p.slot,p.rating);\n if(!full&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&playerIdx.has(id))\n  full=PStore.materialize(playerIdx.get(id),p.rating,p.referenceAge);\n if(!full&&catalogSlimmed){const s=catSlot(id);\n  if(s!==void 0){const base=CStore.materialize(s);\n   if(base){const values={...base.values,...p.values};\n    for(const k of p.dropV||[])delete values[k];\n    const components={...base.components,...p.components};\n    for(const k of p.dropC||[])delete components[k];\n    full={version:2,source:"wlf",rating:p.rating,values};\n    if(Object.keys(components).length)full.components=components;\n    if(p.referenceAge!==void 0)full.referenceAge=p.referenceAge}}}\n if(!full){try{full=J_n(id,p,md().abilityProfiles)}catch{}}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192)rotateCache(),cacheCount=1;\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n if(Number.isInteger(p.slot))return CStore.materialize(p.slot,p.rating);\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction catEntry(id,entry){const s=entry?.abilityProfile?.slot;\n if(!Number.isInteger(s))return entry;\n const full=CStore.materialize(s,entry.abilityProfile.rating);\n return full?{...entry,abilityProfile:full}:entry}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction markerFor(player,p,cat){const marker={ref:1,version:2,source:"wlf",\n  rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n return marker}\nfunction storeExpensive(player,p,marker){\n const keys=Object.keys(marker.values||{}).length+\n  Object.keys(marker.components||{}).length;\n if(marker.full!==1&&keys<8)return null;\n if(!PStore.eligible(p))return null;\n const slot=PStore.alloc(p,playerIdx.get(player.id));\n if(slot<0)return null;\n saveMemo.delete(slot);\n const slim={ref:1,version:2,source:"wlf",rating:p.rating};\n if(p.referenceAge!==void 0)slim.referenceAge=p.referenceAge;\n if(!sameProfile(PStore.materialize(slot),p)){\n  if(!playerIdx.has(player.id))PStore.release(slot);return null}\n playerIdx.set(player.id,slot);\n return slim}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker=markerFor(player,p,cat);\n const slim=storeExpensive(player,p,marker);\n if(slim){ids.set(slim,player.id);player.abilityProfile=slim;return!0}\n releasePlayer(player.id);\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n releasePlayer(player.id);\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction saveMarker(id){const slot=playerIdx.get(id);\n if(slot===void 0)return;\n let m=saveMemo.get(slot);\n if(!m){const p=PStore.materialize(slot);if(!p)return;\n  let cat;try{cat=dya(id)?.abilityProfile}catch{}\n  if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n  m=markerFor({id},p,cat);saveMemo.set(slot,m)}\n return{...m,...m.values?{values:{...m.values}}:{},\n  ...m.components?{components:{...m.components}}:{},\n  ...m.dropV?{dropV:[...m.dropV]}:{},...m.dropC?{dropC:[...m.dropC]}:{}}}\nfunction isStoredMarker(p){return isRef(p)&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&\n ids.get(p)!==void 0&&playerIdx.has(ids.get(p))}\nfunction savePlayer(f,careerHistory){\n if(isStoredMarker(f.abilityProfile)){\n  const m=saveMarker(f.id);\n  if(m)return{...f,abilityProfile:m,\n   ...(careerHistory!==void 0?{careerHistory}:{})}}\n return careerHistory!==void 0?{...f,careerHistory}:f}\nfunction saveField(k,h,qje){\n if(k==="careerHistory"&&Array.isArray(h)&&h.length)return qje(h);\n if(k==="abilityProfile"&&isStoredMarker(h)){\n  const m=saveMarker(ids.get(h));if(m)return m}\n return h}\nfunction plainPlayers(obj){try{\n  if(!obj||typeof obj!=="object"||Array.isArray(obj))return!1;\n  let first;for(const k in obj){first=k;break}\n  if(first===void 0)return!1;\n  const d=Object.getOwnPropertyDescriptor(obj,first);\n  return !!d&&typeof d.value==="object"&&d.value!==null}catch{return!1}}\nfunction slimCatalog(){if(catalogSlimmed||catalogSlimTried||!gate())return 0;\n let cat;try{cat=md().abilityProfiles}catch{return 0}\n if(!cat||cat.version!==1)return 0;\n if(!plainPlayers(cat.players)){catalogSlimTried=!0;return 0}\n try{const sample=Object.keys(cat.players)[0];\n  if(typeof scores==="function"&&scores(cat,sample)){catalogSlimTried=!0;return 0}}catch{}\n try{LFo()}catch{}\n let slimmed=0;\n for(const[id,entry]of Object.entries(cat.players)){\n  const p=entry?.abilityProfile;\n  if(!p||Number.isInteger(p.slot))continue;\n  const slot=CStore.alloc(p);\n  if(slot<0)continue;\n  entry.abilityProfile={ref:1,version:2,source:"wlf",rating:p.rating,slot};\n  slimmed++}\n if(slimmed){catalogSlimmed=!0;globalThis.__wlfCatalogFreed=1}\n return slimmed}\nlet behStore=null;\nfunction freeBehaviours(){if(behavioursFreed||behavioursTried||!gate())return 0;\n let beh;try{beh=md().behaviours}catch{return 0}\n if(!beh||beh.version!==1)return 0;\n if(!plainPlayers(beh.players)){behavioursTried=!0;return 0}\n const ids=Object.keys(beh.players).sort();\n const lanes=new Int16Array(ids.length*4),mask=new Uint8Array(ids.length);\n const KEYS=["shot","takeOn","longPass","cross"];\n ids.forEach((id,i)=>{let b;try{b=$9o(beh.players[id])}catch{}\n  if(!b)return;\n  KEYS.forEach((k,j)=>{if(b[k]!==void 0){\n   lanes[i*4+j]=Math.round(b[k]*1e3);mask[i]|=1<<j}})});\n behStore={ids,lanes,mask};\n beh.players={};behavioursFreed=!0;globalThis.__wlfCatalogFreed=1;\n return ids.length}\nfunction attachBehaviour(player){if(!behStore||player.behaviour)return player;\n const{ids,lanes,mask}=behStore;\n let lo=0,hi=ids.length-1;\n while(lo<=hi){const mid=(lo+hi)>>1;\n  if(ids[mid]===player.id){\n   if(mask[mid]){const b={},KEYS=["shot","takeOn","longPass","cross"];\n    KEYS.forEach((k,j)=>{if(mask[mid]>>j&1)b[k]=lanes[mid*4+j]/1e3});\n    player.behaviour=b}\n   return player}\n  if(ids[mid]<player.id)lo=mid+1;else hi=mid-1}\n return player}\nfunction freePacks(store){try{\n  const seen=new Set();\n  const clear=(obj,key)=>{try{const t=obj?.[key];\n    if(t&&typeof t==="object"&&!seen.has(t)){seen.add(t);\n     if(plainPlayers(t.players))t.players={}}}catch{}};\n  const worlds=[];\n  try{worlds.push(store?.activeMods?.().merged?.world)}catch{}\n  for(const p of store?.modPacks||[])worlds.push(p?.world,p);\n  worlds.push(store?.ownWorldFiles);\n  let cat;try{cat=md().abilityProfiles}catch{}\n  for(const w of worlds){if(!w||typeof w!=="object")continue;\n   clear(w,"behaviours");\n   if(catalogSlimmed&&w.abilityProfiles&&w.abilityProfiles!==cat)\n    clear(w,"abilityProfiles")}\n }catch{}}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweepInner(state,budget=4000){if(!state?.teams||!state?.playersMap||!gate())return null;\n const creating=!state.currentView;\n if(creating){playerIdx.clear();PStore.reset();saveMemo.clear();\n  compactFailed.clear();deferredCount=0;budget=1e9}\n let left=budget,deferred=0;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,deferred:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour&&(inTier||keep.has(player.id)))try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(isRef(player.abilityProfile)){const mk=player.abilityProfile;\n   const kk=Object.keys(mk.values||{}).length+Object.keys(mk.components||{}).length;\n   if((mk.full===1||kk>=8)&&!playerIdx.has(player.id)&&!compactFailed.has(player.id)){\n    if(left>0){left--;const full=expand(player.id,mk,!1);\n     if(full){const slim=storeExpensive(player,full,mk);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}\n      else compactFailed.add(player.id)}\n     else compactFailed.add(player.id)}\n    else deferred++}}\n  else if(player.abilityProfile&&!compactFailed.has(player.id)){\n   if(left>0){left--;if(compact(player))st.compacted++;\n    else compactFailed.add(player.id)}else deferred++}\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n st.deferred=deferred;deferredCount=deferred;\n if(!deferred){st.catalogSlimmed=slimCatalog();st.behavioursFreed=freeBehaviours()}\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n if(deferred)scheduleDeferred(state);\n return st}\nfunction loadPlayersInner(state,catalogFn){\n playerIdx.clear();PStore.reset();saveMemo.clear();\n cache=new WeakMap();cachePrev=new WeakMap();cacheCount=0;\n let left=12000,deferred=0;\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,load:!0,deferred:0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour&&(inTier||keep.has(player.id)))try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){\n    const marker=player.abilityProfile;\n    const keys=Object.keys(marker.values||{}).length+\n     Object.keys(marker.components||{}).length;\n    if((marker.full===1||keys>=8)&&!compactFailed.has(player.id)){\n     if(left<=0){deferred++;st.markers++;return}\n     left--;\n     const full=expand(player.id,marker,!1);\n     if(full){const slim=storeExpensive(player,full,marker);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}\n      else compactFailed.add(player.id)}\n     else compactFailed.add(player.id)}\n    st.markers++;return}\n   let full;\n   if(catalogSlimmed)full=expand(player.id,player.abilityProfile,!1);\n   else{try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n    if(!full)full=fullRef(player.abilityProfile)}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&left>0){left--;\n   if(compact(player))st.compacted++;else if(player.abilityProfile)st.keptFull++}\n  else if(mobile&&country&&!inTier&&!keep.has(player.id)&&\n   player.abilityProfile&&!isRef(player.abilityProfile)){deferred++;st.keptFull++}\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile)){st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n st.deferred=deferred;deferredCount=deferred;\n if(mobile&&country){if(!deferred){st.catalogSlimmed=slimCatalog();\n   st.behavioursFreed=freeBehaviours()}\n  lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n  if(deferred)scheduleDeferred(state)}\n crumbEvent(state,"load");\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\n\nfunction recordErr(e,src){try{const m=String(e?.message||e).slice(0,220);\n globalThis.__wlfLastError=src+": "+m;\n if(crumb){crumb.err={src,msg:m,ts:Date.now()};crumbSave()}}catch{}}\nfunction sweep(state,budget){try{return sweepInner(state,budget)}\n catch(e){recordErr(e,"sweep");deferredCount=0;return null}}\nfunction loadPlayers(state,catalogFn){try{return loadPlayersInner(state,catalogFn)}\n catch(e){recordErr(e,"loadPlayers");return null}}\nfunction scheduleDeferred(state){pendingState=state;\n if(pendingTimer||typeof setTimeout!=="function")return;\n pendingTimer=setTimeout(()=>{pendingTimer=0;\n  if(!pendingState||deferredCount<=0)return;\n  const v=pendingState.currentView;\n  if(v==="MAIN_MENU"||v==="NEW_GAME"){scheduleDeferred(pendingState);return}\n  sweep(pendingState,2000)},900)}\n/* ---- breadcrumb leve L5: localStorage, so eventos, try/catch em tudo ---- */\nconst CRUMB_KEY="wlf:crumb:v1";let crumb=null,crumbEvicts=0;\nfunction crumbSave(){try{if(!crumb)return;let t=JSON.stringify(crumb);\n if(t.length>1000)t=JSON.stringify({...crumb,ring:[]});\n localStorage.setItem(CRUMB_KEY,t)}catch{}}\nfunction crumbSnap(state,act){const st=lastStats||{};\n return{view:state?.currentView||crumb?.last?.view||"?",act,\n  date:state?.calendarDate||crumb?.last?.date||null,\n  season:state?.seasonYear??crumb?.last?.season??null,ts:Date.now(),\n  markers:st.markers??null,stored:playerIdx.size,cache:cacheCount,\n  deferred:deferredCount,evicts:crumbEvicts,\n  imgs:typeof document!=="undefined"?document.images?.length??null:null}}\nfunction crumbEvent(state,act){try{if(!crumb)return;\n  crumb.last=crumbSnap(state,act);crumb.clean=!1;\n  crumb.ring=[...(crumb.ring||[]),{view:crumb.last.view,act,\n   date:crumb.last.date,ts:crumb.last.ts}].slice(-8);\n  crumbSave()}catch{}}\nfunction crumbBanner(prev){try{\n  if(typeof document==="undefined"||!document.body)return;\n  if(document.getElementById("wlf-crumb"))return;\n  const d=document.createElement("div");d.id="wlf-crumb";\n  d.style.cssText="position:fixed;left:8px;right:8px;bottom:8px;z-index:99999;"+\n   "background:#1c1c22;color:#fff;border:1px solid #555;border-radius:10px;"+\n   "padding:10px 12px;font:13px system-ui,sans-serif";\n  const l=prev.last||{};\n  d.textContent=`Fechou sem sair limpo: tela ${l.view||"?"}, dia ${l.date||"?"} `+\n   `temporada ${l.season??"?"}, ação ${l.act||"?"}, ${l.markers??"?"} marcadores, `+\n   `${l.cache??"?"} expandidos em cache, ${l.deferred??0} compactações pendentes, `+\n   `boot nº ${prev.boots}. `+(prev.err?`Erro: ${prev.err.src}: ${prev.err.msg} `:"");\n  const b=document.createElement("button");b.textContent="OK";\n  b.onclick=()=>{try{crumb.ack=prev.boots;crumbSave()}catch{}d.remove()};\n  d.append(b);document.body.append(d)}catch{}}\nfunction crumbInit(){try{\n  if(typeof localStorage==="undefined")return;\n  let prev=null;try{prev=JSON.parse(localStorage.getItem(CRUMB_KEY)||"null")}catch{}\n  const crashed=prev&&prev.clean===!1&&prev.boots>=1&&prev.ack!==prev.boots;\n  crumb={boots:(prev?.boots||0)+1,clean:!1,last:prev?.last||null,\n   ring:prev?.ring||[],ack:prev?.ack||0};\n  crumbSave();\n  if(typeof addEventListener==="function"){\n   addEventListener("pagehide",()=>{try{crumb.clean=!0;crumbSave()}catch{}});\n   addEventListener("visibilitychange",()=>{try{\n     if(document.visibilityState==="hidden"){crumb.clean=!0;crumbSave()}\n     else{crumb.clean=!1;crumbSave()}}catch{}});\n   addEventListener("wlf:save",e=>crumbEvent(null,"save:"+(e?.detail?.phase||"?")))}\n  if(crashed&&typeof setTimeout==="function"){\n   setTimeout(()=>crumbBanner(prev),1500);\n   setTimeout(()=>crumbBanner(prev),5000)}\n }catch{}}\ncrumbInit();\nconst api={isRef,fullRef,expand,prof,profOf,catEntry,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,savePlayer,saveField,saveMarker,\n release:player=>releasePlayer(player?.id),slimCatalog,freeBehaviours,freePacks,\n attachBehaviour,recordErr,\n clearCache(){/* L5: evict de navegacao nao limpa; teto e a rotacao */},\n crumbView:(view,state)=>crumbEvent(state,"view:"+view),\n crumbDay:state=>crumbEvent(state,"dia"),\n crumbEvict:()=>{crumbEvicts++},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode,\n storeStats:()=>({playerSlots:PStore.size(),catalogSlots:CStore.size(),\n  playerIdx:playerIdx.size,catalogSlimmed,behavioursFreed,cacheCount,deferredCount,\n  bytes:PStore.bytes()+CStore.bytes()})};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM')
ENXUTA_PATCHES_L8 = [[['/* WLF enxuta v20 (L7 criacao: sweep/load nunca derrubam o jogo;\n   erro da enxuta vai p/ breadcrumb e a criacao segue com perfil cheio;\n   fatias deferred menores). Historico v17 (L5 fechamento rapido sobre v16): cache de expandidos em\n   duas geracoes sem wipe (clearCache de navegacao nao limpa; teto=rotacao), saveMarker\n   memoizado por slot, compactacao/store no load e no sweep com orcamento\n   fatiado (resto em fatias via setTimeout, atributo exato igual), breadcrumb\n   leve em localStorage (ultima tela/acao/dia/contadores + banner se a sessao\n   anterior fechou sem sair limpo). aRe/tla/setView/saveAfterStep sao patches\n   L5 fora do helper. Historico v16: store tipado onde o marcador v15 e caro + catalogo plain\n   liberado. Medido (V8): marcador delta v15 custa ~35 B/jogador incremental\n   (3,8 MB/107k) e ja e o minimo save-safe (ref:1/version/source/rating);\n   trocar por slot/shared economiza isso mas quebra save/GPa/versao ou exige\n   injecao em todo caminho de serializacao. O catalogo real do mod ja e\n   binario tipado (mobile-profiles.mjs, Proxy+bytes): duplicar os valores\n   fora da regiao num store novo + Map custa MAIS que o marcador. Por isso o\n   store tipado entra so onde ele ganha: (1) marcador caro (full:1 sem\n   catalogo/newgen ou delta com >=8 chaves) vira lanes tipadas + marcador\n   slim, com o save injetando o marcador v15 exato (delta ou full) no\n   savePreps; (2) catalogo abilityProfiles em objetos plain (sem binario)\n   vira lanes tipadas + entrada slim com slot, dya/fb materializam; (3)\n   catalogo behaviours plain e liberado apos anexar behaviour a todos\n   (nova carreira/aplicar mod recarregam, como o world.players da v13).\n   Float/fora de faixa nao entra no store: fica marcador v15. */\nconst __wlfX=(()=>{let cache=new WeakMap(),cachePrev=new WeakMap();const ids=new WeakMap();\nconst saveMemo=new Map();let deferredCount=0,pendingState=null,pendingTimer=0;\nlet catalogSlimTried=!1,behavioursTried=!1;const compactFailed=new Set();\nfunction rotateCache(){if(!cacheCount)return;cachePrev=cache;cache=new WeakMap();cacheCount=0}\nlet tierMode="region",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nlet catalogSlimmed=!1,behavioursFreed=!1;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nconst intLane=v=>Number.isInteger(v)&&v>=1&&v<=100;\n/* ---- store tipado generico (lanes do desenho: 24+9+mascaras+rating/refAge) ---- */\nfunction makeStore(){let cap=1024,n=0;const free=[];\n let vals=new Uint8Array(cap*24),comps=new Uint8Array(cap*9),\n  maskV=new Uint32Array(cap),maskC=new Uint16Array(cap),\n  rating=new Uint8Array(cap),refAge=new Uint8Array(cap),refAgeHas=new Uint8Array(cap);\n function grow(){const c2=cap*2;\n  const nv=new Uint8Array(c2*24);nv.set(vals);vals=nv;\n  const nc=new Uint8Array(c2*9);nc.set(comps);comps=nc;\n  const nmv=new Uint32Array(c2);nmv.set(maskV);maskV=nmv;\n  const nmc=new Uint16Array(c2);nmc.set(maskC);maskC=nmc;\n  const nr=new Uint8Array(c2);nr.set(rating);rating=nr;\n  const na=new Uint8Array(c2);na.set(refAge);refAge=na;\n  const nah=new Uint8Array(c2);nah.set(refAgeHas);refAgeHas=nah;cap=c2}\n function eligible(p){if(!p||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n  if(!intLane(p.rating))return!1;\n  if(p.referenceAge!==void 0&&!(Number.isInteger(p.referenceAge)&&p.referenceAge>=0&&p.referenceAge<=255))return!1;\n  for(const k of Object.keys(p))\n   if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n  for(const k of Object.keys(p.values))if(!_y.includes(k)||!intLane(p.values[k]))return!1;\n  if(p.components)for(const k of Object.keys(p.components))\n   if(!XD.includes(k)||!intLane(p.components[k]))return!1;\n  return!0}\n function write(slot,p){maskV[slot]=0;maskC[slot]=0;\n  _y.forEach((k,j)=>{const v=p.values[k];\n   if(v!==void 0){vals[slot*24+j]=v;maskV[slot]|=1<<j}});\n  XD.forEach((k,j)=>{const v=p.components?.[k];\n   if(v!==void 0){comps[slot*9+j]=v;maskC[slot]|=1<<j}});\n  rating[slot]=p.rating;\n  refAgeHas[slot]=p.referenceAge!==void 0?1:0;\n  refAge[slot]=p.referenceAge??0}\n function alloc(p,slot){if(!eligible(p))return-1;\n  if(slot===void 0||slot<0){slot=free.length?free.pop():n++;\n   if(slot>=cap)grow()}\n  write(slot,p);return slot}\n function materialize(slot,ratingOverride,refAgeOverride){\n  if(slot===void 0||slot<0||slot>=n)return;\n  const values={};_y.forEach((k,j)=>{if(maskV[slot]>>j&1)values[k]=vals[slot*24+j]});\n  const c={version:2,source:"wlf",\n   rating:ratingOverride!==void 0?ratingOverride:rating[slot],values};\n  if(maskC[slot]){const components={};\n   XD.forEach((k,j)=>{if(maskC[slot]>>j&1)components[k]=comps[slot*9+j]});\n   c.components=components}\n  const ra=refAgeOverride!==void 0?refAgeOverride:\n   refAgeHas[slot]?refAge[slot]:void 0;\n  if(ra!==void 0)c.referenceAge=ra;\n  return c}\n return{eligible,alloc,materialize,\n  release(slot){if(slot>=0&&slot<n)free.push(slot)},\n  reset(){n=0;free.length=0},\n  size:()=>n,bytes:()=>vals.byteLength+comps.byteLength+maskV.byteLength+\n   maskC.byteLength+rating.byteLength+refAge.byteLength+refAgeHas.byteLength}}\nconst PStore=makeStore(),CStore=makeStore();\nconst playerIdx=new Map();\nfunction releasePlayer(id){const s=playerIdx.get(id);\n if(s!==void 0){playerIdx.delete(id);saveMemo.delete(s);PStore.release(s)}}\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction catSlot(id){try{const e=md().abilityProfiles?.players?.[id];\n  const s=e?.abilityProfile?.slot;\n  return Number.isInteger(s)?s:void 0}catch{return}}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p)||cachePrev.get(p);if(hit)return hit}\n let full;\n if(Number.isInteger(p.slot))full=CStore.materialize(p.slot,p.rating);\n if(!full&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&playerIdx.has(id))\n  full=PStore.materialize(playerIdx.get(id),p.rating,p.referenceAge);\n if(!full&&catalogSlimmed){const s=catSlot(id);\n  if(s!==void 0){const base=CStore.materialize(s);\n   if(base){const values={...base.values,...p.values};\n    for(const k of p.dropV||[])delete values[k];\n    const components={...base.components,...p.components};\n    for(const k of p.dropC||[])delete components[k];\n    full={version:2,source:"wlf",rating:p.rating,values};\n    if(Object.keys(components).length)full.components=components;\n    if(p.referenceAge!==void 0)full.referenceAge=p.referenceAge}}}\n if(!full){try{full=J_n(id,p,md().abilityProfiles)}catch{}}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192)rotateCache(),cacheCount=1;\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n if(Number.isInteger(p.slot))return CStore.materialize(p.slot,p.rating);\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction catEntry(id,entry){const s=entry?.abilityProfile?.slot;\n if(!Number.isInteger(s))return entry;\n const full=CStore.materialize(s,entry.abilityProfile.rating);\n return full?{...entry,abilityProfile:full}:entry}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction markerFor(player,p,cat){const marker={ref:1,version:2,source:"wlf",\n  rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n return marker}\nfunction storeExpensive(player,p,marker){\n const keys=Object.keys(marker.values||{}).length+\n  Object.keys(marker.components||{}).length;\n if(marker.full!==1&&keys<8)return null;\n if(!PStore.eligible(p))return null;\n const slot=PStore.alloc(p,playerIdx.get(player.id));\n if(slot<0)return null;\n saveMemo.delete(slot);\n const slim={ref:1,version:2,source:"wlf",rating:p.rating};\n if(p.referenceAge!==void 0)slim.referenceAge=p.referenceAge;\n if(!sameProfile(PStore.materialize(slot),p)){\n  if(!playerIdx.has(player.id))PStore.release(slot);return null}\n playerIdx.set(player.id,slot);\n return slim}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker=markerFor(player,p,cat);\n const slim=storeExpensive(player,p,marker);\n if(slim){ids.set(slim,player.id);player.abilityProfile=slim;return!0}\n releasePlayer(player.id);\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n releasePlayer(player.id);\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction saveMarker(id){const slot=playerIdx.get(id);\n if(slot===void 0)return;\n let m=saveMemo.get(slot);\n if(!m){const p=PStore.materialize(slot);if(!p)return;\n  let cat;try{cat=dya(id)?.abilityProfile}catch{}\n  if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n  m=markerFor({id},p,cat);saveMemo.set(slot,m)}\n return{...m,...m.values?{values:{...m.values}}:{},\n  ...m.components?{components:{...m.components}}:{},\n  ...m.dropV?{dropV:[...m.dropV]}:{},...m.dropC?{dropC:[...m.dropC]}:{}}}\nfunction isStoredMarker(p){return isRef(p)&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&\n ids.get(p)!==void 0&&playerIdx.has(ids.get(p))}\nfunction savePlayer(f,careerHistory){\n if(isStoredMarker(f.abilityProfile)){\n  const m=saveMarker(f.id);\n  if(m)return{...f,abilityProfile:m,\n   ...(careerHistory!==void 0?{careerHistory}:{})}}\n return careerHistory!==void 0?{...f,careerHistory}:f}\nfunction saveField(k,h,qje){\n if(k==="careerHistory"&&Array.isArray(h)&&h.length)return qje(h);\n if(k==="abilityProfile"&&isStoredMarker(h)){\n  const m=saveMarker(ids.get(h));if(m)return m}\n return h}\nfunction plainPlayers(obj){try{\n  if(!obj||typeof obj!=="object"||Array.isArray(obj))return!1;\n  let first;for(const k in obj){first=k;break}\n  if(first===void 0)return!1;\n  const d=Object.getOwnPropertyDescriptor(obj,first);\n  return !!d&&typeof d.value==="object"&&d.value!==null}catch{return!1}}\nfunction slimCatalog(){if(catalogSlimmed||catalogSlimTried||!gate())return 0;\n let cat;try{cat=md().abilityProfiles}catch{return 0}\n if(!cat||cat.version!==1)return 0;\n if(!plainPlayers(cat.players)){catalogSlimTried=!0;return 0}\n try{const sample=Object.keys(cat.players)[0];\n  if(typeof scores==="function"&&scores(cat,sample)){catalogSlimTried=!0;return 0}}catch{}\n try{LFo()}catch{}\n let slimmed=0;\n for(const[id,entry]of Object.entries(cat.players)){\n  const p=entry?.abilityProfile;\n  if(!p||Number.isInteger(p.slot))continue;\n  const slot=CStore.alloc(p);\n  if(slot<0)continue;\n  entry.abilityProfile={ref:1,version:2,source:"wlf",rating:p.rating,slot};\n  slimmed++}\n if(slimmed){catalogSlimmed=!0;globalThis.__wlfCatalogFreed=1}\n return slimmed}\nlet behStore=null;\nfunction freeBehaviours(){if(behavioursFreed||behavioursTried||!gate())return 0;\n let beh;try{beh=md().behaviours}catch{return 0}\n if(!beh||beh.version!==1)return 0;\n if(!plainPlayers(beh.players)){behavioursTried=!0;return 0}\n const ids=Object.keys(beh.players).sort();\n const lanes=new Int16Array(ids.length*4),mask=new Uint8Array(ids.length);\n const KEYS=["shot","takeOn","longPass","cross"];\n ids.forEach((id,i)=>{let b;try{b=$9o(beh.players[id])}catch{}\n  if(!b)return;\n  KEYS.forEach((k,j)=>{if(b[k]!==void 0){\n   lanes[i*4+j]=Math.round(b[k]*1e3);mask[i]|=1<<j}})});\n behStore={ids,lanes,mask};\n beh.players={};behavioursFreed=!0;globalThis.__wlfCatalogFreed=1;\n return ids.length}\nfunction attachBehaviour(player){if(!behStore||player.behaviour)return player;\n const{ids,lanes,mask}=behStore;\n let lo=0,hi=ids.length-1;\n while(lo<=hi){const mid=(lo+hi)>>1;\n  if(ids[mid]===player.id){\n   if(mask[mid]){const b={},KEYS=["shot","takeOn","longPass","cross"];\n    KEYS.forEach((k,j)=>{if(mask[mid]>>j&1)b[k]=lanes[mid*4+j]/1e3});\n    player.behaviour=b}\n   return player}\n  if(ids[mid]<player.id)lo=mid+1;else hi=mid-1}\n return player}\nfunction freePacks(store){try{\n  const seen=new Set();\n  const clear=(obj,key)=>{try{const t=obj?.[key];\n    if(t&&typeof t==="object"&&!seen.has(t)){seen.add(t);\n     if(plainPlayers(t.players))t.players={}}}catch{}};\n  const worlds=[];\n  try{worlds.push(store?.activeMods?.().merged?.world)}catch{}\n  for(const p of store?.modPacks||[])worlds.push(p?.world,p);\n  worlds.push(store?.ownWorldFiles);\n  let cat;try{cat=md().abilityProfiles}catch{}\n  for(const w of worlds){if(!w||typeof w!=="object")continue;\n   clear(w,"behaviours");\n   if(catalogSlimmed&&w.abilityProfiles&&w.abilityProfiles!==cat)\n    clear(w,"abilityProfiles")}\n }catch{}}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweepInner(state,budget=4000){if(!state?.teams||!state?.playersMap||!gate())return null;\n let left=budget,deferred=0;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,deferred:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour&&(inTier||keep.has(player.id)))try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(isRef(player.abilityProfile)){const mk=player.abilityProfile;\n   const kk=Object.keys(mk.values||{}).length+Object.keys(mk.components||{}).length;\n   if((mk.full===1||kk>=8)&&!playerIdx.has(player.id)&&!compactFailed.has(player.id)){\n    if(left>0){left--;const full=expand(player.id,mk,!1);\n     if(full){const slim=storeExpensive(player,full,mk);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}\n      else compactFailed.add(player.id)}\n     else compactFailed.add(player.id)}\n    else deferred++}}\n  else if(player.abilityProfile&&!compactFailed.has(player.id)){\n   if(left>0){left--;if(compact(player))st.compacted++;\n    else compactFailed.add(player.id)}else deferred++}\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n st.deferred=deferred;deferredCount=deferred;\n if(!deferred){st.catalogSlimmed=slimCatalog();st.behavioursFreed=freeBehaviours()}\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n if(deferred)scheduleDeferred(state);\n return st}\nfunction loadPlayersInner(state,catalogFn){\n playerIdx.clear();PStore.reset();saveMemo.clear();\n cache=new WeakMap();cachePrev=new WeakMap();cacheCount=0;\n let left=12000,deferred=0;\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,load:!0,deferred:0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour&&(inTier||keep.has(player.id)))try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){\n    const marker=player.abilityProfile;\n    const keys=Object.keys(marker.values||{}).length+\n     Object.keys(marker.components||{}).length;\n    if((marker.full===1||keys>=8)&&!compactFailed.has(player.id)){\n     if(left<=0){deferred++;st.markers++;return}\n     left--;\n     const full=expand(player.id,marker,!1);\n     if(full){const slim=storeExpensive(player,full,marker);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}\n      else compactFailed.add(player.id)}\n     else compactFailed.add(player.id)}\n    st.markers++;return}\n   let full;\n   if(catalogSlimmed)full=expand(player.id,player.abilityProfile,!1);\n   else{try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n    if(!full)full=fullRef(player.abilityProfile)}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&left>0){left--;\n   if(compact(player))st.compacted++;else if(player.abilityProfile)st.keptFull++}\n  else if(mobile&&country&&!inTier&&!keep.has(player.id)&&\n   player.abilityProfile&&!isRef(player.abilityProfile)){deferred++;st.keptFull++}\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile)){st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n st.deferred=deferred;deferredCount=deferred;\n if(mobile&&country){if(!deferred){st.catalogSlimmed=slimCatalog();\n   st.behavioursFreed=freeBehaviours()}\n  lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n  if(deferred)scheduleDeferred(state)}\n crumbEvent(state,"load");\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\n\nfunction recordErr(e,src){try{const m=String(e?.message||e).slice(0,220);\n globalThis.__wlfLastError=src+": "+m;\n if(crumb){crumb.err={src,msg:m,ts:Date.now()};crumbSave()}}catch{}}\nfunction sweep(state,budget){try{return sweepInner(state,budget)}\n catch(e){recordErr(e,"sweep");deferredCount=0;return null}}\nfunction loadPlayers(state,catalogFn){try{return loadPlayersInner(state,catalogFn)}\n catch(e){recordErr(e,"loadPlayers");return null}}\nfunction scheduleDeferred(state){pendingState=state;\n if(pendingTimer||typeof setTimeout!=="function")return;\n pendingTimer=setTimeout(()=>{pendingTimer=0;\n  if(!pendingState||deferredCount<=0)return;\n  const v=pendingState.currentView;\n  if(v==="MAIN_MENU"||v==="NEW_GAME"){scheduleDeferred(pendingState);return}\n  sweep(pendingState,2000)},900)}\n/* ---- breadcrumb leve L5: localStorage, so eventos, try/catch em tudo ---- */\nconst CRUMB_KEY="wlf:crumb:v1";let crumb=null,crumbEvicts=0;\nfunction crumbSave(){try{if(!crumb)return;let t=JSON.stringify(crumb);\n if(t.length>1000)t=JSON.stringify({...crumb,ring:[]});\n localStorage.setItem(CRUMB_KEY,t)}catch{}}\nfunction crumbSnap(state,act){const st=lastStats||{};\n return{view:state?.currentView||crumb?.last?.view||"?",act,\n  date:state?.calendarDate||crumb?.last?.date||null,\n  season:state?.seasonYear??crumb?.last?.season??null,ts:Date.now(),\n  markers:st.markers??null,stored:playerIdx.size,cache:cacheCount,\n  deferred:deferredCount,evicts:crumbEvicts,\n  imgs:typeof document!=="undefined"?document.images?.length??null:null}}\nfunction crumbEvent(state,act){try{if(!crumb)return;\n  crumb.last=crumbSnap(state,act);crumb.clean=!1;\n  crumb.ring=[...(crumb.ring||[]),{view:crumb.last.view,act,\n   date:crumb.last.date,ts:crumb.last.ts}].slice(-8);\n  crumbSave()}catch{}}\nfunction crumbBanner(prev){try{\n  if(typeof document==="undefined"||!document.body)return;\n  if(document.getElementById("wlf-crumb"))return;\n  const d=document.createElement("div");d.id="wlf-crumb";\n  d.style.cssText="position:fixed;left:8px;right:8px;bottom:8px;z-index:99999;"+\n   "background:#1c1c22;color:#fff;border:1px solid #555;border-radius:10px;"+\n   "padding:10px 12px;font:13px system-ui,sans-serif";\n  const l=prev.last||{};\n  d.textContent=`Fechou sem sair limpo: tela ${l.view||"?"}, dia ${l.date||"?"} `+\n   `temporada ${l.season??"?"}, ação ${l.act||"?"}, ${l.markers??"?"} marcadores, `+\n   `${l.cache??"?"} expandidos em cache, ${l.deferred??0} compactações pendentes, `+\n   `boot nº ${prev.boots}. `+(prev.err?`Erro: ${prev.err.src}: ${prev.err.msg} `:"");\n  const b=document.createElement("button");b.textContent="OK";\n  b.onclick=()=>{try{crumb.ack=prev.boots;crumbSave()}catch{}d.remove()};\n  d.append(b);document.body.append(d)}catch{}}\nfunction crumbInit(){try{\n  if(typeof localStorage==="undefined")return;\n  let prev=null;try{prev=JSON.parse(localStorage.getItem(CRUMB_KEY)||"null")}catch{}\n  const crashed=prev&&prev.clean===!1&&prev.boots>=1&&prev.ack!==prev.boots;\n  crumb={boots:(prev?.boots||0)+1,clean:!1,last:prev?.last||null,\n   ring:prev?.ring||[],ack:prev?.ack||0};\n  crumbSave();\n  if(typeof addEventListener==="function"){\n   addEventListener("pagehide",()=>{try{crumb.clean=!0;crumbSave()}catch{}});\n   addEventListener("visibilitychange",()=>{try{\n     if(document.visibilityState==="hidden"){crumb.clean=!0;crumbSave()}\n     else{crumb.clean=!1;crumbSave()}}catch{}});\n   addEventListener("wlf:save",e=>crumbEvent(null,"save:"+(e?.detail?.phase||"?")))}\n  if(crashed&&typeof setTimeout==="function"){\n   setTimeout(()=>crumbBanner(prev),1500);\n   setTimeout(()=>crumbBanner(prev),5000)}\n }catch{}}\ncrumbInit();\nconst api={isRef,fullRef,expand,prof,profOf,catEntry,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,savePlayer,saveField,saveMarker,\n release:player=>releasePlayer(player?.id),slimCatalog,freeBehaviours,freePacks,\n attachBehaviour,recordErr,\n clearCache(){/* L5: evict de navegacao nao limpa; teto e a rotacao */},\n crumbView:(view,state)=>crumbEvent(state,"view:"+view),\n crumbDay:state=>crumbEvent(state,"dia"),\n crumbEvict:()=>{crumbEvicts++},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode,\n storeStats:()=>({playerSlots:PStore.size(),catalogSlots:CStore.size(),\n  playerIdx:playerIdx.size,catalogSlimmed,behavioursFreed,cacheCount,deferredCount,\n  bytes:PStore.bytes()+CStore.bytes()})};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM'], '/* WLF enxuta v21 (L8 criacao completa: sweep da criacao compacta tudo antes de state/save, sem deferred concorrendo; reset de stores da carreira antiga). Historico v20 (L7 criacao: sweep/load nunca derrubam o jogo;\n   erro da enxuta vai p/ breadcrumb e a criacao segue com perfil cheio;\n   fatias deferred menores). Historico v17 (L5 fechamento rapido sobre v16): cache de expandidos em\n   duas geracoes sem wipe (clearCache de navegacao nao limpa; teto=rotacao), saveMarker\n   memoizado por slot, compactacao/store no load e no sweep com orcamento\n   fatiado (resto em fatias via setTimeout, atributo exato igual), breadcrumb\n   leve em localStorage (ultima tela/acao/dia/contadores + banner se a sessao\n   anterior fechou sem sair limpo). aRe/tla/setView/saveAfterStep sao patches\n   L5 fora do helper. Historico v16: store tipado onde o marcador v15 e caro + catalogo plain\n   liberado. Medido (V8): marcador delta v15 custa ~35 B/jogador incremental\n   (3,8 MB/107k) e ja e o minimo save-safe (ref:1/version/source/rating);\n   trocar por slot/shared economiza isso mas quebra save/GPa/versao ou exige\n   injecao em todo caminho de serializacao. O catalogo real do mod ja e\n   binario tipado (mobile-profiles.mjs, Proxy+bytes): duplicar os valores\n   fora da regiao num store novo + Map custa MAIS que o marcador. Por isso o\n   store tipado entra so onde ele ganha: (1) marcador caro (full:1 sem\n   catalogo/newgen ou delta com >=8 chaves) vira lanes tipadas + marcador\n   slim, com o save injetando o marcador v15 exato (delta ou full) no\n   savePreps; (2) catalogo abilityProfiles em objetos plain (sem binario)\n   vira lanes tipadas + entrada slim com slot, dya/fb materializam; (3)\n   catalogo behaviours plain e liberado apos anexar behaviour a todos\n   (nova carreira/aplicar mod recarregam, como o world.players da v13).\n   Float/fora de faixa nao entra no store: fica marcador v15. */\nconst __wlfX=(()=>{let cache=new WeakMap(),cachePrev=new WeakMap();const ids=new WeakMap();\nconst saveMemo=new Map();let deferredCount=0,pendingState=null,pendingTimer=0;\nlet catalogSlimTried=!1,behavioursTried=!1;const compactFailed=new Set();\nfunction rotateCache(){if(!cacheCount)return;cachePrev=cache;cache=new WeakMap();cacheCount=0}\nlet tierMode="region",lastSweepAt=0,lastCountry=null,lastStats=null,cacheCount=0;\nlet catalogSlimmed=!1,behavioursFreed=!1;\nconst TOP5=new Set(["ENG","ESP","ITA","GER","FRA"]);\nconst isRef=p=>!!p&&typeof p==="object"&&!Array.isArray(p)&&p.ref===1&&p.version===2&&p.source==="wlf";\nconst num=v=>typeof v==="number"&&Number.isFinite(v);\nconst intLane=v=>Number.isInteger(v)&&v>=1&&v<=100;\n/* ---- store tipado generico (lanes do desenho: 24+9+mascaras+rating/refAge) ---- */\nfunction makeStore(){let cap=1024,n=0;const free=[];\n let vals=new Uint8Array(cap*24),comps=new Uint8Array(cap*9),\n  maskV=new Uint32Array(cap),maskC=new Uint16Array(cap),\n  rating=new Uint8Array(cap),refAge=new Uint8Array(cap),refAgeHas=new Uint8Array(cap);\n function grow(){const c2=cap*2;\n  const nv=new Uint8Array(c2*24);nv.set(vals);vals=nv;\n  const nc=new Uint8Array(c2*9);nc.set(comps);comps=nc;\n  const nmv=new Uint32Array(c2);nmv.set(maskV);maskV=nmv;\n  const nmc=new Uint16Array(c2);nmc.set(maskC);maskC=nmc;\n  const nr=new Uint8Array(c2);nr.set(rating);rating=nr;\n  const na=new Uint8Array(c2);na.set(refAge);refAge=na;\n  const nah=new Uint8Array(c2);nah.set(refAgeHas);refAgeHas=nah;cap=c2}\n function eligible(p){if(!p||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n  if(!intLane(p.rating))return!1;\n  if(p.referenceAge!==void 0&&!(Number.isInteger(p.referenceAge)&&p.referenceAge>=0&&p.referenceAge<=255))return!1;\n  for(const k of Object.keys(p))\n   if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n  for(const k of Object.keys(p.values))if(!_y.includes(k)||!intLane(p.values[k]))return!1;\n  if(p.components)for(const k of Object.keys(p.components))\n   if(!XD.includes(k)||!intLane(p.components[k]))return!1;\n  return!0}\n function write(slot,p){maskV[slot]=0;maskC[slot]=0;\n  _y.forEach((k,j)=>{const v=p.values[k];\n   if(v!==void 0){vals[slot*24+j]=v;maskV[slot]|=1<<j}});\n  XD.forEach((k,j)=>{const v=p.components?.[k];\n   if(v!==void 0){comps[slot*9+j]=v;maskC[slot]|=1<<j}});\n  rating[slot]=p.rating;\n  refAgeHas[slot]=p.referenceAge!==void 0?1:0;\n  refAge[slot]=p.referenceAge??0}\n function alloc(p,slot){if(!eligible(p))return-1;\n  if(slot===void 0||slot<0){slot=free.length?free.pop():n++;\n   if(slot>=cap)grow()}\n  write(slot,p);return slot}\n function materialize(slot,ratingOverride,refAgeOverride){\n  if(slot===void 0||slot<0||slot>=n)return;\n  const values={};_y.forEach((k,j)=>{if(maskV[slot]>>j&1)values[k]=vals[slot*24+j]});\n  const c={version:2,source:"wlf",\n   rating:ratingOverride!==void 0?ratingOverride:rating[slot],values};\n  if(maskC[slot]){const components={};\n   XD.forEach((k,j)=>{if(maskC[slot]>>j&1)components[k]=comps[slot*9+j]});\n   c.components=components}\n  const ra=refAgeOverride!==void 0?refAgeOverride:\n   refAgeHas[slot]?refAge[slot]:void 0;\n  if(ra!==void 0)c.referenceAge=ra;\n  return c}\n return{eligible,alloc,materialize,\n  release(slot){if(slot>=0&&slot<n)free.push(slot)},\n  reset(){n=0;free.length=0},\n  size:()=>n,bytes:()=>vals.byteLength+comps.byteLength+maskV.byteLength+\n   maskC.byteLength+rating.byteLength+refAge.byteLength+refAgeHas.byteLength}}\nconst PStore=makeStore(),CStore=makeStore();\nconst playerIdx=new Map();\nfunction releasePlayer(id){const s=playerIdx.get(id);\n if(s!==void 0){playerIdx.delete(id);saveMemo.delete(s);PStore.release(s)}}\nfunction fullRef(a){if(a?.full!==1||!a.values||!Object.keys(a.values).length)return;\n const r=[];for(const d of _y){if(a.dropV?.includes(d))continue;const u=a.values[d];\n  num(u)&&r.push([d,u])}\n const l=[];for(const d of XD){if(a.dropC?.includes(d))continue;const u=a.components?.[d];\n  num(u)&&l.push([d,u])}\n const c={version:2,source:"wlf",rating:a.rating,values:Object.fromEntries(r)};\n return l.length&&(c.components=Object.fromEntries(l)),\n  a.referenceAge!==void 0&&(c.referenceAge=a.referenceAge),c}\nfunction catSlot(id){try{const e=md().abilityProfiles?.players?.[id];\n  const s=e?.abilityProfile?.slot;\n  return Number.isInteger(s)?s:void 0}catch{return}}\nfunction expand(id,p,useCache=!0){if(!isRef(p))return p;\n if(useCache){const hit=cache.get(p)||cachePrev.get(p);if(hit)return hit}\n let full;\n if(Number.isInteger(p.slot))full=CStore.materialize(p.slot,p.rating);\n if(!full&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&playerIdx.has(id))\n  full=PStore.materialize(playerIdx.get(id),p.rating,p.referenceAge);\n if(!full&&catalogSlimmed){const s=catSlot(id);\n  if(s!==void 0){const base=CStore.materialize(s);\n   if(base){const values={...base.values,...p.values};\n    for(const k of p.dropV||[])delete values[k];\n    const components={...base.components,...p.components};\n    for(const k of p.dropC||[])delete components[k];\n    full={version:2,source:"wlf",rating:p.rating,values};\n    if(Object.keys(components).length)full.components=components;\n    if(p.referenceAge!==void 0)full.referenceAge=p.referenceAge}}}\n if(!full){try{full=J_n(id,p,md().abilityProfiles)}catch{}}\n if(!full)full=fullRef(p);\n if(full&&useCache){if(++cacheCount>8192)rotateCache(),cacheCount=1;\n  cache.set(p,full)}\n return full}\nfunction prof(player){const p=player?.abilityProfile;\n if(!isRef(p))return p;\n return expand(player.id,p)??p}\nfunction profOf(p){if(!isRef(p))return p;\n if(Number.isInteger(p.slot))return CStore.materialize(p.slot,p.rating);\n const id=ids.get(p);return id?expand(id,p):void 0}\nfunction catEntry(id,entry){const s=entry?.abilityProfile?.slot;\n if(!Number.isInteger(s))return entry;\n const full=CStore.materialize(s,entry.abilityProfile.rating);\n return full?{...entry,abilityProfile:full}:entry}\nfunction sameProfile(a,b){if(!a||!b||a.rating!==b.rating)return!1;\n if((a.referenceAge??void 0)!==(b.referenceAge??void 0))return!1;\n const av=a.values||{},bv=b.values||{},ak=Object.keys(av),bk=Object.keys(bv);\n if(ak.length!==bk.length)return!1;\n for(const k of bk)if(av[k]!==bv[k])return!1;\n const ac=a.components||{},bc=b.components||{},ack=Object.keys(ac),bck=Object.keys(bc);\n if(ack.length!==bck.length)return!1;\n for(const k of bck)if(ac[k]!==bc[k])return!1;\n return!0}\nfunction markerFor(player,p,cat){const marker={ref:1,version:2,source:"wlf",\n  rating:p.rating,...cat?{}:{full:1}};\n if(p.referenceAge!==void 0)marker.referenceAge=p.referenceAge;\n const dv={},dc={},dropV=[],dropC=[];\n for(const k of _y){const v=p.values[k],cv=cat?.values?.[k];\n  if(v===void 0){if(cv!==void 0)dropV.push(k)}\n  else if(v!==cv)dv[k]=v}\n for(const k of XD){const v=p.components?.[k],cv=cat?.components?.[k];\n  if(v===void 0){if(cv!==void 0)dropC.push(k)}\n  else if(v!==cv)dc[k]=v}\n if(Object.keys(dv).length)marker.values=dv;\n if(Object.keys(dc).length)marker.components=dc;\n if(dropV.length)marker.dropV=dropV;\n if(dropC.length)marker.dropC=dropC;\n return marker}\nfunction storeExpensive(player,p,marker){\n const keys=Object.keys(marker.values||{}).length+\n  Object.keys(marker.components||{}).length;\n if(marker.full!==1&&keys<8)return null;\n if(!PStore.eligible(p))return null;\n const slot=PStore.alloc(p,playerIdx.get(player.id));\n if(slot<0)return null;\n saveMemo.delete(slot);\n const slim={ref:1,version:2,source:"wlf",rating:p.rating};\n if(p.referenceAge!==void 0)slim.referenceAge=p.referenceAge;\n if(!sameProfile(PStore.materialize(slot),p)){\n  if(!playerIdx.has(player.id))PStore.release(slot);return null}\n playerIdx.set(player.id,slot);\n return slim}\nfunction compact(player){const p=player?.abilityProfile;\n if(!p||isRef(p)||p.version!==2||p.source!=="wlf"||!p.values)return!1;\n if(!num(p.rating)||p.rating<1||p.rating>100)return!1;\n if(p.referenceAge!==void 0&&(!num(p.referenceAge)||p.referenceAge<0))return!1;\n for(const k of Object.keys(p))\n  if(!["version","source","rating","referenceAge","values","components"].includes(k))return!1;\n for(const k of Object.keys(p.values))\n  if(!_y.includes(k)||!num(p.values[k])||p.values[k]<1||p.values[k]>100)return!1;\n if(p.components)for(const k of Object.keys(p.components))\n  if(!XD.includes(k)||!num(p.components[k])||p.components[k]<1||p.components[k]>100)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n const marker=markerFor(player,p,cat);\n const slim=storeExpensive(player,p,marker);\n if(slim){ids.set(slim,player.id);player.abilityProfile=slim;return!0}\n releasePlayer(player.id);\n const full=expand(player.id,marker,!1);\n if(!sameProfile(full,p))return!1;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction promote(player){const p=player?.abilityProfile;\n if(!isRef(p))return!1;\n const f=expand(player.id,p);if(!f)return!1;\n player.abilityProfile={...f,values:{...f.values},\n  ...(f.components?{components:{...f.components}}:{})};\n releasePlayer(player.id);\n return!0}\nfunction migrate(player){if(player.abilityProfile)return!1;\n let cat;try{cat=dya(player.id)?.abilityProfile}catch{}\n if(!cat||cat.version!==2||cat.source!=="wlf")return!1;\n const marker={ref:1,version:2,source:"wlf",\n  rating:Math.min(99,Math.max(1,num(player.rating)?player.rating:cat.rating||1)),\n  referenceAge:num(player.age)?player.age:cat.referenceAge};\n if(marker.referenceAge===void 0)delete marker.referenceAge;\n ids.set(marker,player.id);\n player.abilityProfile=marker;\n return!0}\nfunction saveMarker(id){const slot=playerIdx.get(id);\n if(slot===void 0)return;\n let m=saveMemo.get(slot);\n if(!m){const p=PStore.materialize(slot);if(!p)return;\n  let cat;try{cat=dya(id)?.abilityProfile}catch{}\n  if(cat&&(cat.version!==2||cat.source!=="wlf"))cat=void 0;\n  m=markerFor({id},p,cat);saveMemo.set(slot,m)}\n return{...m,...m.values?{values:{...m.values}}:{},\n  ...m.components?{components:{...m.components}}:{},\n  ...m.dropV?{dropV:[...m.dropV]}:{},...m.dropC?{dropC:[...m.dropC]}:{}}}\nfunction isStoredMarker(p){return isRef(p)&&!p.values&&!p.full&&!p.dropV&&!p.dropC&&\n ids.get(p)!==void 0&&playerIdx.has(ids.get(p))}\nfunction savePlayer(f,careerHistory){\n if(isStoredMarker(f.abilityProfile)){\n  const m=saveMarker(f.id);\n  if(m)return{...f,abilityProfile:m,\n   ...(careerHistory!==void 0?{careerHistory}:{})}}\n return careerHistory!==void 0?{...f,careerHistory}:f}\nfunction saveField(k,h,qje){\n if(k==="careerHistory"&&Array.isArray(h)&&h.length)return qje(h);\n if(k==="abilityProfile"&&isStoredMarker(h)){\n  const m=saveMarker(ids.get(h));if(m)return m}\n return h}\nfunction plainPlayers(obj){try{\n  if(!obj||typeof obj!=="object"||Array.isArray(obj))return!1;\n  let first;for(const k in obj){first=k;break}\n  if(first===void 0)return!1;\n  const d=Object.getOwnPropertyDescriptor(obj,first);\n  return !!d&&typeof d.value==="object"&&d.value!==null}catch{return!1}}\nfunction slimCatalog(){if(catalogSlimmed||catalogSlimTried||!gate())return 0;\n let cat;try{cat=md().abilityProfiles}catch{return 0}\n if(!cat||cat.version!==1)return 0;\n if(!plainPlayers(cat.players)){catalogSlimTried=!0;return 0}\n try{const sample=Object.keys(cat.players)[0];\n  if(typeof scores==="function"&&scores(cat,sample)){catalogSlimTried=!0;return 0}}catch{}\n try{LFo()}catch{}\n let slimmed=0;\n for(const[id,entry]of Object.entries(cat.players)){\n  const p=entry?.abilityProfile;\n  if(!p||Number.isInteger(p.slot))continue;\n  const slot=CStore.alloc(p);\n  if(slot<0)continue;\n  entry.abilityProfile={ref:1,version:2,source:"wlf",rating:p.rating,slot};\n  slimmed++}\n if(slimmed){catalogSlimmed=!0;globalThis.__wlfCatalogFreed=1}\n return slimmed}\nlet behStore=null;\nfunction freeBehaviours(){if(behavioursFreed||behavioursTried||!gate())return 0;\n let beh;try{beh=md().behaviours}catch{return 0}\n if(!beh||beh.version!==1)return 0;\n if(!plainPlayers(beh.players)){behavioursTried=!0;return 0}\n const ids=Object.keys(beh.players).sort();\n const lanes=new Int16Array(ids.length*4),mask=new Uint8Array(ids.length);\n const KEYS=["shot","takeOn","longPass","cross"];\n ids.forEach((id,i)=>{let b;try{b=$9o(beh.players[id])}catch{}\n  if(!b)return;\n  KEYS.forEach((k,j)=>{if(b[k]!==void 0){\n   lanes[i*4+j]=Math.round(b[k]*1e3);mask[i]|=1<<j}})});\n behStore={ids,lanes,mask};\n beh.players={};behavioursFreed=!0;globalThis.__wlfCatalogFreed=1;\n return ids.length}\nfunction attachBehaviour(player){if(!behStore||player.behaviour)return player;\n const{ids,lanes,mask}=behStore;\n let lo=0,hi=ids.length-1;\n while(lo<=hi){const mid=(lo+hi)>>1;\n  if(ids[mid]===player.id){\n   if(mask[mid]){const b={},KEYS=["shot","takeOn","longPass","cross"];\n    KEYS.forEach((k,j)=>{if(mask[mid]>>j&1)b[k]=lanes[mid*4+j]/1e3});\n    player.behaviour=b}\n   return player}\n  if(ids[mid]<player.id)lo=mid+1;else hi=mid-1}\n return player}\nfunction freePacks(store){try{\n  const seen=new Set();\n  const clear=(obj,key)=>{try{const t=obj?.[key];\n    if(t&&typeof t==="object"&&!seen.has(t)){seen.add(t);\n     if(plainPlayers(t.players))t.players={}}}catch{}};\n  const worlds=[];\n  try{worlds.push(store?.activeMods?.().merged?.world)}catch{}\n  for(const p of store?.modPacks||[])worlds.push(p?.world,p);\n  worlds.push(store?.ownWorldFiles);\n  let cat;try{cat=md().abilityProfiles}catch{}\n  for(const w of worlds){if(!w||typeof w!=="object")continue;\n   clear(w,"behaviours");\n   if(catalogSlimmed&&w.abilityProfiles&&w.abilityProfiles!==cat)\n    clear(w,"abilityProfiles")}\n }catch{}}\nfunction countryOf(state){const teams=state?.teams||[],leagues=state?.leagues||[];\n const uid=state?.userTeamId||state?.manager?.servingClubId;\n const team=teams.find(t=>t.id===uid);\n const league=team?leagues.find(l=>l.id===team.leagueId):void 0;\n return league?.national?.country??team?.country??state?.manager?.country}\nfunction leagueInTier(league,country){if(!league||!country)return!1;\n const c=league.national?.country;\n if(c===country)return!0;\n if(tierMode!=="region")return!1;\n const cont=G_o[country]?.konf;if(!cont)return!1;\n if(!c)return cont==="EUROPE";\n if(cont==="EUROPE")return TOP5.has(c)&&(league.national.level??1)===1;\n return G_o[c]?.konf===cont}\nfunction keepIds(state){const keep=new Set();\n for(const id of state?.shortlist||[])keep.add(id);\n for(const id of state?.scouting?.queue||[])keep.add(id);\n for(const o of state?.incomingOffers||[])o?.playerId&&keep.add(o.playerId);\n return keep}\nfunction gate(){try{return bT()&&!!AA()}catch{return!1}}\nfunction sweepInner(state,budget=4000){if(!state?.teams||!state?.playersMap||!gate())return null;\n const creating=!state.currentView;\n if(creating){playerIdx.clear();PStore.reset();saveMemo.clear();\n  compactFailed.clear();deferredCount=0;budget=1e9}\n let left=budget,deferred=0;\n const country=countryOf(state);if(!country)return null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=keepIds(state);\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,deferred:0};\n const visit=(player,inTier)=>{\n  if(!player)return;\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour&&(inTier||keep.has(player.id)))try{mwe(player)}catch{}\n  if(inTier||keep.has(player.id)){if(promote(player))st.promoted++;\n   else if(player.abilityProfile&&!isRef(player.abilityProfile))st.keptFull++}\n  else if(isRef(player.abilityProfile)){const mk=player.abilityProfile;\n   const kk=Object.keys(mk.values||{}).length+Object.keys(mk.components||{}).length;\n   if((mk.full===1||kk>=8)&&!playerIdx.has(player.id)&&!compactFailed.has(player.id)){\n    if(left>0){left--;const full=expand(player.id,mk,!1);\n     if(full){const slim=storeExpensive(player,full,mk);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}\n      else compactFailed.add(player.id)}\n     else compactFailed.add(player.id)}\n    else deferred++}}\n  else if(player.abilityProfile&&!compactFailed.has(player.id)){\n   if(left>0){left--;if(compact(player))st.compacted++;\n    else compactFailed.add(player.id)}else deferred++}\n  if(isRef(player.abilityProfile)){ids.set(player.abilityProfile,player.id);st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams){\n  const inTier=team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!1);\n st.deferred=deferred;deferredCount=deferred;\n if(!deferred){st.catalogSlimmed=slimCatalog();st.behavioursFreed=freeBehaviours()}\n lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n if(deferred)scheduleDeferred(state);\n return st}\nfunction loadPlayersInner(state,catalogFn){\n playerIdx.clear();PStore.reset();saveMemo.clear();\n cache=new WeakMap();cachePrev=new WeakMap();cacheCount=0;\n let left=12000,deferred=0;\n const mobile=gate(),country=mobile?countryOf(state):null;\n const leagues=new Map((state.leagues||[]).map(l=>[l.id,l]));\n const uid=state.userTeamId||state.manager?.servingClubId;\n const keep=mobile?keepIds(state):new Set();\n const st={country,tier:tierMode,compacted:0,promoted:0,keptFull:0,markers:0,migrated:0,stored:0,load:!0,deferred:0};\n const visit=(player,inTier)=>{\n  Tx(player);\n  if(player.careerHistory?.length)player.careerHistory=jFe(player.careerHistory);\n  if(!player.abilityProfile&&migrate(player))st.migrated++;\n  if(!player.behaviour&&(inTier||keep.has(player.id)))try{mwe(player)}catch{}\n  if(isRef(player.abilityProfile)){\n   ids.set(player.abilityProfile,player.id);\n   if(mobile&&country&&!inTier&&!keep.has(player.id)){\n    const marker=player.abilityProfile;\n    const keys=Object.keys(marker.values||{}).length+\n     Object.keys(marker.components||{}).length;\n    if((marker.full===1||keys>=8)&&!compactFailed.has(player.id)){\n     if(left<=0){deferred++;st.markers++;return}\n     left--;\n     const full=expand(player.id,marker,!1);\n     if(full){const slim=storeExpensive(player,full,marker);\n      if(slim){ids.set(slim,player.id);player.abilityProfile=slim;st.stored++}\n      else compactFailed.add(player.id)}\n     else compactFailed.add(player.id)}\n    st.markers++;return}\n   let full;\n   if(catalogSlimmed)full=expand(player.id,player.abilityProfile,!1);\n   else{try{full=J_n(player.id,player.abilityProfile,catalogFn())}catch{}\n    if(!full)full=fullRef(player.abilityProfile)}\n   if(full){player.abilityProfile=full;st.promoted++}\n   else delete player.abilityProfile;\n   return}\n  if(mobile&&country&&!inTier&&!keep.has(player.id)&&left>0){left--;\n   if(compact(player))st.compacted++;else if(player.abilityProfile)st.keptFull++}\n  else if(mobile&&country&&!inTier&&!keep.has(player.id)&&\n   player.abilityProfile&&!isRef(player.abilityProfile)){deferred++;st.keptFull++}\n  else if(player.abilityProfile)st.keptFull++;\n  if(isRef(player.abilityProfile)){st.markers++;\n   if(playerIdx.has(player.id))st.stored++}};\n for(const team of state.teams||[]){\n  const inTier=!mobile||team.id===uid||team.reserveOf===uid||\n   team.id===state.manager?.servingClubId||leagueInTier(leagues.get(team.leagueId),country);\n  for(const player of state.playersMap[team.id]||[])visit(player,inTier)}\n for(const player of state.freeAgents||[])visit(player,!mobile);\n st.deferred=deferred;deferredCount=deferred;\n if(mobile&&country){if(!deferred){st.catalogSlimmed=slimCatalog();\n   st.behavioursFreed=freeBehaviours()}\n  lastSweepAt=Date.now();lastCountry=country;lastStats=st;\n  if(deferred)scheduleDeferred(state)}\n crumbEvent(state,"load");\n return st}\nfunction maybeRetier(state,placeholder){\n if(placeholder||!state?.teams||!state?.playersMap||!gate())return;\n const country=countryOf(state);if(!country)return;\n if(country!==lastCountry||Date.now()-lastSweepAt>600000)sweep(state)}\n\nfunction recordErr(e,src){try{const m=String(e?.message||e).slice(0,220);\n globalThis.__wlfLastError=src+": "+m;\n if(crumb){crumb.err={src,msg:m,ts:Date.now()};crumbSave()}}catch{}}\nfunction sweep(state,budget){try{return sweepInner(state,budget)}\n catch(e){recordErr(e,"sweep");deferredCount=0;return null}}\nfunction loadPlayers(state,catalogFn){try{return loadPlayersInner(state,catalogFn)}\n catch(e){recordErr(e,"loadPlayers");return null}}\nfunction scheduleDeferred(state){pendingState=state;\n if(pendingTimer||typeof setTimeout!=="function")return;\n pendingTimer=setTimeout(()=>{pendingTimer=0;\n  if(!pendingState||deferredCount<=0)return;\n  const v=pendingState.currentView;\n  if(v==="MAIN_MENU"||v==="NEW_GAME"){scheduleDeferred(pendingState);return}\n  sweep(pendingState,2000)},900)}\n/* ---- breadcrumb leve L5: localStorage, so eventos, try/catch em tudo ---- */\nconst CRUMB_KEY="wlf:crumb:v1";let crumb=null,crumbEvicts=0;\nfunction crumbSave(){try{if(!crumb)return;let t=JSON.stringify(crumb);\n if(t.length>1000)t=JSON.stringify({...crumb,ring:[]});\n localStorage.setItem(CRUMB_KEY,t)}catch{}}\nfunction crumbSnap(state,act){const st=lastStats||{};\n return{view:state?.currentView||crumb?.last?.view||"?",act,\n  date:state?.calendarDate||crumb?.last?.date||null,\n  season:state?.seasonYear??crumb?.last?.season??null,ts:Date.now(),\n  markers:st.markers??null,stored:playerIdx.size,cache:cacheCount,\n  deferred:deferredCount,evicts:crumbEvicts,\n  imgs:typeof document!=="undefined"?document.images?.length??null:null}}\nfunction crumbEvent(state,act){try{if(!crumb)return;\n  crumb.last=crumbSnap(state,act);crumb.clean=!1;\n  crumb.ring=[...(crumb.ring||[]),{view:crumb.last.view,act,\n   date:crumb.last.date,ts:crumb.last.ts}].slice(-8);\n  crumbSave()}catch{}}\nfunction crumbBanner(prev){try{\n  if(typeof document==="undefined"||!document.body)return;\n  if(document.getElementById("wlf-crumb"))return;\n  const d=document.createElement("div");d.id="wlf-crumb";\n  d.style.cssText="position:fixed;left:8px;right:8px;bottom:8px;z-index:99999;"+\n   "background:#1c1c22;color:#fff;border:1px solid #555;border-radius:10px;"+\n   "padding:10px 12px;font:13px system-ui,sans-serif";\n  const l=prev.last||{};\n  d.textContent=`Fechou sem sair limpo: tela ${l.view||"?"}, dia ${l.date||"?"} `+\n   `temporada ${l.season??"?"}, ação ${l.act||"?"}, ${l.markers??"?"} marcadores, `+\n   `${l.cache??"?"} expandidos em cache, ${l.deferred??0} compactações pendentes, `+\n   `boot nº ${prev.boots}. `+(prev.err?`Erro: ${prev.err.src}: ${prev.err.msg} `:"");\n  const b=document.createElement("button");b.textContent="OK";\n  b.onclick=()=>{try{crumb.ack=prev.boots;crumbSave()}catch{}d.remove()};\n  d.append(b);document.body.append(d)}catch{}}\nfunction crumbInit(){try{\n  if(typeof localStorage==="undefined")return;\n  let prev=null;try{prev=JSON.parse(localStorage.getItem(CRUMB_KEY)||"null")}catch{}\n  const crashed=prev&&prev.clean===!1&&prev.boots>=1&&prev.ack!==prev.boots;\n  crumb={boots:(prev?.boots||0)+1,clean:!1,last:prev?.last||null,\n   ring:prev?.ring||[],ack:prev?.ack||0};\n  crumbSave();\n  if(typeof addEventListener==="function"){\n   addEventListener("pagehide",()=>{try{crumb.clean=!0;crumbSave()}catch{}});\n   addEventListener("visibilitychange",()=>{try{\n     if(document.visibilityState==="hidden"){crumb.clean=!0;crumbSave()}\n     else{crumb.clean=!1;crumbSave()}}catch{}});\n   addEventListener("wlf:save",e=>crumbEvent(null,"save:"+(e?.detail?.phase||"?")))}\n  if(crashed&&typeof setTimeout==="function"){\n   setTimeout(()=>crumbBanner(prev),1500);\n   setTimeout(()=>crumbBanner(prev),5000)}\n }catch{}}\ncrumbInit();\nconst api={isRef,fullRef,expand,prof,profOf,catEntry,compact,promote,migrate,sweep,\n loadPlayers,maybeRetier,countryOf,leagueInTier,savePlayer,saveField,saveMarker,\n release:player=>releasePlayer(player?.id),slimCatalog,freeBehaviours,freePacks,\n attachBehaviour,recordErr,\n clearCache(){/* L5: evict de navegacao nao limpa; teto e a rotacao */},\n crumbView:(view,state)=>crumbEvent(state,"view:"+view),\n crumbDay:state=>crumbEvent(state,"dia"),\n crumbEvict:()=>{crumbEvicts++},\n setTier(m){tierMode=m},\n stats:()=>lastStats,tier:()=>tierMode,\n storeStats:()=>({playerSlots:PStore.size(),catalogSlots:CStore.size(),\n  playerIdx:playerIdx.size,catalogSlimmed,behavioursFreed,cacheCount,deferredCount,\n  bytes:PStore.bytes()+CStore.bytes()})};\nglobalThis.__wlfEnxuta=api;\nreturn api})();\n\nfunction ffa(){return bT()?{usedM', 1], [['Object.hasOwn(base.players,l.id)'], 'base?.players&&Object.hasOwn(base.players,l.id)', 1]]
MAIN_PATCHES = MAIN_PATCHES + ENXUTA_PATCHES_L8


# ===== WLF v22 base.players L9 =====
ENXUTA_PATCHES_L9 = [[['base=t.abilityProfiles;'], 'base=t?.abilityProfiles??a?.abilityProfiles;', 1], [['eue(g,t.abilityProfiles,o,l)'], 'eue(g,t?.abilityProfiles??a?.abilityProfiles,o,l)', 1]]
MAIN_PATCHES = MAIN_PATCHES + ENXUTA_PATCHES_L9


# ===== WLF v25 dinamicas + bola parada + scout/esquema IA (2026-12-29) =====
# Tres frentes integradas como camadas nomeadas e revertiveis separadamente:
# remover a soma de uma camada volta ao comportamento anterior dela, sem
# tocar nas outras (ancoras conferidas unicas no bundle v24; nenhuma ancora
# de uma frente cai dentro do texto novo de outra).
# - DINAMICAS_*: tactics.dynamics[] (triangulo/overlap/invertido/segura/
#   troca ponta-meia/nove recua-ataca ponta), editor, completo e rapido.
# - BOLAPARADA_*: funcoes ofensivas no desenhador (atacar/bloquear/isca/
#   sobra/rest) reusando roles[11]; completo emergente, rapido com fator.
# - SCOUT_*: esquema defensivo real e estavel da IA (kf grava
#   cornerAgainst/setMarking), termo do esquema no rapido (Ue) e scout
#   no card de bola parada do relatorio do adversario.
# Composicao funcoes x esquema no rapido (sem contar duas vezes): o termo
# do scout em Ue e o efeito principal do esquema (MAN +.03 no expoente,
# ZONAL -.02, MIXED 0 exato) e vale mesmo sem funcoes desenhadas; o fator
# das funcoes e a interacao (funcoes valem mais contra homem a homem).
# Para o combinado nao passar do teto desenhado de ~+12% sobre o padrao
# (MIXED sem funcoes), o teto do fator das funcoes cai de .12 para .09
# quando o defensor e MAN e a camada scout esta presente
# (1,0305 x 1,09 ~= 1,123); sem a camada scout, volta a .12.
DINAMICAS_PATCHES_HELPER = [[['function hb(e,a=!1){'], '// WLF — dinâmicas ofensivas combináveis (helper compartilhado UI/motores).\n// Injetado no bundle logo antes de hb(). Sem tactics.dynamics, nenhum\n// caminho novo executa: dynSanitize devolve undefined e os motores nem\n// veem knobs.dyn (mesma seed, mesmo placar, nenhum RNG extra).\n//\n// Peças (ordem do array = prioridade; a primeira manda):\n//   {kind:"triangle", side:"L"|"R", phase, owners:{fb,mid,wing}}\n//   {kind:"fullback", side, mode:"overlap"|"inverted"|"hold", phase, owners:{fb}}\n//   {kind:"wingMid",  side, phase, owners:{wing,mid}}\n//   {kind:"nine", mode:"drop"|"wide", side?, phase, owners:{nine,wing?}}\n// phase: "build" (bola até o meio-campo) | "final" (além do meio) | "both".\n// owners: id do jogador nomeado; ausente = dono automático pela posição.\n\nfunction dynSanitize(v) {\n  if (!Array.isArray(v) || !v.length) return undefined;\n  const kinds = { triangle: 1, fullback: 1, wingMid: 1, nine: 1 };\n  const out = [], seen = new Set();\n  for (const p of v) {\n    if (!p || typeof p !== "object" || !kinds[p.kind]) continue;\n    const side = p.side === "L" || p.side === "R" ? p.side : undefined;\n    if (p.kind !== "nine" && !side) continue;\n    let mode;\n    if (p.kind === "fullback") {\n      mode = ["overlap", "inverted", "hold"].includes(p.mode) ? p.mode : undefined;\n      if (!mode) continue;\n    }\n    if (p.kind === "nine") {\n      mode = p.mode === "wide" ? "wide" : "drop";\n      if (mode === "wide" && !side) continue;\n    }\n    const phase = ["build", "final", "both"].includes(p.phase) ? p.phase\n      : p.kind === "nine" ? (mode === "drop" ? "build" : "final")\n      : p.kind === "fullback" && mode !== "overlap" ? "both" : "final";\n    const owners = {};\n    if (p.owners && typeof p.owners === "object") {\n      for (const k of ["fb", "mid", "wing", "nine"]) {\n        const id = p.owners[k];\n        if (typeof id === "string" && id && id.length <= 80) owners[k] = id;\n      }\n    }\n    const piece = { kind: p.kind, ...(side ? { side } : {}),\n      ...(mode ? { mode } : {}), phase,\n      ...(Object.keys(owners).length ? { owners } : {}) };\n    const key = JSON.stringify(piece);\n    if (seen.has(key)) continue;\n    seen.add(key);\n    out.push(piece);\n    if (out.length >= 6) break;\n  }\n  return out.length ? out : undefined;\n}\n\nfunction dynSideName(s) { return s === "L" ? "esquerdo" : s === "R" ? "direito" : ""; }\nfunction dynPhaseName(p) {\n  return p === "build" ? "na saída" : p === "final" ? "no terço final" : "sempre";\n}\nfunction dynLabel(p) {\n  if (!p) return "";\n  if (p.kind === "triangle") return `Triângulo ${dynSideName(p.side)}`;\n  if (p.kind === "wingMid") return `Troca ponta↔meia ${dynSideName(p.side) === "esquerdo" ? "esquerda" : "direita"}`;\n  if (p.kind === "fullback") {\n    const m = p.mode === "overlap" ? "passa por fora (overlap)"\n      : p.mode === "inverted" ? "invertido (por dentro)" : "segura atrás";\n    return `Lateral ${dynSideName(p.side)} ${m}`;\n  }\n  if (p.kind === "nine") return p.mode === "wide"\n    ? `Nove ataca a ponta ${p.side === "L" ? "esquerda" : "direita"}`\n    : "Nove recua entre linhas";\n  return p.kind;\n}\nfunction dynSummary(list) {\n  const l = dynSanitize(list);\n  if (!l) return "Nenhuma";\n  return l.map(p => {\n    const s = p.side ? (p.side === "L" ? "Esq" : "Dir") : "";\n    const k = p.kind === "triangle" ? "triângulo"\n      : p.kind === "wingMid" ? "troca ponta↔meia"\n      : p.kind === "fullback" ? (p.mode === "overlap" ? "overlap"\n          : p.mode === "inverted" ? "invertido" : "segura")\n      : p.mode === "wide" ? "nove na ponta" : "nove recua";\n    return s ? `${s}: ${k}` : k;\n  }).join(" · ");\n}\n\nfunction dynGroupOf(role) {\n  return { GK: "GK", LB: "FB", RB: "FB", LWB: "FB", RWB: "FB", CB: "CB",\n    DM: "DM", CM: "CM", LM: "WM", RM: "WM", AM: "AM", LW: "W", RW: "W",\n    ST: "ST" }[role] || "CM";\n}\n// men: [{id,name?,n?,role,depth,width,finishing?}] — XI (sem ou com GK).\nfunction dynMen(men) {\n  return (men || []).filter(m => m && m.id).map(m => ({\n    ...m, group: m.group || dynGroupOf(m.role),\n    side: m.width < .42 ? "L" : m.width > .58 ? "R" : "C" }));\n}\nfunction dynAuto(piece, key, men) {\n  const side = piece.side;\n  const onSide = m => !side || m.side === side || m.side === "C";\n  const byWidth = (a, b) => Math.abs(a.width - (side === "L" ? .15 : .85))\n    - Math.abs(b.width - (side === "L" ? .15 : .85));\n  if (key === "fb") return men.filter(m => m.group === "FB" && onSide(m))\n    .sort(byWidth)[0] || null;\n  if (key === "wing") return men.filter(m => (m.group === "W" || m.group === "WM") && onSide(m))\n    .sort((a, b) => (a.group === b.group ? 0 : a.group === "W" ? -1 : 1)\n      || (b.finishing || 0) - (a.finishing || 0) || byWidth(a, b))[0] || null;\n  if (key === "mid") {\n    const ref = side === "L" ? .3 : .7;\n    return men.filter(m => (m.group === "CM" || m.group === "DM" || m.group === "AM") && onSide(m))\n      .sort((a, b) => (a.group === "CM" ? 0 : 1) - (b.group === "CM" ? 0 : 1)\n        || Math.abs(a.width - ref) - Math.abs(b.width - ref))[0] || null;\n  }\n  if (key === "nine") return men.filter(m => m.group === "ST")\n    .sort((a, b) => Math.abs(a.width - .5) - Math.abs(b.width - .5)\n      || (b.finishing || 0) - (a.finishing || 0))[0] || null;\n  return null;\n}\nconst DYN_KEYS = { triangle: ["fb", "mid", "wing"], fullback: ["fb"],\n  wingMid: ["wing", "mid"], nine: ["nine", "wing"] };\nfunction dynOwners(piece, men) {\n  const keys = piece.kind === "nine" && piece.mode === "drop" ? ["nine"]\n    : DYN_KEYS[piece.kind] || [];\n  const out = {};\n  for (const k of keys) {\n    const named = piece.owners?.[k];\n    out[k] = named ? (men.find(m => m.id === named) || null)\n      : dynAuto(piece, k, men);\n    out[k + "Named"] = !!named;\n  }\n  return out;\n}\nfunction dynPhases(phase) {\n  return phase === "both" ? ["build", "final"] : [phase];\n}\nfunction dynCorridors(p) {\n  const s = p.side || "C";\n  if (p.kind === "triangle" || p.kind === "wingMid") return [`${s}-aberto`, `${s}-interno`];\n  if (p.kind === "fullback")\n    return p.mode === "overlap" ? [`${s}-aberto`]\n      : p.mode === "inverted" ? [`${s}-interno`] : [];\n  if (p.kind === "nine") return p.mode === "wide" ? [`${s}-aberto`, "C"] : ["C"];\n  return [];\n}\nfunction dynCorridorName(c) {\n  return { "L-aberto": "corredor aberto esquerdo", "L-interno": "canal interno esquerdo",\n    "R-aberto": "corredor aberto direito", "R-interno": "canal interno direito",\n    C: "centro" }[c] || c;\n}\n// Estimativa de rest defense: zagueiros + laterais não comprometidos\n// (segura/invertido/sem peça contam; triângulo/overlap não) + volante\n// que não é dono de peça. É estimativa para avisar, não contagem do motor.\nfunction dynRest(list, menIn) {\n  const men = dynMen(menIn), pieces = dynSanitize(list) || [];\n  const committed = new Set(), busy = new Set();\n  for (const p of pieces) {\n    const o = dynOwners(p, men);\n    for (const k of DYN_KEYS[p.kind] || []) if (o[k]) busy.add(o[k].id);\n    if ((p.kind === "triangle" || (p.kind === "fullback" && p.mode === "overlap")) && o.fb)\n      committed.add(o.fb.id);\n  }\n  let rest = 0; const parts = [];\n  const cbs = men.filter(m => m.group === "CB").length;\n  rest += cbs; if (cbs) parts.push(`${cbs} zagueiro${cbs > 1 ? "s" : ""}`);\n  const fbs = men.filter(m => m.group === "FB" && !committed.has(m.id)).length;\n  rest += fbs; if (fbs) parts.push(`${fbs} lateral${fbs > 1 ? "is" : ""} atrás`);\n  const dm = men.find(m => m.group === "DM" && !busy.has(m.id));\n  if (dm) { rest += 1; parts.push("volante"); }\n  return { rest, parts, committed: committed.size };\n}\n// Conflitos calculados ANTES de aplicar, com motivo em PT. Nada bloqueia\n// salvar: a prioridade (ordem da lista) resolve e a peça de menor\n// prioridade fica dormente — o motor faz exatamente a mesma resolução\n// (dynClaims), então o aviso descreve o que vai acontecer.\nfunction dynCheck(listIn, menIn) {\n  const pieces = dynSanitize(listIn) || [], men = dynMen(menIn);\n  const conflicts = [], dormant = pieces.map(() => false);\n  const claimed = new Map(); // id -> Map(fase -> índice da peça)\n  const corridors = new Map(); // corredor|fase -> índice\n  pieces.forEach((p, i) => {\n    const o = dynOwners(p, men);\n    const keys = p.kind === "nine" && p.mode === "drop" ? ["nine"] : DYN_KEYS[p.kind];\n    let dead = false;\n    for (const k of keys) {\n      if (!o[k]) {\n        dead = true;\n        conflicts.push({ i, kind: "owner", severe: false, msg: o[k + "Named"]\n          ? `${dynLabel(p)}: o dono escolhido (${k === "fb" ? "lateral" : k === "wing" ? "ponta" : k === "mid" ? "meia" : "nove"}) não está no XI — a peça fica dormente até ele entrar.`\n          : `${dynLabel(p)}: a formação não tem ${k === "fb" ? "lateral" : k === "wing" ? "ponta" : k === "mid" ? "meia" : "centroavante"} desse lado — a peça fica dormente.` });\n      }\n    }\n    const ids = keys.map(k => o[k]?.id).filter(Boolean);\n    if (new Set(ids).size !== ids.length) {\n      dead = true;\n      conflicts.push({ i, kind: "owner", severe: false,\n        msg: `${dynLabel(p)}: o mesmo jogador ocupa dois papéis na peça — ela fica dormente.` });\n    }\n    if (!dead) for (const k of keys) {\n      const man = o[k]; if (!man) continue;\n      for (const ph of dynPhases(p.phase)) {\n        const prev = claimed.get(man.id)?.get(ph);\n        if (prev !== undefined && prev !== i) {\n          dead = true;\n          conflicts.push({ i, kind: "claim", severe: false,\n            msg: `${man.name || "O dono"} já é peça principal de “${dynLabel(pieces[prev])}” ${dynPhaseName(ph)} (prioridade ${prev + 1}); em “${dynLabel(p)}” (prioridade ${i + 1}) ele ficaria dormente. Suba esta peça na lista se ela deve mandar.` });\n        }\n      }\n    }\n    if (!dead) for (const c of dynCorridors(p)) for (const ph of dynPhases(p.phase)) {\n      const prev = corridors.get(`${c}|${ph}`);\n      if (prev !== undefined && prev !== i) {\n        conflicts.push({ i, kind: "corridor", severe: false,\n          msg: `“${dynLabel(p)}” e “${dynLabel(pieces[prev])}” disputam o ${dynCorridorName(c)} ${dynPhaseName(ph)}; quem manda é “${dynLabel(pieces[prev])}” (prioridade ${prev + 1}).` });\n      }\n    }\n    dormant[i] = dead;\n    if (!dead) {\n      for (const k of keys) {\n        const man = o[k]; if (!man) continue;\n        if (!claimed.has(man.id)) claimed.set(man.id, new Map());\n        for (const ph of dynPhases(p.phase)) claimed.get(man.id).set(ph, i);\n      }\n      for (const c of dynCorridors(p)) for (const ph of dynPhases(p.phase))\n        if (!corridors.has(`${c}|${ph}`)) corridors.set(`${c}|${ph}`, i);\n    }\n  });\n  const r = dynRest(pieces.filter((_, i) => !dormant[i]), men);\n  if (pieces.length && r.rest < 3) {\n    conflicts.push({ i: -1, kind: "rest", severe: true,\n      msg: `Sobram só ${r.rest} atrás da bola (${r.parts.join(" + ") || "ninguém"}; ${r.committed} lateral${r.committed > 1 ? "is sobem" : " sobe"}). O contra-ataque pelo lado comprometido fica aberto — considere um lateral segurando, um volante ancorado ou mentalidade menos ofensiva.` });\n  }\n  return { conflicts, dormant, rest: r.rest, restParts: r.parts };\n}\n// Resolução para o motor completo: turns por jogador (slot alvo + fase)\n// e modo do lateral por jogador, reivindicados na ordem da lista.\n// men aqui são os jogadores em campo (id/slot.role/depth/width/a.finishing\n// já normalizados por quem chama para {id,role,depth,width,finishing,ref}).\nfunction dynClaims(piecesIn, menIn) {\n  const pieces = dynSanitize(piecesIn) || [], men = dynMen(menIn);\n  const turns = new Map(), fb = new Map(), dormant = pieces.map(() => false);\n  const claimed = new Map();\n  const slot = (role, depth, width, phase) => ({ role, depth, width, phase });\n  pieces.forEach((p, i) => {\n    const o = dynOwners(p, men);\n    const keys = p.kind === "nine" && p.mode === "drop" ? ["nine"] : DYN_KEYS[p.kind];\n    const ids = keys.map(k => o[k]?.id).filter(Boolean);\n    let dead = keys.some(k => !o[k]) || new Set(ids).size !== ids.length;\n    if (!dead) for (const k of keys) for (const ph of dynPhases(p.phase))\n      if (claimed.get(o[k].id)?.has(ph)) dead = true;\n    dormant[i] = dead;\n    if (dead) return;\n    for (const k of keys) {\n      if (!claimed.has(o[k].id)) claimed.set(o[k].id, new Set());\n      for (const ph of dynPhases(p.phase)) claimed.get(o[k].id).add(ph);\n    }\n    const addTurn = (man, t) => {\n      if (!turns.has(man.ref || man.id)) turns.set(man.ref || man.id, []);\n      turns.get(man.ref || man.id).push(t);\n    };\n    if (p.kind === "triangle") {\n      // Ponta fecha no canal interno (alvo AM na largura do meia, como o\n      // WING_MIDFIELD atual); meia cobre o lugar do lateral, levantado;\n      // lateral passa por fora (duty OVERLAP com bônus, via fb map).\n      addTurn(o.wing, slot("AM", .52, o.mid.width, p.phase));\n      addTurn(o.mid, slot(o.fb.role, Math.min(.55, o.fb.depth + .18), o.fb.width, p.phase));\n      fb.set(o.fb.ref || o.fb.id, { mode: "overlap", phase: p.phase, kind: p.kind });\n    } else if (p.kind === "fullback") {\n      fb.set(o.fb.ref || o.fb.id, { mode: p.mode, phase: p.phase, kind: p.kind });\n    } else if (p.kind === "wingMid") {\n      addTurn(o.wing, slot("AM", .52, o.mid.width, p.phase));\n      addTurn(o.mid, slot(o.wing.role, o.wing.depth, o.wing.width, p.phase));\n    } else if (p.kind === "nine" && p.mode === "drop") {\n      addTurn(o.nine, slot("AM", .52, .5, p.phase));\n    } else if (p.kind === "nine" && p.mode === "wide") {\n      addTurn(o.nine, slot(o.wing.role, o.wing.depth, o.wing.width, p.phase));\n      addTurn(o.wing, slot(o.nine.role, o.nine.depth, o.nine.width, p.phase));\n    }\n  });\n  return { turns, fb, dormant };\n}\n// Turn ativo para a profundidade da bola (metros, no sentido do ataque).\n// Legado (sem phase): regra atual, bola além de 1/3. Dinâmica: build até\n// o meio-campo, final além dele, both = regra legada. alt = segundo turn\n// do mesmo jogador em fase disjunta (ex.: nove recua + ataca a ponta).\nfunction dynTurnSlot(turn, depthM, lengthM) {\n  if (!turn) return null;\n  for (const t of [turn, turn.alt]) {\n    if (!t) continue;\n    const ok = t.phase === "build" ? depthM <= lengthM / 2\n      : t.phase === "final" ? depthM > lengthM / 2\n      : depthM > lengthM / 3;\n    if (ok) return t;\n  }\n  return null;\n}\nfunction dynFbMode(side, player, depthM) {\n  if (!side?.knobs?.dyn) return null;\n  // Cache posto por vNe (token knobs+tacticsRev): sem ele, cada chamada\n  // reconstruiria a chave de cache do vNe no laço de duties.\n  const map = side.__dynFbKnobs === side.knobs\n    && side.__dynFbRev === side.tacticsRev && side.__dynFb\n    ? side.__dynFb : vNe(side).dynFb;\n  const e = map?.get(player);\n  if (!e) return null;\n  if (depthM !== undefined && e.mode === "overlap") {\n    if (e.phase === "build" && depthM > 52.5) return null;\n    if (e.phase === "final" && depthM <= 52.5) return null;\n  }\n  return e.mode;\n}\n// Substituição: o substituto herda os papéis nomeados do dono que sai.\nfunction dynInherit(side, outP, inP) {\n  const swap = list => dynSanitize((list || []).map(p => {\n    if (!p.owners) return p;\n    const owners = { ...p.owners };\n    for (const k of Object.keys(owners)) if (owners[k] === outP.id) owners[k] = inP.id;\n    return { ...p, owners };\n  }));\n  if (!side.knobs?.dyn && !side.tactics?.dynamics) return;\n  if (side.knobs?.dyn) side.knobs.dyn = swap(side.knobs.dyn);\n  if (side.tactics?.dynamics) side.tactics.dynamics = swap(side.tactics.dynamics);\n  side.__dynFb = null;\n  side.tacticsRev = (side.tacticsRev || 0) + 1;\n}\n// Motor rápido: termo estatístico pequeno (sem geometria não há movimento;\n// é taxa de cross/play/counter). Magnitudes em log-taxa por peça, teto\n// total ±.12 por canal — calibrável aqui, num lugar só.\nconst DYN_QUICK = { cap: .12, triangleCross: .045, trianglePlay: .03,\n  overlapCross: .035, overlapPlay: .01, invertedPlay: .04, invertedCross: -.02,\n  holdCross: -.01, wingMidPlay: .035, wingMidCross: .01, nineDropPlay: .04,\n  nineDropCross: -.025, nineWideCross: .03, nineWidePlay: .015,\n  committedCounter: .03, invertedCounter: .005, holdCounter: -.03,\n  restDeficitCounter: .035 };\nfunction dynQuick(ye, ze, kind, opp) {\n  const pieces = ye?.knobs?.dyn;\n  if (!pieces?.length) return 0;\n  const Q = DYN_QUICK;\n  const wideQ = (squad, side) => {\n    const men = (squad || []).filter(p => p.on && p.role\n      && (side === "L" ? p.role[0] === "L" : p.role[0] === "R")\n      && ["LB", "RB", "LWB", "RWB", "LW", "RW", "LM", "RM"].includes(p.role));\n    if (!men.length) return .64;\n    return men.reduce((a, p) => a + (p.a.crossing + p.a.pace) / 2, 0) / men.length;\n  };\n  const fbDefQ = (squad, side) => {\n    const men = (squad || []).filter(p => p.on && p.role\n      && (side === "L" ? p.role[0] === "R" : p.role[0] === "L")\n      && ["LB", "RB", "LWB", "RWB"].includes(p.role));\n    if (!men.length) return .64;\n    return men.reduce((a, p) => a + (p.a.tackling + p.a.pace) / 2, 0) / men.length;\n  };\n  let v = 0, committed = 0, holds = 0;\n  for (const p of pieces) {\n    const duel = p.side ? Math.max(.6, Math.min(1.3,\n      .7 + (wideQ(ye.squad, p.side) - fbDefQ(opp?.squad, p.side)) * .8)) : 1;\n    if (kind === "lean") {\n      if (p.kind === "triangle")\n        v += ze === "cross" ? Q.triangleCross * duel : ze === "play" ? Q.trianglePlay : 0;\n      else if (p.kind === "fullback" && p.mode === "overlap")\n        v += ze === "cross" ? Q.overlapCross * duel : ze === "play" ? Q.overlapPlay : 0;\n      else if (p.kind === "fullback" && p.mode === "inverted")\n        v += ze === "play" ? Q.invertedPlay : ze === "cross" ? Q.invertedCross : 0;\n      else if (p.kind === "fullback" && p.mode === "hold")\n        v += ze === "cross" ? Q.holdCross : 0;\n      else if (p.kind === "wingMid")\n        v += ze === "play" ? Q.wingMidPlay : ze === "cross" ? Q.wingMidCross : 0;\n      else if (p.kind === "nine" && p.mode === "drop")\n        v += ze === "play" ? Q.nineDropPlay : ze === "cross" ? Q.nineDropCross : 0;\n      else if (p.kind === "nine" && p.mode === "wide")\n        v += ze === "cross" ? Q.nineWideCross * duel : ze === "play" ? Q.nineWidePlay : 0;\n    }\n    if (p.kind === "triangle" || (p.kind === "fullback" && p.mode === "overlap")) committed++;\n    if (p.kind === "fullback" && p.mode === "hold") holds++;\n    if (kind === "allow" && ze === "counter") {\n      if (p.kind === "fullback" && p.mode === "inverted") v += Q.invertedCounter;\n      if (p.kind === "fullback" && p.mode === "hold") v += Q.holdCounter;\n    }\n  }\n  if (kind === "allow" && ze === "counter") {\n    v += committed * Q.committedCounter;\n    const restEst = (ye.knobs.restDefense ?? 4) - committed + holds;\n    v += Math.max(0, 3 - restEst) * Q.restDeficitCounter;\n  }\n  return Math.max(-Q.cap, Math.min(Q.cap, v));\n}\n\nfunction hb(e,a=!1){const __d=dynSanitize(e?.dynamics),__r=hbDyn(e,a);if(__d){__r.dyn=__r.dyn||__d;if(__d.some(p=>p.kind==="triangle"||p.kind==="fullback"&&p.mode==="overlap"))__r.overlap=Math.max(__r.overlap,.9)}return __r}\nfunction hbDyn(e,a=!1){', 1], [['...t?{instructions:t}:{},'], '...t?{instructions:t}:{},...(dynSanitize(e.dynamics)?{dynamics:dynSanitize(e.dynamics)}:{}),', 1]]
DINAMICAS_PATCHES_DADOS_UI = [[['function XLa({side:e,values:a,plan:t,onSet:o,onResetPlan:n,onClearAll:r,kit:i,cloth:s,keeperKit:l,plans:c,triggers:d,onTriggers:u,attackSlots:f,onAttackSlots:h,attackMen:p,advice:y,advisorInput:g,showTips:b=!0,initialOpenLine:_,onConsumedOpenLine:v}){const[k,A]=J.useState(null),'], '// WLF — editor de dinâmicas ofensivas combináveis (modal padrão do jogo:\n// GT size lg + wlf-pick has-preview + diagrama Dq com os dois lados).\n// Textos PT literais: o dicionário ti.* em PT não está neste bundle\n// (auditoria §1.1/§3.4); migrar para chaves ti.dyn.* quando houver pack.\nfunction dynDiagram(list, menIn) {\n  const men = dynMen(menIn);\n  const at = m => [Math.max(3, Math.min(65, m.width * 68)),\n    Math.max(4, Math.min(101, m.depth * 105))];\n  const lit = new Set(), arrows = [];\n  const run = (from, to) => arrows.push({ from, to, kind: "run", bend: .08 });\n  for (const p of dynSanitize(list) || []) {\n    const o = dynOwners(p, men);\n    for (const k of DYN_KEYS[p.kind] || []) if (o[k]) lit.add(o[k].id);\n    const sideX = p.side === "L" ? 6 : 62;\n    if (p.kind === "triangle" && o.wing && o.fb && o.mid) {\n      run(at(o.wing), [o.mid.width * 68, 58]);\n      run(at(o.fb), [sideX, Math.min(96, o.wing.depth * 105 + 6)]);\n      run(at(o.mid), [o.fb.width * 68, Math.min(60, (o.fb.depth + .18) * 105)]);\n    } else if (p.kind === "fullback" && o.fb) {\n      if (p.mode === "overlap") run(at(o.fb), [sideX, 88]);\n      else if (p.mode === "inverted")\n        run(at(o.fb), [(p.side === "L" ? .35 : .65) * 68, 38]);\n      else run(at(o.fb), [o.fb.width * 68, Math.max(10, o.fb.depth * 105 - 8)]);\n    } else if (p.kind === "wingMid" && o.wing && o.mid) {\n      run(at(o.wing), [o.mid.width * 68, 58]);\n      run(at(o.mid), at(o.wing));\n    } else if (p.kind === "nine" && p.mode === "drop" && o.nine) {\n      run(at(o.nine), [34, 56]);\n    } else if (p.kind === "nine" && p.mode === "wide" && o.nine && o.wing) {\n      run(at(o.nine), at(o.wing));\n      run(at(o.wing), at(o.nine));\n    }\n  }\n  return { span: [0, 105], arrows, ball: [35.6, 71.6],\n    men: men.map(m => ({ at: at(m), n: m.n,\n      ...(m.role === "GK" ? { kind: "keeper" }\n        : lit.has(m.id) ? { kind: "lit" } : {}) })) };\n}\nconst DYN_CATALOG = [\n  { label: "Triângulo esquerdo", does: "Ponta fecha por dentro, lateral passa por fora, meia cobre o lugar do lateral.", piece: { kind: "triangle", side: "L", phase: "final" } },\n  { label: "Triângulo direito", does: "O mesmo, pelo outro lado — os dois lados são independentes.", piece: { kind: "triangle", side: "R", phase: "final" } },\n  { label: "Lateral esquerdo por fora", does: "Overlap do lateral esquerdo, sem mexer no ponta nem no meia.", piece: { kind: "fullback", side: "L", mode: "overlap", phase: "final" } },\n  { label: "Lateral direito por fora", does: "Overlap do lateral direito.", piece: { kind: "fullback", side: "R", mode: "overlap", phase: "final" } },\n  { label: "Lateral esquerdo invertido", does: "Fecha por dentro, como volante, na construção e na progressão.", piece: { kind: "fullback", side: "L", mode: "inverted", phase: "both" } },\n  { label: "Lateral direito invertido", does: "Fecha por dentro pelo lado direito.", piece: { kind: "fullback", side: "R", mode: "inverted", phase: "both" } },\n  { label: "Lateral esquerdo segura", does: "Não sobe: vira rest defense daquele lado.", piece: { kind: "fullback", side: "L", mode: "hold", phase: "both" } },\n  { label: "Lateral direito segura", does: "Não sobe pelo lado direito.", piece: { kind: "fullback", side: "R", mode: "hold", phase: "both" } },\n  { label: "Troca ponta↔meia esquerda", does: "O ponta nomeado troca de lugar com o meia nomeado, com a bola.", piece: { kind: "wingMid", side: "L", phase: "final" } },\n  { label: "Troca ponta↔meia direita", does: "Troca nomeada pelo lado direito.", piece: { kind: "wingMid", side: "R", phase: "final" } },\n  { label: "Nove recua na saída", does: "Na construção, o centroavante desce entre linhas para ligar o jogo.", piece: { kind: "nine", mode: "drop", phase: "build" } },\n  { label: "Nove ataca a ponta esquerda", does: "Na progressão, o nove vai para a ponta esquerda e o ponta ocupa o centro.", piece: { kind: "nine", mode: "wide", side: "L", phase: "final" } },\n  { label: "Nove ataca a ponta direita", does: "O mesmo, pela ponta direita. Combina com o nove recuando na saída.", piece: { kind: "nine", mode: "wide", side: "R", phase: "final" } },\n];\nfunction DynEditor({ dynamics, men, rotation, kit, onSave, onClose }) {\n  const [list, setList] = J.useState(() => dynSanitize(dynamics) || []);\n  const [sel, setSel] = J.useState(0);\n  const xi = dynMen(men);\n  const check = dynCheck(list, xi);\n  const piece = list[Math.min(sel, Math.max(0, list.length - 1))];\n  const upd = (i, next) => setList(list.map((p, j) => j === i ? next : p));\n  const move = (i, d) => {\n    const j = i + d;\n    if (j < 0 || j >= list.length) return;\n    const next = [...list];\n    [next[i], next[j]] = [next[j], next[i]];\n    setList(next); setSel(j);\n  };\n  const ownerName = (p, k) => {\n    const o = dynOwners(p, xi)[k];\n    return o ? (o.name || `#${o.n ?? ""}`) : "—";\n  };\n  const keyLabel = { fb: "Lateral", mid: "Meia", wing: "Ponta", nine: "Nove" };\n  const card = { background: "var(--well)", border: "1px solid var(--line)",\n    borderRadius: 10, padding: "8px 10px", display: "flex",\n    flexDirection: "column", gap: 4 };\n  return m.jsx(GT, { title: "Dinâmicas ofensivas",\n    subtitle: "Peças combináveis por lado, dono e fase. A ordem é a prioridade: a primeira manda.",\n    size: "lg", onClose,\n    footer: m.jsxs("div", { style: { display: "flex", gap: 8, justifyContent: "flex-end" },\n      children: [\n        m.jsx(ht, { kind: "frame", onClick: onClose, children: "Cancelar" }),\n        m.jsx(ht, { kind: "main",\n          onClick: () => { onSave(list.length ? list : undefined); onClose(); },\n          children: "Salvar dinâmicas" })] }),\n    children: m.jsxs("div", { className: "wlf-pick has-preview wlf-dyn",\n      children: [\n        m.jsxs("div", { className: "wlf-pick__list wlf-dyn__list",\n          style: { display: "flex", flexDirection: "column", gap: 10,\n            maxHeight: "min(62vh,520px)", overflowY: "auto", paddingRight: 4 },\n          children: [\n            rotation && rotation !== "none" && m.jsx("div",\n              { className: "wlf-pick__notice", children: m.jsx(h0,\n                { tone: "warn", inline: !0, children:\n                  "A rotação antiga continua valendo onde nenhuma dinâmica manda (prioridade menor que todas as peças)." }) }),\n            check.conflicts.length > 0 && m.jsx("div",\n              { className: "wlf-pick__notice", children: m.jsx(h0,\n                { tone: "warn", inline: !0, children: check.conflicts.map(c => c.msg).join(" ") }) }),\n            m.jsx("div", { className: "t-small c-muted", children:\n              `Rest defense estimado: ${check.rest} atrás da bola${check.restParts.length ? ` (${check.restParts.join(" + ")})` : ""}. Conflito não bloqueia salvar — a prioridade resolve.` }),\n            list.length === 0 && m.jsx("div", { className: "t-small c-muted",\n              children: "Nenhuma dinâmica: o time joga como hoje. Adicione peças abaixo e combine os dois lados." }),\n            list.map((p, i) => m.jsxs("div",\n              { style: { ...card, ...(i === sel ? { outline: "2px solid var(--foot, #46ce8c)" } : {}) },\n                onClick: () => setSel(i), children: [\n                m.jsxs("div", { style: { display: "flex", gap: 6, alignItems: "center" },\n                  children: [\n                    m.jsx("b", { style: { flex: 1 },\n                      children: `${i + 1}. ${dynLabel(p)}${check.dormant[i] ? " (dormente)" : ""}` }),\n                    m.jsx(ht, { size: "sm", kind: "frame", disabled: i === 0,\n                      onClick: e => { e.stopPropagation(); move(i, -1); }, children: "↑" }),\n                    m.jsx(ht, { size: "sm", kind: "frame", disabled: i === list.length - 1,\n                      onClick: e => { e.stopPropagation(); move(i, 1); }, children: "↓" }),\n                    m.jsx(ht, { size: "sm", kind: "frame",\n                      onClick: e => { e.stopPropagation();\n                        setList(list.filter((_, j) => j !== i)); setSel(0); },\n                      children: "Remover" })] }),\n                m.jsx("small", { className: "c-muted", children:\n                  `${dynPhaseName(p.phase)} · ${(p.kind === "nine" && p.mode === "drop" ? ["nine"] : DYN_KEYS[p.kind]).map(k => `${keyLabel[k]}: ${ownerName(p, k)}${p.owners?.[k] ? "" : " (automático)"}`).join(" · ")}` }),\n              ] }, i)),\n            piece && m.jsxs("div", { style: card, children: [\n              m.jsx("b", { children: `Editar: ${dynLabel(piece)}` }),\n              m.jsx(wi, { pick: !0, fill: !0, small: !0, label: "Fase",\n                value: piece.phase,\n                onChange: ph => upd(Math.min(sel, list.length - 1), { ...piece, phase: ph }),\n                items: [{ id: "build", label: "Saída" },\n                  { id: "final", label: "Terço final" },\n                  { id: "both", label: "Sempre" }] }),\n              (piece.kind === "nine" && piece.mode === "drop" ? ["nine"] : DYN_KEYS[piece.kind])\n                .map(k => m.jsxs("label", { style: { display: "flex", gap: 8, alignItems: "center" },\n                  children: [\n                    m.jsx("span", { className: "t-small", style: { minWidth: 52 },\n                      children: keyLabel[k] }),\n                    m.jsxs("select", { value: piece.owners?.[k] || "",\n                      style: { flex: 1, minHeight: 34, borderRadius: 8 },\n                      onChange: e => {\n                        const owners = { ...(piece.owners || {}) };\n                        if (e.target.value) owners[k] = e.target.value;\n                        else delete owners[k];\n                        upd(Math.min(sel, list.length - 1),\n                          { ...piece, ...(Object.keys(owners).length ? { owners } : { owners: undefined }) });\n                      },\n                      children: [\n                        m.jsx("option", { value: "",\n                          children: `Automático (${ownerName({ ...piece, owners: undefined }, k)})` }),\n                        xi.filter(man => man.role !== "GK").map(man =>\n                          m.jsx("option", { value: man.id,\n                            children: `${man.n ?? ""} ${man.name || man.id} (${man.role})` }, man.id)),\n                      ] })] }, k)),\n            ] }),\n            m.jsx("h4", { className: "t-small", style: { margin: "4px 0 0" },\n              children: "Adicionar peça (máx. 6)" }),\n            m.jsx("div", { style: { display: "grid",\n                gridTemplateColumns: "repeat(auto-fill,minmax(180px,1fr))", gap: 8 },\n              children: DYN_CATALOG.map(c => m.jsxs("button",\n                { type: "button", disabled: list.length >= 6,\n                  style: { ...card, textAlign: "left", cursor: "pointer", color: "inherit" },\n                  onClick: () => { setList([...list, { ...c.piece }]); setSel(list.length); },\n                  children: [m.jsx("b", { children: c.label }),\n                    m.jsx("small", { className: "c-muted", children: c.does })] },\n                c.label)) }),\n          ] }),\n        m.jsx("div", { className: "wlf-pick__preview", children:\n          m.jsx(Dq, { diagram: dynDiagram(list, xi), kit,\n            label: "Dinâmicas ofensivas — os dois lados" }) }),\n      ] }) });\n}\n\nfunction XLa({side:e,values:a,plan:t,onSet:o,onResetPlan:n,onClearAll:r,kit:i,cloth:s,keeperKit:l,plans:c,triggers:d,onTriggers:u,attackSlots:f,onAttackSlots:h,attackMen:p,advice:y,advisorInput:g,showTips:b=!0,initialOpenLine:_,onConsumedOpenLine:v,dynamics:dyn,onDynamics:dynSave,dynMen}){const[k,A]=J.useState(null),[dynOpen,setDynOpen]=J.useState(!1),', 1], [['const x=k&&"plan"in k?c?.[k.plan]:void 0,F=J.useMemo(()=>t&&Object.keys(t).length?{...t,...a??{}}:a,[t,a]),'], 'const x=k&&"plan"in k?c?.[k.plan]:void 0,F=J.useMemo(()=>t&&Object.keys(t).length?{...t,...a??{}}:a,[t,a]),dynList=dynSanitize(dyn)||[],dynChk=dynSave?dynCheck(dynList,dynMen||[]):null,dynLine=dynSave?m.jsx($D,{name:"Dinâmicas ofensivas",sub:dynList.length&&F?.rotation&&F.rotation!=="none"?"A rotação vale onde nenhuma dinâmica manda":void 0,set:dynList.length>0,value:m.jsxs(m.Fragment,{children:[dynChk.conflicts.length>0&&m.jsx(jda,{words:dynChk.conflicts[0].msg,severe:dynChk.conflicts.some(c=>c.severe)}),dynSummary(dynList)]}),onOpen:()=>setDynOpen(!0)}):null,', 1], [['children:[ce&&m.jsx("h4",{className:"t-small wlf-ipanel__group",children:w(`ti.group.${ce}`)}),X,'], 'children:[ce&&m.jsx("h4",{className:"t-small wlf-ipanel__group",children:w(`ti.group.${ce}`)}),X,P==="rotation"&&dynLine,', 1], [['k&&"triggers"in k&&u&&m.jsx(IZn,'], 'dynOpen&&dynSave&&m.jsx(DynEditor,{dynamics:dynList,men:dynMen||[],rotation:F?.rotation,kit:i,onSave:dynSave,onClose:()=>setDynOpen(!1)}),k&&"triggers"in k&&u&&m.jsx(IZn,', 1], [['triggers:l.triggers,onTriggers:Fn=>{Ta||ye({triggers:Fn})},plans:{possession:'], 'dynamics:l.dynamics,onDynamics:Ta?void 0:Fn=>ye({dynamics:Fn}),dynMen:lt.map((Fn,Hn)=>{const Ji=c.find(td=>td.id===Ue[Hn]);return{id:Ue[Hn],n:Ke(Ue[Hn])??Ji?.number,name:Ji?yr(Ji.name):"",role:Fn.role,depth:Fn.depth,width:Fn.width}}),triggers:l.triggers,onTriggers:Fn=>{Ta||ye({triggers:Fn})},plans:{possession:', 1]]
DINAMICAS_PATCHES_COMPLETO = [[['${a.rotate??""}`;for(let p=0;p<e.onPitch.length;p++)'], '${a.rotate??""}${a.dyn?"|"+JSON.stringify(a.dyn):""}`;for(let p=0;p<e.onPitch.length;p++)', 1], [['const h={key:t,restSet:i,lineSet:s,attackRows:l,buildRows:c,rotation:u};return uze.set(e,h),h}'], 'const dynC=a.dyn?dynClaims(a.dyn,n.map(p=>({id:p.id,role:p.slot.role,depth:p.slot.depth,width:p.slot.width,finishing:p.a.finishing,ref:p}))):null;if(dynC&&u&&(dynC.turns.has(u.wide)||dynC.turns.has(u.other)||dynC.fb.has(u.wide)||dynC.fb.has(u.other)))u=null;e.__dynFb=dynC?dynC.fb:null,e.__dynFbKnobs=a,e.__dynFbRev=e.tacticsRev;const h={key:t,restSet:i,lineSet:s,attackRows:l,buildRows:c,rotation:u,dynTurns:dynC?dynC.turns:null,dynFb:dynC?dynC.fb:null};return uze.set(e,h),h}', 1], [['function bwo(e,a){const t=ANe(e);'], 'function bwo(e,a){if(e.knobs.dyn){const d=vNe(e).dynTurns?.get(a);if(d?.length)return d.length>1?{...d[0],alt:d[1]}:d[0]}const t=ANe(e);', 1], [['const o=_wo(e,a,t),n=e.knobs,r=t&&n.rotate?bwo(e,a):null,'], 'const o=_wo(e,a,t),n=e.knobs,r=t&&(n.rotate||n.dyn)?bwo(e,a):null,', 1], [['i=a.inPossession&&a.knobs.turn&&o>e.pitch.LENGTH/3?a.knobs.turn:a.slot,'], 'i=a.inPossession&&a.knobs.turn?dynTurnSlot(a.knobs.turn,o,e.pitch.LENGTH)??a.slot:a.slot,', 1], [['s=a.inPossession&&o.turn&&i>r.LENGTH/3?o.turn:a.slot,'], 's=a.inPossession&&o.turn?dynTurnSlot(o.turn,i,r.LENGTH)??a.slot:a.slot,', 1], [['i=t.inPossession&&!!n.turn&&r>a.pitch.LENGTH/3,s=i?n.turn:t.slot,'], 'i=t.inPossession&&!!n.turn&&!!dynTurnSlot(n.turn,r,a.pitch.LENGTH),s=i?dynTurnSlot(n.turn,r,a.pitch.LENGTH):t.slot,', 1], [['const T=a.inPossession&&!!o.turn&&i>r.LENGTH/3?'], 'const T=a.inPossession&&!!o.turn&&!!dynTurnSlot(o.turn,i,r.LENGTH)?', 1], [['${g?`${g.role}:${g.depth}:${g.width}:${i?1:0}`:""}'], '${g?`${g.role}:${g.depth}:${g.width}:${i?1:0}:${g.phase??""}:${g.alt?g.alt.role+g.alt.depth+g.alt.width:""}`:""}', 1], [['if(!t&&!((o==="W"||o==="WM")&&r==="WIDE"))return null;'], 'if(!t&&!((o==="W"||o==="WM")&&r==="WIDE")&&dynFbMode(e,a)!=="inverted")return null;', 1], [['if(o==="FB"){if(t==="tucked")'], 'if(o==="FB"){if(t!=="tucked"&&t!=="overlapping"&&t!=="inverted"&&dynFbMode(e,a)==="inverted"){const i=r==="WIDE"?17.5:r==="INSIDE"?6.5:se.SIX_WIDTH/2;return{group:"DM",across:n?r==="WIDE"?.2:.35:r==="WIDE"?.8:.65,metres:(n?1:-1)*i}}if(t==="tucked")', 1], [['if(R>=F||H!==0&&O.has(H)||!W||(yYe.get(D)??-99)>e.t||a.runs(D)<0||k$(a,D))continue;'], 'if(R>=F||H!==0&&O.has(H)||!W||(yYe.get(D)??-99)>e.t||a.runs(D)<0||k$(a,D)||dynFbMode(a,D,i)==="hold")continue;', 1], [['const B=a.roleOf(D)==="overlapping",L=n.rotate==="WING"?1.45:1,'], 'const B=a.roleOf(D)==="overlapping",L=n.rotate==="WING"||dynFbMode(a,D,i)==="overlap"?1.45:1,', 1], [['const P=B||n.rotate==="WING"?6:5.2;'], 'const P=B||n.rotate==="WING"||dynFbMode(a,D,i)==="overlap"?6:5.2;', 1], [['yYe.set(D,e.t+P+(B?4.5+e.rng.next()*5.5:n.rotate==="WING"?5.5+e.rng.next()*6.5:7.5+e.rng.next()*8.5))'], 'yYe.set(D,e.t+P+(B?4.5+e.rng.next()*5.5:n.rotate==="WING"||dynFbMode(a,D,i)==="overlap"?5.5+e.rng.next()*6.5:7.5+e.rng.next()*8.5))', 1], [['A!=="FB"&&(p&&(p.kind==="WING_MIDFIELD"||p.kind==="WIDE_NINE")&&k===p.wide||y)'], 'A!=="FB"&&(p&&(p.kind==="WING_MIDFIELD"||p.kind==="WIDE_NINE")&&k===p.wide||y||a.knobs.dyn&&vNe(a).dynTurns?.has(k))', 1], [['||$e(k.x,l)>n+3||a.runs(k)<0||k$(a,k)||a.roleOf(k)==="widePlaymaker"'], '||$e(k.x,l)>n+3||a.runs(k)<0||k$(a,k)||dynFbMode(a,k)==="hold"||a.roleOf(k)==="widePlaymaker"', 1], [['replaced(a,t){'], 'replaced(a,t){dynInherit(this,a,t);', 1]]
DINAMICAS_PATCHES_RAPIDO = [[['const Te=()=>u.map(ye=>oS.map(ze=>Nu(Kt.lean[ze],ye.style)+Vqe(ye.tactics,ze,"lean")+Sup(ye,ze))),Le=()=>u.map(ye=>oS.map(ze=>Nu(Kt.allow[ze],ye.style)+Vqe(ye.tactics,ze,"allow")));'], 'const Te=()=>u.map(ye=>oS.map(ze=>Nu(Kt.lean[ze],ye.style)+Vqe(ye.tactics,ze,"lean")+Sup(ye,ze)+dynQuick(ye,ze,"lean",u[1-u.indexOf(ye)]))),Le=()=>u.map(ye=>oS.map(ze=>Nu(Kt.allow[ze],ye.style)+Vqe(ye.tactics,ze,"allow")+dynQuick(ye,ze,"allow",u[1-u.indexOf(ye)])));', 1]]
DINAMICAS_PATCHES = (DINAMICAS_PATCHES_HELPER + DINAMICAS_PATCHES_DADOS_UI
                    + DINAMICAS_PATCHES_COMPLETO + DINAMICAS_PATCHES_RAPIDO)
DINAMICAS_CSS = '/* WLF dinâmicas ofensivas — editor em paisagem baixa (aditivo).\n   O editor funciona sem este bloco (classes wlf-pick/GT/Dq + estilos\n   inline); aqui só o ajuste fino 844x390: lista rola, diagrama fica. */\n@media (pointer:coarse) and (max-height:560px){\n  .wlf-mobile .wlf-dyn{gap:10px}\n  .wlf-mobile .wlf-dyn__list{max-height:calc(100dvh - 150px)!important}\n  .wlf-mobile .wlf-dyn .wlf-pick__preview .wlf-diag{max-height:calc(100dvh - 150px)}\n}\n'
MAIN_PATCHES = MAIN_PATCHES + DINAMICAS_PATCHES
MOBILE_CSS = MOBILE_CSS + DINAMICAS_CSS

BOLAPARADA_PATCHES_DADOS = [[['Gze=["zone","man","post","counter"],Zma=4'], 'Gze=["zone","man","post","counter"],__wlfAze=["attack","block","decoy","edge","rest"],__wlfSP=(()=>{const info=new WeakMap,clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),dist=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y);return{job:r=>r==="decoy"?"DECOY":r==="block"?"SCREEN":r==="edge"?"EDGE":r==="rest"?"REST":"WIDE",reg:(p,role,known,restart,match,intent,intentTo)=>{__wlfAze.includes(role)?info.set(p,{role,known:clamp(known,0,1),restart,at:match.t,...(intent?{intent,intentTo}:{})}):info.delete(p)},threat:(p,restart)=>{const i=info.get(p);return p.a.aerial+(i&&i.restart===restart&&i.role==="decoy"?.15*i.known:0)},threats:(plan,short)=>{const runs=plan.runs;if(!runs.some(r=>r.role))return runs.filter(r=>r.d<K6.box&&r.p!==short).map(r=>r.p);return runs.filter(r=>r.p!==short&&(r.role==="attack"||r.role==="decoy"||(!r.role||r.role==="attack2"||r.role==="decoy2")&&r.d<K6.box)).map(r=>r.p)},promote:(v,t)=>{const runs=v.runs;if(!runs.some(r=>r.role))return!1;let atk=null,dec=null;for(const r of runs){if(r.role==="attack"&&(!atk||r.p.a.aerial>atk.p.a.aerial))atk=r;if(r.role==="decoy"&&(!dec||r.p.a.aerial>dec.p.a.aerial))dec=r}for(const r of runs){if(r.role==="attack"&&r!==atk)r.role="attack2";if(r.role==="decoy"&&r!==dec){r.role="decoy2";const i=info.get(r.p);i&&(i.role="decoy2")}if(r.role==="edge"&&!r.to&&r.d>=14&&r.d<=24)r.to=[r.d,r.o]}if(!atk||t.short||t.shot)return!1;const aim=t.aim?[t.aim.d,t.aim.o]:atk.to??[atk.d,atk.o];if(!t.aim)v.spAim={d:aim[0],o:aim[1],...(atk.intent?{intent:atk.intent}:{})};let zone="SPOT",best=1/0;for(const z of Object.keys(v.aims)){const d=Math.hypot(v.aims[z][0]-aim[0],v.aims[z][1]-aim[1]);d<best&&(best=d,zone=z)}atk.job=zone;const end=atk.to??[atk.d,atk.o];Math.hypot(end[0]-aim[0],end[1]-aim[1])<=K6.at&&(atk.to=void 0);return!0},screen:(e,a,defTeam,v,pos,set,minDist)=>{if(!v||v.drawn?.short||v.drawn?.shot)return;const runs=v.runs,atk=runs.find(r=>r.role==="attack"),blocks=runs.filter(r=>r.role==="block").sort((x,y)=>y.p.a.strength-x.p.a.strength).slice(0,2);if(!atk||!blocks.length)return;const known=clamp(v.drawn?.known??1,0,1);if(known<=0)return;const aimD=v.drawn?.aim??v.spAim??(atk.to?{d:atk.to[0],o:atk.to[1]}:{d:atk.d,o:atk.o}),aim=Mg(v,aimD.d,aimD.o),posOf=p=>pos.get(p)??{x:p.x,y:p.y},atkPos=posOf(atk.p);let target=null;for(const[m,i]of Lg.get(defTeam)??[])if(i.set&&i.a===atk.p){target=m;break}const zonal=!target;if(zonal){let best=1/0;for(const p of defTeam.onPitch){if(p.isKeeper||p.sentOff||p.injured)continue;const d=dist(posOf(p),aim);d<best&&(best=d,target=p)}}if(!target)return;const before=dist(posOf(target),atkPos),aimBefore=dist(posOf(target),aim);let total=0;for(const b of blocks){const bp=posOf(b.p),tp=posOf(target);let s=clamp(.7+1.1*(b.p.a.strength-target.a.strength)+.3*(b.p.a.offBall-.5),.4,1.6)*known;const tx=atkPos.x-tp.x,ty=atkPos.y-tp.y,tl=Math.hypot(tx,ty)||1,sp={x:tp.x+tx/tl*.9,y:tp.y+ty/tl*.9};let factor=1;if(zonal){if(dist(bp,tp)>4)continue;s*=.4;set(b.p,sp.x,sp.y)}else if(dist(bp,sp)>6)factor=.5;else set(b.p,sp.x,sp.y);s=Math.min(s*factor,Math.max(0,2*known-total));if(s<=0)continue;total+=s;let dx=tp.x-aim.x,dy=tp.y-aim.y,dl=Math.hypot(dx,dy);if(dl<.01){dx=tp.x-atkPos.x;dy=tp.y-atkPos.y;dl=Math.hypot(dx,dy)||1}let nx=tp.x+dx/dl*s,ny=tp.y+dy/dl*s;if(minDist>0){const d=Math.hypot(nx-a.x,ny-a.y);if(d<minDist){const k=minDist/(d||1);nx=a.x+(nx-a.x)*k;ny=a.y+(ny-a.y)*k}}set(target,nx,ny)}const log=globalThis.__WLF_SP_LOG;Array.isArray(log)&&log.push({kind:"screen",restart:a.kind,zonal,attack:atk.p.id,target:target.id,before,after:dist(posOf(target),atkPos),aimBefore,aimAfter:dist(posOf(target),aim),shift:total,known})},logShot:(e,p,origin,header,xg)=>{const log=globalThis.__WLF_SP_LOG;if(!Array.isArray(log)||origin!=="corner"&&origin!=="free_kick"&&origin!=="direct")return;let near=1/0,nearId=null;for(const d of e.other(p.side).onPitch){if(d.isKeeper||d.sentOff)continue;const dd=Math.hypot(d.x-p.x,d.y-p.y);dd<near&&(near=dd,nearId=d.id)}const i=info.get(p);log.push({kind:"shot",setPiece:origin,header:!!header,shooter:p.id,role:i&&e.t-i.at<40?i.role:null,near,nearId,xg})},intentHeader:(e,a)=>{const i=info.get(a);if(!i||i.role!=="attack"||!i.intent||e.t-i.at>40)return!1;const s=e.goalX(a.side),l=Math.hypot(s-a.x,Ce-a.y);if(l>=18||Math.abs(a.y-Ce)>=16)return!1;const rec=i.intentTo?e.teams[a.side].onPitch.find(p=>p.id===i.intentTo||e.teams[a.side].planKey(p)===i.intentTo):null;let flick=i.intent==="flick";if(i.intent==="mixed"){let press=99,free=99;for(const d of e.other(a.side).onPitch){if(d.sentOff||d.isKeeper)continue;press=Math.min(press,dist(d,a));rec&&(free=Math.min(free,dist(d,rec)))}flick=!!rec&&free>2.2&&(press<1.3||Math.abs(a.y-Ce)>5.5||l>10.5)}if(flick&&(!rec||rec.sentOff||rec.injured))return!1;e.touch(a,!1,!0,!0);a.noTouchT=.4;const log=globalThis.__WLF_SP_LOG;Array.isArray(log)&&log.push({kind:"intent",intent:i.intent,flick,by:a.id,to:rec?rec.id:null});if(flick){const tx=rec.x+rec.vx*.35,ty=rec.y+rec.vy*.35,F=Math.hypot(tx-a.x,ty-a.y),ang=Math.atan2(ty-a.y,tx-a.x)+e.rng.gauss()*(.06+(1-a.heading)*.14),T=clamp(F/5.5,.55,1.1),sp=F/T;e.ball.setVelocity(Math.cos(ang)*sp,Math.sin(ang)*sp,clamp((.5*9.81*T*T-e.ball.z)/Math.max(.3,T),.4,3.5));e.registerKick(a,"HEADER",rec,tx,ty);a.setAct(xa.HEADER,tS,ang);rec.noTouchT=0;return!0}const C=Ce+e.headerAim(a,s),E=.3+e.rng.next()*1.6,I=10.4+(a.a.aerial+a.heading)*2.55+a.a.strength*2,T=(hge.angle+hge.contact/Math.max(5.5,l))*(.07+(1-a.heading)*.12)/hge.skillMean;e.shoot(a,s,C,E,I,T,!0);a.setAct(xa.HEADER,tS,Math.atan2(C-a.y,s-a.x));return!0},quick:(att,def)=>{const plans=(att?.setPlans??[]).filter(p=>p.own&&!p.short&&!p.shot&&(p.kind==="CORNER"||p.kind==="FREE_KICK")&&p.men&&Object.values(p.men).some(m=>__wlfAze.includes(m?.role)));if(!plans.length)return 1;let man=0,zone=0;for(const p of(def?.setPlans??[]).filter(p=>!p.own&&p.men))for(const m of Object.values(p.men)){if(m?.role==="man")man++;else if(m?.role==="zone"||m?.role==="post")zone++}let hxh;if(man+zone>0)hxh=man/(man+zone);else{const mk=def?.detail?.setMarking??def?.instructions?.setMarking??{man:"MAN",mixed:"MIXED",zonal:"ZONAL"}[def?.setPieces?.cornerAgainst];hxh=mk==="MAN"?1:mk==="ZONAL"?.1:.45}let gain=0;for(const p of plans){const roles=Object.values(p.men).map(m=>m?.role),known=clamp(p.known??1,0,1);gain+=known*(.03*(roles.includes("attack")?1:0)+Math.min(2,roles.filter(r=>r==="block").length)*(.035*hxh+.015*(1-hxh))+(roles.includes("decoy")?.055*hxh+.005*(1-hxh):0))}return 1+Math.min(typeof __wlfSetQuick==="function"&&hxh>=.99?.09:.12,gain/plans.length)}}})(),Zma=4', 1], [['c=!t&&Array.isArray(e.roles)&&e.roles.length===11?e.roles:null'], 'c=Array.isArray(e.roles)&&e.roles.length===11?e.roles:null', 1], [['d=a.ours.map((E,I)=>{const T=c&&I>0?c[I]:null;return T?{...i(E),role:T}:i(E)})'], 'd=a.ours.map((E,I)=>{const T=c&&I>0&&(t?__wlfAze:Gze).includes(c[I])?c[I]:null;return T?{...i(E),role:T}:i(E)})', 1]]
BOLAPARADA_PATCHES_UI = [[['"splan.tool.role":"Duty"'], '"splan.tool.role":"Função"', 1], [['"splan.tool.role.tip":"Pick a duty and click a defender on the pitch: zonal, man-mark, post guard or counter outlet."'], '"splan.tool.role.tip":"Escolha uma função e clique num jogador. Ataque: ATACAR, BLOQUEAR, ISCA, SOBRA, REST. Defesa: zonal, homem a homem, poste ou saída."', 1], [['"splan.role.counter.tip":"Stays upfield as a counter-attack outlet."'], '"splan.role.counter.tip":"Stays upfield as a counter-attack outlet.","splan.role.attack":"ATACAR","splan.role.attack.short":"A","splan.role.attack.tip":"A bola é pra ele: ataca a entrega vindo da corrida desenhada. Zona doce do spot: 6–8,5 m do gol; a partir de 9,5 m a chance cai. Quem decide onde ele para é você.","splan.intent":"Intenção do ATACAR","splan.intent.direct":"DIRETO","splan.intent.flick":"ESCORAR","splan.intent.mixed":"MISTO","splan.intent.to":"Escora pra","splan.intent.tip":"DIRETO cabeceia pro gol. ESCORAR desvia na primeira trave pro companheiro escolhido. MISTO decide na hora: ângulo bom finaliza, fechado/pressionado escora.","splan.role.block":"BLOQUEAR","splan.role.block.short":"B","splan.role.block.tip":"Faz screen no marcador do atacante: entra no caminho dele e o atrasa. Contra zonal vale menos.","splan.role.decoy":"ISCA","splan.role.decoy.short":"I","splan.role.decoy.tip":"Alto, arrasta um marcador homem a homem para longe; a bola não é pra ele. Contra zonal, quase não vale.","splan.role.edge":"SOBRA","splan.role.edge.short":"S","splan.role.edge.tip":"Espera na borda da área pela sobra.","splan.role.rest":"REST","splan.role.rest.short":"R","splan.role.rest.tip":"Fica atrás: proteção contra o contra-ataque."', 1], [['te=A&&t5(A.situation)?["move","run","ball","pen","text","eraser"]:["move","role","pen","text","eraser"]'], 'te=A&&t5(A.situation)?["move","run","role","ball","pen","text","eraser"]:["move","role","pen","text","eraser"]', 1], [['Y=xe=>{if(!A||t5(A.situation)||xe<=0)return;const We=A.roles?.length===11?[...A.roles]:Array(11).fill(null);We[xe]=We[xe]===h?null:h,F(A.board,We)}'], 'Y=xe=>{if(!A||xe<=0)return;const ba=(t5(A.situation)?__wlfAze:Gze).includes(h)?h:t5(A.situation)?"attack":"man",We=A.roles?.length===11?[...A.roles]:Array(11).fill(null);We[xe]=We[xe]===ba?null:ba,We[xe]&&(ba==="attack"||ba==="decoy")&&We.forEach((ra,sa)=>{sa!==xe&&ra===ba&&(We[sa]=null)}),F(A.board,We)}', 1], [['Ge=!Q||Q.own?null:Gze.map(xe=>({role:xe,n:Q.men.filter(We=>We.role===xe).length})).filter(xe=>xe.n>0)'], 'Ge=!Q?null:(Q.own?__wlfAze:Gze).map(xe=>({role:xe,n:Q.men.filter(We=>We.role===xe).length})).filter(xe=>xe.n>0)', 1], [['defRoles:t5(A.situation)?void 0:A.roles'], 'defRoles:A.roles', 1], [['!t5(A.situation)&&ge==="role"&&m.jsx(Pl,{label:w("splan.tool.role"),className:"wlf-draw__grid",children:Gze.map(xe=>m.jsx(vi,{selected:h===xe,'], 'ge==="role"&&m.jsx(Pl,{label:w("splan.tool.role"),className:"wlf-draw__grid",children:(t5(A.situation)?__wlfAze:Gze).map(xe=>m.jsx(vi,{selected:((t5(A.situation)?__wlfAze:Gze).includes(h)?h:t5(A.situation)?"attack":"man")===xe,', 1], [['oe>0&&m.jsxs("div",{children:[m.jsx("dt",{children:w("splan.read.for")})'], 'Ge&&Ge.length>0&&m.jsxs("div",{children:[m.jsx("dt",{children:w("splan.tool.role")}),m.jsx("dd",{children:Ge.map(xe=>{const We=Q.men.findIndex(ra=>ra.role===xe.role);return m.jsxs("span",{className:"wlf-splan__run",children:[w(`splan.role.${xe.role}`),": ",xe.role==="attack"||xe.role==="decoy"?le(We):xe.n]},xe.role)})})]}),oe>0&&m.jsxs("div",{children:[m.jsx("dt",{children:w("splan.read.for")})', 1]]
BOLAPARADA_PATCHES_MOTOR = [[['v.runs.push({p:E,job:"WIDE",d:T,o:S,'], '__wlfSP.reg(E,I.role,1-k,a,e,I.intent,I.intentTo),v.runs.push({p:E,job:__wlfSP.job(I.role),...(I.role?{role:I.role}:{}),...(I.intent?{intent:I.intent}:{}),d:T,o:S,', 1], [['const C=(E,I,T)=>{let S=null,N=1/0;for(const x of v.runs){if(T.includes(x)||x.p===v.short)continue;'], 'const C=(E,I,T)=>{let S=null,N=1/0;for(const x of v.runs){if(T.includes(x)||x.p===v.short||x.role&&x.role!=="attack")continue;', 1], [['if(t.aim){const E=C(t.aim.d,t.aim.o,[]);'], 'if(__wlfSP.promote(v,t)){}else if(t.aim){const E=C(t.aim.d,t.aim.o,[]);', 1], [['if(!n.aim)return n.shot?null:v8e(e,a,t,o,t.kind==="CORNER");'], 'if(!n.aim&&!o.spAim)return n.shot?null:v8e(e,a,t,o,t.kind==="CORNER");', 1], [['u=Mg(o,n.aim.d,n.aim.o)'], 'u=Mg(o,(n.aim??o.spAim).d,(n.aim??o.spAim).o)', 1], [['R=N?N.runs.filter(j=>j.d<K6.box&&j.p!==O).map(j=>j.p)'], 'R=N?__wlfSP.threats(N,O)', 1], [['C=k?k.runs.filter(j=>j.d<K6.box&&j.p!==k.short).map(j=>j.p)'], 'C=k?__wlfSP.threats(k,k.short)', 1], [['for(const n of a.runs){const r=n.p;if(!r.onPitch||r.sentOff||r.injured||r===t.by)continue;'], 'for(const n of a.runs){const r=n.p;if(n.job==="REST"||!r.onPitch||r.sentOff||r.injured||r===t.by)continue;', 1], [['K.shot=Hwo(this,K,a,B,{bx:u,by:f,goalX:t,penalty:l,prev:h,prevShot:p,restart:y})'], 'K.shot=Hwo(this,K,a,B,{bx:u,by:f,goalX:t,penalty:l,prev:h,prevShot:p,restart:y}),__wlfSP.logShot(this,a,K.shot.origin,s,I)', 1]]
BOLAPARADA_PATCHES_ISCA = [[['b=[...r].sort((_,v)=>v.a.aerial-_.a.aerial)'], 'b=[...r].sort((_,v)=>__wlfSP.threat(v,a)-__wlfSP.threat(_,a))', 1], [['g=[...o].sort((S,N)=>N.a.aerial-S.a.aerial)'], 'g=[...o].sort((S,N)=>__wlfSP.threat(N,e)-__wlfSP.threat(S,e))', 1]]
BOLAPARADA_PATCHES_SCREEN = [[['RYe(e,a,n,H,[],R,l,r,d,0),u&&'], 'RYe(e,a,n,H,[],R,l,r,d,0),__wlfSP.screen(e,a,n,N,l,d,0),u&&', 1], [['L&&O?{marker:L,man:O}:null)}else if(a.kind==="FREE_KICK"'], 'L&&O?{marker:L,man:O}:null),__wlfSP.screen(e,a,n,N,l,d,0)}else if(a.kind==="FREE_KICK"', 1], [['RYe(e,a,n,W,B,C,l,r,d,9.4),u&&'], 'RYe(e,a,n,W,B,C,l,r,d,9.4),__wlfSP.screen(e,a,n,k,l,d,9.4),u&&', 1], [['9.4,e.t,L)}else if(a.kind==="THROW_IN")'], '9.4,e.t,L),__wlfSP.screen(e,a,n,k,l,d,9.4)}else if(a.kind==="THROW_IN")', 1]]
BOLAPARADA_PATCHES_RAPIDO = [[['t.chance(be(Kt.cornerShot*Ue(ye,ze,Ca),0,.9))'], 't.chance(be(Kt.cornerShot*Ue(ye,ze,Ca)*__wlfSP.quick(ye.input.tactics,ze.input.tactics),0,.9))', 1], [['t.chance(be(Kt.deliveryShot*Ue(ye,ze,Ie),0,.9))'], 't.chance(be(Kt.deliveryShot*Ue(ye,ze,Ie)*__wlfSP.quick(ye.input.tactics,ze.input.tactics),0,.9))', 1]]
BOLAPARADA_PATCHES = (BOLAPARADA_PATCHES_DADOS + BOLAPARADA_PATCHES_UI
                      + BOLAPARADA_PATCHES_MOTOR + BOLAPARADA_PATCHES_ISCA
                      + BOLAPARADA_PATCHES_SCREEN + BOLAPARADA_PATCHES_RAPIDO)
BOLAPARADA_CSS = '/* WLF bola parada com funcoes: selos ofensivos do desenhador.\n   Base .wlf-splan__role vive no main.css do jogo; aqui so as 5 cores\n   novas, reusando o formato dos selos defensivos. */\n.wlf-splan__role.is-attack{background:#e11d48}\n.wlf-splan__role.is-block{background:#7c3aed}\n.wlf-splan__role.is-decoy{background:#f59e0b;color:#111418}\n.wlf-splan__role.is-edge{background:#0891b2}\n.wlf-splan__role.is-rest{background:#475569}\n'
MAIN_PATCHES = MAIN_PATCHES + BOLAPARADA_PATCHES
MOBILE_CSS = MOBILE_CSS + BOLAPARADA_CSS

SCOUT_PATCHES = [[['function kf(e,a,t=e.leagueId,o){'], '/* WLF scout-bolaparada: esquema defensivo real da IA + scout (fragmento\n   revertivel). Esquema derivado de coachWay + bloco; gravado na tatica\n   gerada por kf. Sem campo novo no save; tatica do usuario intocada. */\nfunction __wlfSetScheme(e,a,n){\nconst df=(a||[]).filter(p=>p&&p.position==="DF"),blk=df.length?df:(a||[]).filter(p=>p&&p.position!=="GK");\nlet air=.68,ht=186;\nif(blk.length){let s=0,h=0;for(const p of blk){const w=Wd(p);s+=(w.aerial+w.marking)/2;h+=p.heightCm??186}air=s/blk.length;ht=h/blk.length}\nconst lean=((n.plans>>>20)%100)/100-.5;\nlet score=oo(`${e.id}:setmark:${n.mind}:${n.edge}:${n.plans}`)/4294967296;\nscore+=lean*.10+(n.edge<16?.05:n.edge<32?-.05:0)+(n.mind<22?.04:n.mind<38?-.04:0)+(.68-air)*.35+(186-ht)*.004;\nreturn score>=.82?"MAN":score<=.18?"ZONAL":"MIXED"}\nfunction __wlfSetTac(e,a,n){const s=__wlfSetScheme(e,a,n);\nreturn{setPieces:{cornerAgainst:s==="MAN"?"man":s==="ZONAL"?"zonal":"mixed"},detail:{setMarking:s},detailOn:!0}}\nfunction __wlfSetQuick(z,diff){return z===1?.03+.35*diff:z===10?-.02-.30*diff:0}\nfunction __wlfSpScout(e,r,t,c,d,g,their,our){\nif(c<1)return void 0;\nconst out={tier:c},scheme=!d?g?.detail?.setMarking:void 0;\nif(scheme){out.scheme=scheme;out.cornerAgainst=g.setPieces?.cornerAgainst;out.zonalCount={MAN:1,MIXED:3,ZONAL:10}[scheme]??3}\nif(d)out.humanRival=!0;\ntry{const ss=r.seasonStats,sum=list=>{let told=0,cg=0,cs=0,cx=0,fg=0,fs=0,fx=0,dg=0;\nfor(const raw of list){const st=C_a(raw);if(!st)continue;told+=st.toldMatches||0;const o=st.originsAgainst||{};\ncs+=o.corner?.[0]||0;cx+=o.corner?.[1]||0;cg+=o.corner?.[2]||0;fs+=o.free_kick?.[0]||0;fx+=o.free_kick?.[1]||0;fg+=o.free_kick?.[2]||0;dg+=o.direct?.[2]||0}\nreturn told>0?{matches:told,cornerGoals:cg,cornerShots:cs,cornerXg:Math.round(cx*10)/10,freeKickGoals:fg,freeKickShots:fs,freeKickXg:Math.round(fx*10)/10,directGoals:dg,totalGoals:cg+fg}:void 0};\nif(ss)out.history=(t&&ss[t]?sum([ss[t]]):void 0)??sum(Object.values(ss))}catch{}\nconst line=(their||[]).filter(p=>p&&p.position!=="GK");\nif(c>=2){\nconst block=line.filter(p=>p.position==="DF"||pn(p)==="DM"),bp=block.length?block:line;\nconst mean=(arr,f)=>arr.length?arr.reduce((s,p)=>s+f(p),0)/arr.length:0;\nconst ourTop=[...(our||[]).filter(p=>p&&p.position!=="GK")].sort((x,y)=>Wd(y).aerial-Wd(x).aerial).slice(0,5);\nout.block={count:bp.length,heightCm:Math.round(mean(bp,p=>p.heightCm??181)),aerial:Math.round(mean(bp,p=>aN(Wd(p).aerial))),\nourTopCount:ourTop.length,ourTopHeightCm:Math.round(mean(ourTop,p=>p.heightCm??181)),ourTopAerial:Math.round(mean(ourTop,p=>aN(Wd(p).aerial)))};\nout.markers=[...line].sort((x,y)=>(Wd(y).aerial+Wd(y).marking)-(Wd(x).aerial+Wd(x).marking)).slice(0,3)\n.map(p=>({id:p.id,name:p.name,heightCm:p.heightCm??181,aerial:aN(Wd(p).aerial),marking:aN(Wd(p).marking)}));\nconst gk=(their||[]).find(p=>p&&p.position==="GK");\nif(gk){const w=Wd(gk);out.keeper={id:gk.id,name:gk.name,heightCm:gk.heightCm??188,dominance:aN(((w.aerial??0)+(w.gkPositioning??w.aerial??0))/2),aerial:aN(w.aerial??0),positioning:aN(w.gkPositioning??w.aerial??0)}}}\nif(c>=3&&scheme){\nconst fw=line.filter(p=>p.position==="FW");\nconst outlet=fw.length?[...fw].sort((x,y)=>Wd(y).pace-Wd(x).pace)[0]:void 0;\nconst defs=line.filter(p=>p!==outlet).sort((x,y)=>(Wd(y).aerial+Wd(y).marking)-(Wd(x).aerial+Wd(x).marking));\nconst zc=Math.min(out.zonalCount??3,defs.length),zonals=defs.slice(0,zc),markers=defs.slice(zc);\nconst takerId=e.tactics?.cornerTakerId;\nconst atks=[...(our||[]).filter(p=>p&&p.position!=="GK"&&p.id!==takerId)].sort((x,y)=>Wd(y).aerial-Wd(x).aerial);\nconst brief=p=>({id:p.id,name:p.name,heightCm:p.heightCm??181,aerial:aN(Wd(p).aerial),marking:aN(Wd(p).marking)});\nconst pairs=[];for(let i=0;i<Math.min(markers.length,atks.length);i++){\nconst o=brief(atks[i]),mk=brief(markers[i]);\npairs.push({our:o,marker:mk,delta:o.aerial-Math.round((mk.aerial+mk.marking)/2)})}\nconst weak=pairs.length?[...pairs].sort((x,y)=>y.delta-x.delta)[0]:void 0;\nconst weakZonal=zonals.length?brief([...zonals].sort((x,y)=>(Wd(x).aerial+Wd(x).marking)-(Wd(y).aerial+Wd(y).marking))[0]):void 0;\nout.projection={...outlet?{outlet:{id:outlet.id,name:outlet.name}}:{},zonals:zonals.map(brief),pairs,...weak?{weakLink:weak}:{}};\nlet rec="";\nif(scheme==="MAN"&&weak)rec=`Atacar ${yr(weak.our.name)} contra ${yr(weak.marker.name)} (vantagem aérea ${weak.delta>0?"+":""}${weak.delta}): corridas cruzadas e bloqueios deslocam marcadores homem a homem; isca alta arrasta o melhor marcador para fora do miolo; sobra na entrada da área para a segunda bola.`;\nelse if(scheme==="ZONAL")rec=`Sobrecarregar uma zona (dois atacantes no segundo pau) e bloquear o zonal da pequena área${zonals[0]?` (${yr(zonals[0].name)})`:""}; atacar a zona de ${weakZonal?yr(weakZonal.name):"quem estiver mais fraco no alto"}; isca curta para tirar um zonal da linha; sobra na entrada da área.`;\nelse rec=`Os 3 zonais protegem a pequena área: bloquear os marcadores dos nossos melhores cabeceadores, atacar o segundo pau e a entrada da área (fora das zonas)${weak?`, isca arrastando ${yr(weak.marker.name)} para longe do miolo e atacar ${yr(weak.our.name)} contra ele (vantagem aérea ${weak.delta>0?"+":""}${weak.delta})`:""}; sobra para a segunda bola.`;\nconst hist=out.history;\nif(hist&&hist.matches>=5&&hist.totalGoals>=2)rec+=` Sofreu ${hist.totalGoals} gols de bola parada em ${hist.matches} jogos: insistir na bola parada ${hist.cornerGoals>=hist.freeKickGoals?"de escanteio":"de falta lateral"}.`;\nelse if(hist&&hist.matches>=8&&hist.totalGoals===0)rec+=` Não sofreu gol de bola parada em ${hist.matches} jogos: variar com escanteio curto e bola na entrada da área em vez de cruzar direto no bloco.`;\nif(out.keeper&&out.keeper.dominance>=75)rec+=` Goleiro domina a área (aéreo+posicionamento ${out.keeper.dominance}): evitar bola na pequena área, atacar o segundo pau.`;\nelse if(out.keeper&&out.keeper.dominance<=55)rec+=` Goleiro pouco dominante na área (aéreo+posicionamento ${out.keeper.dominance}): escanteio fechado sobre ele pode render.`;\nout.recommendation=rec}\nreturn out}\nfunction kf(e,a,t=e.leagueId,o){', 1], [['captainId:b.lineup[1]||b.lineup[0],...sD(v,A)}'], 'captainId:b.lineup[1]||b.lineup[0],...sD(v,A),...__wlfSetTac(e,v,n)}', 1], [['Ue=(ye,ze,Je)=>Math.exp(Kt.setPieceAir*(ee[ye.side].air-ee[ze.side].backAir)+(Je?Kt.deliverySkill*(Tge(Je)-Kt.deliveryRef):0))'], 'Ue=(ye,ze,Je)=>Math.exp(Kt.setPieceAir*(ee[ye.side].air-ee[ze.side].backAir)+(Je?Kt.deliverySkill*(Tge(Je)-Kt.deliveryRef):0)+__wlfSetQuick(ze.knobs?.setZonal,ee[ye.side].air-ee[ze.side].backAir))', 1], [['if(c<1)return oe;'], 'c>=1&&(oe.setPiecesScout=__wlfSpScout(e,r,t,c,d,g,_,A));if(c<1)return oe;', 1], [['setPieces:v,cues:k}=e'], 'setPieces:v,cues:k,setPiecesScout:__sp}=e', 1], [['l>=3&&v?m.jsxs("section",{className:"wlf-oa__card","aria-label":w("oa.sec.setPieces")'], 'l>=1&&(__sp||v)?m.jsxs("section",{className:"wlf-oa__card","aria-label":"Bola parada — como eles defendem"', 1], [['m.jsx("span",{children:w("oa.sec.setPieces")})]}),v.cardRiskCount>0'], 'm.jsx("span",{children:"Bola parada — como eles defendem"})]}),__sp?.scheme&&m.jsx(wt,{tone:"neutral",children:__sp.scheme==="MAN"?"Homem a homem":__sp.scheme==="ZONAL"?"Zonal":"Híbrido"}),v?.cardRiskCount>0', 1], [['m.jsxs("div",{className:"wlf-oa__spgrid",children:[m.jsxs("div",{className:"wlf-oa__tacitem",children:[m.jsx("span",{className:"wlf-oa__mlabel",children:w("oa.aerialDuel")}),m.jsxs("span",{className:"wlf-oa__tacval",children:[v.ourAerial," vs ",v.theirAerial]})]}),m.jsxs("div",{className:"wlf-oa__tacitem",children:[m.jsx("span",{className:"wlf-oa__mlabel",children:w("oa.avgHeight")}),m.jsxs("span",{className:"wlf-oa__tacval",children:[v.ourHeightCm," vs ",v.theirHeightCm," cm"]})]}),v.tallestThreat&&'], 'm.jsxs("div",{className:"wlf-oa__spgrid",children:[__sp?.scheme&&m.jsxs("div",{className:"wlf-oa__tacitem",children:[m.jsx("span",{className:"wlf-oa__mlabel",children:"Como defendem escanteio"}),m.jsx("span",{className:"wlf-oa__tacval",children:__sp.scheme==="MAN"?"Homem a homem (1 em zona, resto acompanha)":__sp.scheme==="ZONAL"?"Zonal (todos em zona)":"Híbrido (3 em zona, resto homem a homem)"})]}),__sp?.humanRival&&m.jsxs("div",{className:"wlf-oa__tacitem",children:[m.jsx("span",{className:"wlf-oa__mlabel",children:"Como defendem escanteio"}),m.jsx("span",{className:"wlf-oa__tacval",children:"Esquema não observado (adversário humano)"})]}),__sp?.history&&m.jsxs("div",{className:"wlf-oa__tacitem",children:[m.jsx("span",{className:"wlf-oa__mlabel",children:"Gols de bola parada sofridos na temporada"}),m.jsx("span",{className:"wlf-oa__tacval",children:`${__sp.history.totalGoals} em ${__sp.history.matches} jogos (${__sp.history.cornerGoals} esc., ${__sp.history.freeKickGoals} falta${__sp.history.directGoals?`, ${__sp.history.directGoals} direta`:""})`})]}),__sp?.block&&m.jsxs("div",{className:"wlf-oa__tacitem",children:[m.jsx("span",{className:"wlf-oa__mlabel",children:"Bloco deles (defesa)"}),m.jsx("span",{className:"wlf-oa__tacval",children:`${__sp.block.heightCm} cm · aéreo ${__sp.block.aerial}`})]}),__sp?.block&&m.jsxs("div",{className:"wlf-oa__tacitem",children:[m.jsx("span",{className:"wlf-oa__mlabel",children:`Nossos ${__sp.block.ourTopCount} melhores no alto`}),m.jsx("span",{className:"wlf-oa__tacval",children:`${__sp.block.ourTopHeightCm} cm · aéreo ${__sp.block.ourTopAerial}`})]}),__sp?.keeper&&m.jsxs("div",{className:"wlf-oa__tacitem",children:[m.jsx("span",{className:"wlf-oa__mlabel",children:"Goleiro deles"}),m.jsx("span",{className:"wlf-oa__tacval",children:`${yr(__sp.keeper.name)} · ${__sp.keeper.heightCm} cm · domínio da área ${__sp.keeper.dominance}`})]}),v&&m.jsxs("div",{className:"wlf-oa__tacitem",children:[m.jsx("span",{className:"wlf-oa__mlabel",children:w("oa.aerialDuel")}),m.jsxs("span",{className:"wlf-oa__tacval",children:[v.ourAerial," vs ",v.theirAerial]})]}),v&&m.jsxs("div",{className:"wlf-oa__tacitem",children:[m.jsx("span",{className:"wlf-oa__mlabel",children:w("oa.avgHeight")}),m.jsxs("span",{className:"wlf-oa__tacval",children:[v.ourHeightCm," vs ",v.theirHeightCm," cm"]})]}),v?.tallestThreat&&', 1], [['v.cornerTaker&&m.jsxs'], 'v?.cornerTaker&&m.jsxs', 1], [[']})]}):l===2?'], ']}),__sp?.markers?.length>0&&m.jsxs("div",{className:"wlf-oa__submeta",children:[m.jsx("span",{children:`Marcadores mais fortes: ${__sp.markers.map(C=>`${yr(C.name)} (${C.heightCm} cm, aéreo ${C.aerial}, marcação ${C.marking})`).join(" · ")}`})]}),__sp?.projection&&m.jsx("div",{className:"wlf-oa__cue",children:m.jsxs("div",{className:"wlf-oa__cuebody",children:[m.jsx(ha,{name:"link",size:16}),m.jsxs("div",{className:"wlf-oa__cuetext",children:[m.jsx("b",{children:"Quem marca quem (projeção)"}),m.jsx("span",{children:`Projeção pela regra de marcação do motor sobre o XI provável${__sp.projection.outlet?`; ${yr(__sp.projection.outlet.name)} fica na frente para o contra-ataque`:""}. ${__sp.projection.zonals.length?`Em zona: ${__sp.projection.zonals.map(C=>yr(C.name)).join(", ")}. `:""}${__sp.projection.pairs.length?`Homem a homem: ${__sp.projection.pairs.map(C=>`${yr(C.our.name)} × ${yr(C.marker.name)}`).join(" · ")}.`:"Ninguém acompanha homem a homem."}${__sp.projection.weakLink?` Elo fraco projetado: ${yr(__sp.projection.weakLink.our.name)} contra ${yr(__sp.projection.weakLink.marker.name)} (vantagem aérea ${__sp.projection.weakLink.delta>0?"+":""}${__sp.projection.weakLink.delta}).`:""}`})]})]})}),__sp?.recommendation&&m.jsx("div",{className:"wlf-oa__cue is-plus",children:m.jsxs("div",{className:"wlf-oa__cuebody",children:[m.jsx(ha,{name:"flag",size:16}),m.jsxs("div",{className:"wlf-oa__cuetext",children:[m.jsx("b",{children:"Recomendação de bola parada"}),m.jsx("span",{children:__sp.recommendation})]})]})}),l<3&&m.jsxs("div",{className:"wlf-oa__submeta",children:[m.jsx("span",{children:l===1?"Com 2 analistas: bloco, marcadores mais fortes e goleiro. Com 3: quem marca quem (projeção) e recomendação.":"Com 3 analistas: quem marca quem (projeção), elo fraco e recomendação."})]})]}):l===2?', 1]]
MAIN_PATCHES = MAIN_PATCHES + SCOUT_PATCHES

# ---- v25 corrigida (geometria + fisico + rapido + UI) ----
# Spot desenhado pelo usuario e soberano: so timing/ritmo/entrega.
# Entrega floated com funcoes e spot <=9m; paceEarly so sem marcador HxH.
GEOMETRIA_PATCHES = [(['for(const C of["driven","curl","floated"])'], 'for(const C of o.spAim&&!o.spAim.intent&&(n.aim??o.spAim).d<=9?["floated"]:["driven","curl","floated"])', 1), (['n.to&&(i=n.to),n.late&&(s+=n.late);'], 'n.to&&(i=n.to),n.late&&(s+=n.late);const __zonalAtk=n.role==="attack"&&![...(Lg.get(e.other(t.side))??[]).values()].some(E=>E.set&&E.a===r);__zonalAtk&&(s-=.6);', 1), (['c=Ea(r.x,r.y,l.x,l.y)/(.85*r.topSpeed)+.35;'], 'c=(Ea(r.x,r.y,l.x,l.y)/(.85*r.topSpeed)+.35)*(__zonalAtk?1.5:1);', 1), (['return k}const EE='], 'if(k&&o.spAim&&!f&&(n.aim??o.spAim).d<=9){const I=be(g*.145,4.2,7),S=9.81,N=Math.sqrt(2*S*I);k.flight.apex=I;k.time=(N+Math.sqrt(Math.max(0,N*N-2*S*D6)))/S;k.err=.95}return k}const EE=', 1)]
MAIN_PATCHES = MAIN_PATCHES + GEOMETRIA_PATCHES
FISICO_PATCHES_DADOS = [(['Kye={on:!0,heading:1,positioning:1,workRate:1,agility:1,oneOnOnes:1,commandOfArea:1}'], 'Kye={on:!0,heading:1,jumping:1,positioning:1,workRate:1,agility:1,oneOnOnes:1,commandOfArea:1}', 1), (['vha={heading:"aerial",positioning:"marking",workRate:"stamina",agility:"accel",oneOnOnes:"reflexes",commandOfArea:"aerial"}'], 'vha={heading:"aerial",jumping:"aerial",positioning:"marking",workRate:"stamina",agility:"accel",oneOnOnes:"reflexes",commandOfArea:"aerial"}', 1), (['commandOfArea:{GK:[.2649,.4003]}}'], 'commandOfArea:{GK:[.2649,.4003]},jumping:{GK:[0,1],DF:[0,1],MF:[0,1],FW:[0,1]}}', 1), (['get heading(){return this.part("heading",this.a.aerial)}'], 'get heading(){return this.part("heading",this.a.aerial)}get jumping(){return this.part("jumping",this.a.aerial)}', 1)]
FISICO_PATCHES_COMPLETO = [(['headTop(a,t=0){return a.heightCm/100+vm.leap+vm.leapSkill*a.a.aerial+vm.leapRun*be(t/6,0,1)}'], 'headTop(a,t=0){return a.heightCm/100+vm.leap+vm.leapSkill*(a.a.aerial+a.jumping)/2+vm.leapRun*be(t/6,0,1)}', 1), (['I=10.4+a.a.aerial*5.1+a.a.strength*2'], 'I=10.4+(a.a.aerial+a.heading)*2.55+a.a.strength*2', 1)]
FISICO_PATCHES_RAPIDO = [(['const Zqe=e=>[e.finishing*.3+e.dribbling*.2+e.pace*.15+e.passing*.15+e.offBall*.2,e.passing*.35+e.technique*.25+e.vision*.2+e.decisions*.2,e.tackling*.3+e.marking*.3+e.aerial*.15+e.pace*.25,e.crossing*.6+e.pace*.2+e.dribbling*.2,e.tackling*.35+e.marking*.35+e.pace*.3,e.aerial*.6+e.strength*.4,e.aerial*.6+e.strength*.4,e.pace*.7+e.offBall*.3,e.pace*.7+e.marking*.3]'], 'const Zqe=(e,t)=>{const j=e.aerial+.5*(t?.jumping??0);return[e.finishing*.3+e.dribbling*.2+e.pace*.15+e.passing*.15+e.offBall*.2,e.passing*.35+e.technique*.25+e.vision*.2+e.decisions*.2,e.tackling*.3+e.marking*.3+e.aerial*.15+e.pace*.25,e.crossing*.6+e.pace*.2+e.dribbling*.2,e.tackling*.35+e.marking*.35+e.pace*.3,j*.6+e.strength*.4,j*.6+e.strength*.4,e.pace*.7+e.offBall*.3,e.pace*.7+e.marking*.3]}', 1), (['ea=J7e(m0(Ie,{shift:je,profileShift:n(Ie.rating)}).attributes,Ie.morale,Ie.form,Ie.sharp)'], '_m=m0(Ie,{shift:je,profileShift:n(Ie.rating)}),ea=J7e(_m.attributes,Ie.morale,Ie.form,Ie.sharp)', 1), (['parts:Zqe(za.a),side:ze'], 'parts:Zqe(za.a,_m.parts),hj:_m.parts??{},side:ze', 1), (['ze.parts=Zqe(ze.a),ye.qVer++'], 'ze.parts=Zqe(ze.a,ze.hj),ye.qVer++', 1), (['Ze[Mn]*(.3+fo.a.aerial)'], 'Ze[Mn]*(.3+fo.a.aerial+.5*(fo.hj?.jumping??0))', 1), (['Aa[Mn]*(.3+fo.a.aerial)'], 'Aa[Mn]*(.3+fo.a.aerial+.5*(fo.hj?.jumping??0))', 1), (['ja[Mn]*(.35+fo.a.aerial)'], 'ja[Mn]*(.35+fo.a.aerial+.5*(fo.hj?.jumping??0))', 1), (['za=Na==="direct"?nwe(je):Ie?je.a.aerial:ia<=1?je.a.finishing:je.a.longShots'], 'za=Na==="direct"?nwe(je):Ie?je.a.aerial+.5*(je.hj?.heading??0):ia<=1?je.a.finishing:je.a.longShots', 1)]
FISICO_PATCHES = FISICO_PATCHES_DADOS + FISICO_PATCHES_COMPLETO + FISICO_PATCHES_RAPIDO
MAIN_PATCHES = MAIN_PATCHES + FISICO_PATCHES
BOLAPARADA_RAPIDO_RECAL_PATCHES = [(['gain+=known*(.03*(roles.includes("attack")?1:0)+Math.min(2,roles.filter(r=>r==="block").length)*(.035*hxh+.015*(1-hxh))+(roles.includes("decoy")?.055*hxh+.005*(1-hxh):0))'], 'gain+=known*(()=>{const am=Object.values(p.men).find(m=>m?.role==="attack"),sd=am?(am.to?.d??am.d??9.5):9.5,zs=sd<=9?1:sd<=11?.3:0,im=am?.intent==="flick"?.004:am?.intent==="mixed"?.006:0;return zs*(im+.01*(roles.includes("attack")?1:0)+Math.min(2,roles.filter(r=>r==="block").length)*(.02*hxh+.008*(1-hxh))+(roles.includes("decoy")?.03*hxh+.003*(1-hxh):0))})()', 1), (['return 1+Math.min(typeof __wlfSetQuick==="function"&&hxh>=.99?.09:.12,gain/plans.length)'], 'return 1+Math.min(typeof __wlfSetQuick==="function"&&hxh>=.99?.06:.07,gain/plans.length)', 1)]
MAIN_PATCHES = MAIN_PATCHES + BOLAPARADA_RAPIDO_RECAL_PATCHES
INTENCAO_PATCHES = [(['if(this.offsideAtTouch(a))return;const s=this.goalX(a.side),'], 'if(this.offsideAtTouch(a))return;if(__wlfSP.intentHeader(this,a))return;const s=this.goalX(a.side),', 1), (['u=a.ours.map(()=>null);'], 'u=a.ours.map(()=>null);if(t&&(e.intent==="flick"||e.intent==="mixed")){const ai=d.findIndex(m=>m.role==="attack");ai>0&&(d[ai].intent=e.intent,e.intentTo>0&&e.intentTo!==ai&&(d[ai].intentTo=e.intentTo))}', 1), (['r.men.forEach((c,d)=>{a[d]&&(i[a[d]]=c)})'], 'r.men.forEach((c,d)=>{a[d]&&(i[a[d]]=c.intentTo!==void 0&&a[c.intentTo]?{...c,intentTo:a[c.intentTo]}:c)})', 1), (['x=xe=>({situation:xe.situation,board:SS(xe.board),...xe.roles?{roles:[...xe.roles]}:{},...xe.customKicker?{customKicker:!0}:{}})'], 'x=xe=>({situation:xe.situation,board:SS(xe.board),...xe.roles?{roles:[...xe.roles]}:{},...xe.intent?{intent:xe.intent,intentTo:xe.intentTo}:{},...xe.customKicker?{customKicker:!0}:{}})', 1), (['const We={...A,situation:xe.situation,board:SS(xe.board),roles:xe.roles?[...xe.roles]:void 0};'], 'const We={...A,situation:xe.situation,board:SS(xe.board),roles:xe.roles?[...xe.roles]:void 0,intent:xe.intent,intentTo:xe.intentTo};', 1), (['board:SS(T(A)),...A.roles?{roles:[...A.roles]}:{},...A.customKicker?{customKicker:!0}:{}};a([...e,xe])'], 'board:SS(T(A)),...A.roles?{roles:[...A.roles]}:{},...A.intent?{intent:A.intent,intentTo:A.intentTo}:{},...A.customKicker?{customKicker:!0}:{}};a([...e,xe])', 1), (['Q=A&&X?Yre({situation:A.situation,board:X,roles:A.roles}):null'], 'Q=A&&X?Yre({situation:A.situation,board:X,roles:A.roles,intent:A.intent,intentTo:A.intentTo}):null', 1), (['m.jsx(Pl,{className:"wlf-draw__grid",children:m.jsx(vi,{selected:!!X.theirs'], 't5(A.situation)&&A.roles?.includes("attack")&&m.jsxs(m.Fragment,{children:[m.jsx("span",{className:"wlf-ti__name",title:w("splan.intent.tip"),children:w("splan.intent")}),m.jsx(Pl,{label:w("splan.intent"),className:"wlf-draw__grid",children:["direct","flick","mixed"].map(xe=>m.jsx(vi,{selected:(A.intent??"direct")===xe,title:w("splan.intent.tip"),onClick:()=>N({...A,intent:xe==="direct"?void 0:xe}),children:w(`splan.intent.${xe}`)},xe))}),(A.intent==="flick"||A.intent==="mixed")&&m.jsxs(m.Fragment,{children:[m.jsx("span",{className:"wlf-ti__name",children:w("splan.intent.to")}),m.jsx(_n,{label:w("splan.intent.to"),value:A.intentTo?String(A.intentTo):"",options:[{id:"",label:w("rolepick.auto")},...t.slice(1).map((xe,We)=>({id:String(We+1),label:le(We+1)})).filter(xe=>A.roles?.[Number(xe.id)]!=="attack")],onChange:xe=>N({...A,intentTo:xe?Number(xe):void 0})})]})]}),m.jsx(Pl,{className:"wlf-draw__grid",children:m.jsx(vi,{selected:!!X.theirs', 1)]
MAIN_PATCHES = MAIN_PATCHES + INTENCAO_PATCHES

# ---- v26 familiaridade/adaptacao (dinamicas + bola parada) ----
# Camadas revertiveis: remover a soma FAM_PATCHES volta a v25.
# Peca nova nasce 30 e aprende pela curva (T90 por complexidade);
# legado sem chave D: le fam=1 e semeia 100 no fechamento semanal.
FAM_PATCHES_HELPER = [(['function hb(e,a=!1){const __d=dynSanitize(e?.dynamics)'], '// WLF familiaridade/adaptacao (v26): peca nova aprende; legado nao pune.\n// Reusa team.familiarity: D:<JSON da dinamica sem fam> e P:<id do plano>.\n// F 0-100 guardado; exposicao E derivada pela curva do desenho\n// (F=100*(1-exp(-ln10*(E/T90)^1.5)), T90=clamp(.7+.8*CP,1,13)).\n// Dose de referencia = treino focado padrao (.70) + jogo (.30) = 1/semana:\n// dinamica: 4 sessoes taticas (BALANCED 1 jogo) = .70; BP: 1 sessao\n// setPlay (BALANCED) = .70. Mais sessoes: sqrt, teto 1.15; varias pecas\n// dividem o treino por sqrt(n). Comissao crew (ANALYSIS p/ dinamica,\n// SET_PIECES p/ BP) normalizada p/ ~.8 fraca/1 media/1.24 forte;\n// inteligencia = media decisions/offBall do XI (donos/envolvidos peso 2).\n// Sem peca nova, nenhum caminho muda: fam=1 => fator liquido 1 exato.\n// Hold (segura atras) NAO escala: segurar posicao nao exige entrosamento.\nconst famClamp = (v, a, b) => Math.max(a, Math.min(b, Number.isFinite(v) ? v : a));\nconst famT90 = cp => famClamp(.7 + .8 * cp, 1, 13);\nconst famFromE = (E, cp) => 100 * (1 - Math.exp(-Math.log(10) * Math.pow(Math.max(0, E) / famT90(cp), 1.5)));\nconst famEForF = (F, cp) => famT90(cp) * Math.pow(-Math.log(1 - famClamp(F, 0, 99.9) / 100) / Math.log(10), 2 / 3);\nfunction famNet(fam, cp, kind) {\n  const F = famClamp(fam ?? 1, 0, 1);\n  if (F >= .999) return 1;\n  const q0 = kind === "bp" ? famClamp(.72 - .025 * cp, .48, .70)\n    : famClamp(.60 - .012 * cp, .38, .60);\n  const c = kind === "bp" ? Math.min(.16, .06 + .01 * cp)\n    : Math.min(.25, .10 + .01 * cp);\n  return famClamp(q0 + (1 - q0) * Math.pow(F, 1.15) - c * (1 - F) * (1 - F), 0, 1);\n}\nfunction famCpDyn(p) {\n  if (!p) return .6;\n  let cp = p.kind === "triangle" ? 2.15\n    : p.kind === "wingMid" ? 1.2\n    : p.kind === "nine" ? (p.mode === "wide" ? 1.7 : 1.2)\n    : p.mode === "inverted" ? 1.1 : .6;\n  if (p.phase === "both") cp += .9;\n  if (p.owners && Object.keys(p.owners).length) cp += .6;\n  return Math.round(cp * 100) / 100;\n}\nfunction famCpBp(plan) {\n  const roles = Array.isArray(plan?.roles) ? plan.roles : [];\n  const n = r => roles.filter(x => x === r).length;\n  const off = plan?.situation === "cornerFor" || plan?.situation === "freeKickFor"\n    || roles.some(r => ["attack", "block", "decoy", "edge", "rest"].includes(r));\n  let cp;\n  if (!off) {\n    cp = .4 + .3 * n("man") + .1 * Math.max(0, n("zone") + n("post") - 3)\n      + .3 * n("counter");\n  } else {\n    cp = .4 + .1 * Math.max(0, n("attack") - 2)\n      + (n("block") ? .9 + .6 * (n("block") - 1) : 0)\n      + (n("decoy") ? .7 + .4 * (n("decoy") - 1) : 0)\n      + (n("edge") ? .5 : 0) + (n("rest") ? .3 : 0)\n      + (plan?.intent === "flick" ? 1.5 : plan?.intent === "mixed" ? 2.1 : 0)\n      + (plan?.intentTo ? .8 : 0)\n      + (plan?.customKicker ? .4 : 0);\n    const ai = roles.indexOf("attack");\n    let d = null;\n    try {\n      const man = ai > 0 ? plan?.board?.ours?.[ai] : null;\n      if (man && typeof zh === "number" && typeof Jle === "number")\n        d = man.y / zh * Jle;\n    } catch {}\n    if (plan?.intent && d !== null && d <= 7.5) cp += .6;\n    else if (d !== null && d <= 7.5) cp += .3;\n    if ((n("block") && n("decoy") && n("attack"))\n      || (plan?.intent && plan?.intentTo)) cp += .5;\n  }\n  return Math.round(cp * 100) / 100;\n}\nfunction famStrip(p) {\n  const list = dynSanitize([p]);\n  if (!list) return null;\n  const { fam, ...rest } = list[0];\n  return rest;\n}\nconst famDynKey = p => "D:" + JSON.stringify(famStrip(p));\nfunction famDynValue(familiarity, p) {\n  const v = familiarity?.[famDynKey(p)];\n  return typeof v === "number" && Number.isFinite(v)\n    ? famClamp(v, 0, 100) / 100 : 1;\n}\nfunction famAnnotate(familiarity, dynamics) {\n  const list = dynSanitize(dynamics);\n  return list ? list.map(p => ({ ...famStrip(p),\n    fam: famDynValue(familiarity, p) })) : undefined;\n}\nconst famCrew = crew => {\n  const c = Number.isFinite(crew) ? crew : 1;\n  return c <= 1 ? famClamp(.8 + .2 * (c - .82) / .18, .8, 1)\n    : famClamp(1 + .24 * (c - 1) / .42, 1, 1.24);\n};\nfunction famDose(kind, sessions, nPieces, played) {\n  const ref = kind === "bp" ? 1 : 4;\n  const train = Math.min(1.15, .7 * Math.sqrt(\n    famClamp((sessions ?? 0) / ref, 0, 2.7)))\n    / Math.sqrt(Math.max(1, nPieces || 1));\n  const game = played > 0 ? .3 + .15 * Math.min(1, played - 1) : 0;\n  return train + game;\n}\n// Peca nasce a 30 (E=0.288*T90); taxa escalada p/ 30->90 levar T90\n// semanas na referencia, como na tabela do desenho.\nconst FAM_RATE_SCALE = 1 - Math.pow(-Math.log(.7) / Math.log(10), 2 / 3);\nconst famRateFromDose = (dose, crew, intel) => dose * FAM_RATE_SCALE\n  * famClamp(famCrew(crew) * (intel ?? 1), .75, 1.45);\nconst famRate = (kind, sessions, nPieces, crew, intel, played = 1) =>\n  famRateFromDose(famDose(kind, sessions, nPieces, played), crew, intel);\nfunction famWeeksLeft(F, cp, rate) {\n  if (F >= 90) return 0;\n  if (!(rate > 0)) return Infinity;\n  return Math.max(0, (famT90(cp) - famEForF(F, cp)) / rate);\n}\nfunction famIntelFor(state, teamId, tactics, involvedIds) {\n  try {\n    const squad = state?.playersMap?.[teamId] ?? [];\n    const byId = new Map(squad.map(p => [p.id, p]));\n    const lineup = (tactics?.lineup ?? []).filter(Boolean);\n    const ids = lineup.length ? lineup : squad.slice(0, 11).map(p => p.id);\n    let sum = 0, w = 0;\n    const add = (id, weight) => {\n      const p = byId.get(id);\n      if (!p) return;\n      const a = Wd(p);\n      const v = ((a.decisions ?? .62) + (a.offBall ?? .62)) / 2;\n      if (Number.isFinite(v)) { sum += v * weight; w += weight; }\n    };\n    ids.forEach(id => add(id, 1));\n    (involvedIds ?? []).forEach(id => id && add(id, 2));\n    if (w) return famClamp(1 + (sum / w - .62) * .9, .88, 1.13);\n    const settled = ids.map(id => byId.get(id)?.settled ?? 100);\n    if (settled.length)\n      return famClamp(1 + (settled.reduce((a, b) => a + b, 0)\n        / settled.length / 100 - .85) * .5, .88, 1.13);\n  } catch {}\n  return 1;\n}\nfunction famSessionsFor(state, team) {\n  const t = team?.training;\n  const defaults = { BALANCED: [4, 1], TACTICAL: [9, 4],\n    LOADING: [0, 0], RECOVERY: [0, 0] };\n  try {\n    if (t?.from && t?.template && typeof wg === "function") {\n      const end = Fe(t.from, 7), dates = new Set();\n      const scan = list => { for (const f of list ?? [])\n        if (f?.date >= t.from && f.date < end\n          && (f.homeTeamId === team.id || f.awayTeamId === team.id))\n          dates.add(f.date); };\n      scan(state.fixtures); scan(state.friendlies);\n      for (const c of state.cups ?? []) scan(c.fixtures);\n      const k = wg(e6(t.from), t.template, d => dates.has(d), t.days);\n      return [k.tactic ?? 0, k.setPlay ?? 0];\n    }\n  } catch {}\n  return defaults[t?.template] ?? defaults.BALANCED;\n}\nfunction famInfoFor(state, teamId) {\n  const team = state?.teams?.find(t => t.id === teamId);\n  if (!team) return null;\n  const tactics = state.tactics ?? {};\n  let crew = { sets: 1, shape: 1 };\n  try { crew = D$e(XO(state, teamId)); } catch {}\n  const [tacticSessions, setSessions] = famSessionsFor(state, team);\n  return { fam: team.familiarity ?? {}, crew,\n    tacticSessions, setSessions,\n    intel: famIntelFor(state, teamId, tactics),\n    nDyn: (dynSanitize(tactics.dynamics) ?? []).length,\n    nBp: (tactics.setPlans ?? []).length };\n}\nfunction famRateFromInfo(info, kind, nPieces) {\n  if (!info) return 1;\n  return famRate(kind,\n    kind === "bp" ? info.setSessions : info.tacticSessions,\n    Math.max(1, nPieces || 1),\n    kind === "bp" ? info.crew?.sets : info.crew?.shape,\n    info.intel, 1);\n}\nconst famFmtWeeks = v => !Number.isFinite(v) ? "sem treino focado"\n  : v <= 0 ? "pronto"\n  : `~${v.toFixed(1).replace(".", ",")} semanas`;\nfunction famBlock(F, cp, rate) {\n  const pct = Math.round(famClamp(F, 0, 100));\n  const left = famWeeksLeft(F, cp, rate);\n  return m.jsxs("div", { style: { display: "flex", flexDirection: "column",\n      gap: 2, fontSize: 12, lineHeight: 1.35 },\n    children: [\n      m.jsxs("div", { style: { display: "flex", gap: 6, alignItems: "center" },\n        children: [\n          m.jsx("span", { children: `Entrosamento ${pct}%` }),\n          m.jsx("span", { style: { flex: 1, height: 6, borderRadius: 3,\n              background: "var(--line, #444)", overflow: "hidden" },\n            children: m.jsx("span", { style: { display: "block", height: "100%",\n              width: `${pct}%`,\n              background: "var(--foot, #46ce8c)" } }) })] }),\n      m.jsx("span", { className: "c-muted", children:\n        `Adaptação média: ${famFmtWeeks(famT90(cp))} · faltam `\n        + `${left <= 0 ? "0 (pronto)" : famFmtWeeks(left)} no ritmo atual` })] });\n}\nfunction famDynDisplayF(piece, info, original) {\n  const key = famDynKey(piece);\n  const v = info?.fam?.[key];\n  if (typeof v === "number") return v;\n  const orig = dynSanitize(original) ?? [];\n  if (orig.some(p => famDynKey(p) === key)) return 100;\n  const mirror = orig.find(p => p.kind === piece.kind\n    && (p.mode ?? "") === (piece.mode ?? "") && p.side && piece.side\n    && p.side !== piece.side);\n  if (mirror) {\n    const mf = info?.fam?.[famDynKey(mirror)] ?? 100;\n    return Math.max(30, Math.min(35, .35 * mf));\n  }\n  return 30;\n}\nconst famDynBlock = (piece, info, original, nPieces) => famBlock(\n  famDynDisplayF(piece, info, original), famCpDyn(piece),\n  famRateFromInfo(info, "dyn", nPieces));\nconst famBpBlock = (plan, info, nPlans) => famBlock(\n  typeof info?.fam?.[`P:${plan?.id}`] === "number"\n    ? info.fam[`P:${plan.id}`] : 30,\n  famCpBp(plan), famRateFromInfo(info, "bp", nPlans));\nfunction famSeedLegacy(familiarity, tactics) {\n  const list = dynSanitize(tactics?.dynamics) ?? [];\n  if (!list.length) return familiarity;\n  let out = familiarity;\n  for (const p of list) {\n    const key = famDynKey(p);\n    if (typeof out?.[key] !== "number") {\n      if (out === familiarity) out = { ...(familiarity ?? {}) };\n      out[key] = 100;\n    }\n  }\n  return out;\n}\nfunction famWeeklyGains(o) {\n  const gains = new Map();\n  const tactics = o.tactics ?? {};\n  const dyn = dynSanitize(tactics.dynamics) ?? [];\n  const plans = tactics.setPlans ?? [];\n  const played = o.played ?? [];\n  const playedDyn = new Set(), playedPlans = new Set();\n  let legacyPlayed = false;\n  for (const entry of played) {\n    if (Array.isArray(entry?.dyn) || Array.isArray(entry?.plans)) {\n      (entry.dyn ?? []).forEach(k => playedDyn.add(k));\n      (entry.plans ?? []).forEach(k => playedPlans.add(k));\n    } else legacyPlayed = true;\n  }\n  if (legacyPlayed && played.length) {\n    dyn.forEach(p => playedDyn.add(famDynKey(p)));\n    plans.forEach(p => playedPlans.add(`P:${p.id}`));\n  }\n  const workedDyn = new Set(o.worked?.dynamics ?? []);\n  const workedSets = new Set(o.worked?.sets ?? []);\n  const nDyn = Math.max(1, dyn.length);\n  const nBp = Math.max(1, plans.length);\n  for (const p of dyn) {\n    const key = famDynKey(p);\n    const trained = workedDyn.has(key), inGame = playedDyn.has(key);\n    if (!trained && !inGame) continue;\n    const dose = famDose("dyn", trained ? o.tactic : 0, nDyn,\n      inGame ? Math.max(1, played.length) : 0);\n    if (!(dose > 0)) continue;\n    const involved = p.owners ? Object.values(p.owners) : [];\n    const intel = o.intelFor ? o.intelFor(involved) : (o.intel ?? 1);\n    const rate = famRateFromDose(dose, o.crew?.shape, intel);\n    const F = typeof o.familiarity?.[key] === "number"\n      ? o.familiarity[key] : 100;\n    const cp = famCpDyn(p);\n    const next = famFromE(famEForF(F, cp) + rate, cp);\n    if (next > F) gains.set(key, next - F);\n    else gains.set(key, 0);\n  }\n  for (const plan of plans) {\n    const key = `P:${plan.id}`;\n    const trained = workedSets.has(key), inGame = playedPlans.has(key);\n    if (!trained && !inGame) continue;\n    const dose = famDose("bp", trained ? o.setPlay : 0, nBp,\n      inGame ? Math.max(1, played.length) : 0);\n    if (!(dose > 0)) continue;\n    const lineup = tactics.lineup ?? [];\n    const involved = (plan.roles ?? []).map((r, i) =>\n      ["attack", "block", "decoy"].includes(r) ? lineup[i] : null)\n      .filter(Boolean);\n    if (plan.intentTo) involved.push(lineup[plan.intentTo]);\n    const intel = o.intelFor ? o.intelFor(involved) : (o.intel ?? 1);\n    const rate = famRateFromDose(dose, o.crew?.sets, intel);\n    const F = typeof o.familiarity?.[key] === "number"\n      ? o.familiarity[key] : 30;\n    const cp = famCpBp(plan);\n    const next = famFromE(famEForF(F, cp) + rate, cp);\n    gains.set(key, Math.max(0, next - F));\n  }\n  return gains;\n}\nfunction famDrawingsChanged(state, oldT, newT) {\n  const team = state?.teams?.find(t => t.id === state.userTeamId);\n  if (!team) return;\n  const keysOf = t => new Set([\n    ...(t?.setPlans ?? []).map(p => `P:${p.id}`),\n    ...(t?.momentPlans ?? []).map(p => `M:${p.id}`),\n    ...(dynSanitize(t?.dynamics) ?? []).map(famDynKey)]);\n  const before = keysOf(oldT), after = keysOf(newT);\n  const d = { ...(team.familiarity ?? {}) };\n  let changed = false;\n  for (const key of Object.keys(d))\n    if (/^[PMD]:./.test(key) && (!after.has(key) || !before.has(key))) {\n      delete d[key]; changed = true;\n    }\n  const oldDyn = dynSanitize(oldT?.dynamics) ?? [];\n  const newDyn = dynSanitize(newT?.dynamics) ?? [];\n  const removed = oldDyn.filter(p => !after.has(famDynKey(p)));\n  const oldFamOf = p => {\n    const v = team.familiarity?.[famDynKey(p)];\n    return typeof v === "number" ? v : 100;\n  };\n  for (const p of newDyn) {\n    const key = famDynKey(p);\n    if (before.has(key)) continue;\n    let value = 30;\n    const mirror = removed.find(q => q.kind === p.kind\n      && (q.mode ?? "") === (p.mode ?? "") && q.side && p.side\n      && q.side !== p.side && q.phase === p.phase)\n      ?? oldDyn.find(q => q.kind === p.kind\n        && (q.mode ?? "") === (p.mode ?? "") && q.side && p.side\n        && q.side !== p.side);\n    const edited = removed.find(q => q.kind === p.kind\n      && (q.mode ?? "") === (p.mode ?? "")\n      && (q.side ?? "") === (p.side ?? ""));\n    if (edited) {\n      let retention = 1;\n      const keys = new Set([...Object.keys(edited.owners ?? {}),\n        ...Object.keys(p.owners ?? {})]);\n      for (const k of keys)\n        if ((edited.owners?.[k] ?? "") !== (p.owners?.[k] ?? "")) {\n          const w = p.kind === "triangle" || p.kind === "wingMid" ? .15\n            : p.kind === "fullback" && p.mode === "overlap" ? .22 : .30;\n          retention *= 1 - w;\n        }\n      const cpOld = famCpDyn(edited), cpNew = famCpDyn(p);\n      if (cpNew > cpOld) retention *= Math.sqrt(cpOld / cpNew);\n      value = Math.max(30, oldFamOf(edited) * Math.max(.35, retention));\n    } else if (mirror) {\n      value = Math.max(30, Math.min(35, .35 * oldFamOf(mirror)));\n    }\n    d[key] = Math.round(value * 10) / 10;\n    changed = true;\n  }\n  const oldPlans = new Map((oldT?.setPlans ?? []).map(p => [p.id, p]));\n  const roleW = { attack: .30, block: .25, decoy: .18, edge: .10,\n    rest: .05, man: .15, zone: .06, post: .10, counter: .05 };\n  for (const plan of newT?.setPlans ?? []) {\n    const key = `P:${plan.id}`;\n    const old = oldPlans.get(plan.id);\n    if (!old) {\n      const copy = [...oldPlans.values()].find(q =>\n        JSON.stringify(q.roles ?? []) === JSON.stringify(plan.roles ?? [])\n        && (q.intent ?? "") === (plan.intent ?? "")\n        && (q.intentTo ?? 0) === (plan.intentTo ?? 0));\n      const copyF = copy ? team.familiarity?.[`P:${copy.id}`] : null;\n      d[key] = typeof copyF === "number"\n        ? Math.max(30, Math.min(35, .35 * copyF)) : 30;\n      changed = true;\n      continue;\n    }\n    let retention = 1;\n    const rolesOld = old.roles ?? [], rolesNew = plan.roles ?? [];\n    for (let i = 1; i < 11; i++)\n      if ((rolesOld[i] ?? "") !== (rolesNew[i] ?? ""))\n        retention *= 1 - Math.max(roleW[rolesOld[i]] ?? .06,\n          roleW[rolesNew[i]] ?? .06);\n    if ((old.intent ?? "") !== (plan.intent ?? "")) retention *= .8;\n    if ((old.intentTo ?? 0) !== (plan.intentTo ?? 0)) retention *= .65;\n    if (!!old.customKicker !== !!plan.customKicker) retention *= .8;\n    if (retention < 1) {\n      const F = typeof team.familiarity?.[key] === "number"\n        ? team.familiarity[key] : 30;\n      d[key] = Math.round(Math.max(30,\n        F * Math.max(.35, retention)) * 10) / 10;\n      changed = true;\n    }\n  }\n  if (changed) team.familiarity = d;\n  const training = team.training;\n  if (training?.skip) {\n    const skip = training.skip.filter(k => after.has(k));\n    if (skip.length) training.skip = skip;\n    else delete training.skip;\n  }\n}\n\nfunction hb(e,a=!1){const __d=dynSanitize(e?.dynamics)', 1), (['    const piece = { kind: p.kind, ...(side ? { side } : {}),\n      ...(mode ? { mode } : {}), phase,\n      ...(Object.keys(owners).length ? { owners } : {}) };'], '    const piece = { kind: p.kind, ...(side ? { side } : {}),\n      ...(mode ? { mode } : {}), phase,\n      ...(Object.keys(owners).length ? { owners } : {}),\n      ...(typeof p.fam === "number" && Number.isFinite(p.fam)\n        ? { fam: Math.max(0, Math.min(1, p.fam)) } : {}) };', 1)]
FAM_PATCHES_DADOS = [(['eRe=e=>/^[PM]:./.test(e)'], 'eRe=e=>/^[PMD]:./.test(e)', 1), (['for(const[c,d]of a.drawings??[])eRe(c)&&s(c,d*(c.startsWith("P:")?n:r));'], 'for(const[c,d]of a.drawings??[])eRe(c)&&s(c,d*(c.startsWith("M:")?r:1));', 1), (['static drawingsOf(a){const t=(a?.setPlans??[]).map((n,r)=>({key:$x("set",n.id),kind:"set",id:n.id,n:r+1,...n.name?.trim()?{name:n.name.trim()}:{},situation:n.situation})),o=(a?.momentPlans??[]).map((n,r)=>({key:$x("moment",n.id),kind:"moment",id:n.id,n:r+1,...n.name?.trim()?{name:n.name.trim()}:{},moment:n.moment}));return{sets:t,moments:o}}'], 'static drawingsOf(a){const t=(a?.setPlans??[]).map((n,r)=>({key:$x("set",n.id),kind:"set",id:n.id,n:r+1,...n.name?.trim()?{name:n.name.trim()}:{},situation:n.situation})),o=(a?.momentPlans??[]).map((n,r)=>({key:$x("moment",n.id),kind:"moment",id:n.id,n:r+1,...n.name?.trim()?{name:n.name.trim()}:{},moment:n.moment})),d=(dynSanitize(a?.dynamics)??[]).map((n,r)=>({key:famDynKey(n),kind:"dyn",n:r+1,name:dynLabel(n)}));return{sets:t,moments:o,dynamics:d}}', 1), (['static workedDrawings(a,t){const o=new Set(t?.skip??[]),n=this.drawingsOf(a.tactics);return{sets:n.sets.map(r=>r.key).filter(r=>!o.has(r)),moments:n.moments.map(r=>r.key).filter(r=>!o.has(r))}}'], 'static workedDrawings(a,t){const o=new Set(t?.skip??[]),n=this.drawingsOf(a.tactics);return{sets:n.sets.map(r=>r.key).filter(r=>!o.has(r)),moments:n.moments.map(r=>r.key).filter(r=>!o.has(r)),dynamics:(n.dynamics??[]).map(r=>r.key).filter(r=>!o.has(r))}}', 1), (['![...i.sets,...i.moments].some(l=>l.key===a)'], '![...i.sets,...i.moments,...(i.dynamics??[])].some(l=>l.key===a)', 1), (['static drawingsChanged(a,t){const o=this.state,n=o?Ye(o.teams,o.userTeamId):void 0;if(!n)return;const r=this.drawingsOf(a),i=this.drawingsOf(t),s=new Set([...r.sets,...r.moments].map(d=>d.key)),l=new Set([...i.sets,...i.moments].map(d=>d.key));if(n.familiarity){const d={...n.familiarity};let u=!1;for(const f of Object.keys(d))eRe(f)&&(!l.has(f)||!s.has(f))&&(delete d[f],u=!0);u&&(n.familiarity=d)}const c=n.training;if(c?.skip){const d=c.skip.filter(u=>l.has(u));d.length?c.skip=d:delete c.skip}}'], 'static drawingsChanged(a,t){famDrawingsChanged(this.state,a,t)}', 1), (['static notePlayed(a,t){this.forManagers(o=>{const n=a.id===o.userTeamId?a:t.id===o.userTeamId?t:void 0;if(!n||!o.tactics)return;const r=(n.training??={}).played??=[];r.length<7&&r.push(K9(o.tactics))})}'], 'static notePlayed(a,t){this.forManagers(o=>{const n=a.id===o.userTeamId?a:t.id===o.userTeamId?t:void 0;if(!n||!o.tactics)return;const r=(n.training??={}).played??=[],d=(dynSanitize(o.tactics.dynamics)??[]).map(famDynKey),p=(o.tactics.setPlans??[]).map(x=>`P:${x.id}`);r.length<7&&r.push({...K9(o.tactics),...d.length?{dyn:d}:{},...p.length?{plans:p}:{}})})}', 1), (['const v=e6(c.from),k=wg(v,c.template,u,c.days),A=LVe(this.workedDrawings(r,c),k)'], 'const v=e6(c.from),k=wg(v,c.template,u,c.days),__worked=this.workedDrawings(r,c),__crew=D$e(XO(r,i));b=famSeedLegacy(b,r.tactics);const A=new Map([...LVe({sets:[],moments:__worked.moments},k),...famWeeklyGains({familiarity:b,tactics:r.tactics,worked:__worked,played:c.played,tactic:k.tactic,setPlay:k.setPlay,crew:__crew,intelFor:ids=>famIntelFor(r,i,r.tactics,ids)})])', 1), (['crew:D$e(XO(r,i)),preserve:E'], 'crew:__crew,preserve:E', 1), (['tactics:{...eV(t),...C,..._,...v}'], 'tactics:{...eV(t),...C,..._,...v,...(dynSanitize(t.dynamics)?{dynamics:famAnnotate(e.familiarity,t.dynamics)}:{})}', 1)]
FAM_PATCHES_MOTOR = [(['    const addTurn = (man, t) => {\n      if (!turns.has(man.ref || man.id)) turns.set(man.ref || man.id, []);\n      turns.get(man.ref || man.id).push(t);\n    };'], '    const net = famNet(p.fam ?? 1, famCpDyn(p), "dyn");\n    const addTurn = (man, t) => {\n      if (!turns.has(man.ref || man.id)) turns.set(man.ref || man.id, []);\n      turns.get(man.ref || man.id).push(net >= 1 ? t : { ...t,\n        depth: man.depth + (t.depth - man.depth) * net,\n        width: man.width + (t.width - man.width) * net });\n    };', 1), (['fb.set(o.fb.ref || o.fb.id, { mode: "overlap", phase: p.phase, kind: p.kind });'], 'fb.set(o.fb.ref || o.fb.id, { mode: "overlap", phase: p.phase, kind: p.kind, fam: net });', 1), (['fb.set(o.fb.ref || o.fb.id, { mode: p.mode, phase: p.phase, kind: p.kind });'], 'fb.set(o.fb.ref || o.fb.id, { mode: p.mode, phase: p.phase, kind: p.kind, fam: net });', 1), (['// Substituição: o substituto herda os papéis nomeados do dono que sai.'], 'function dynFbFam(side, player) {\n  if (!side?.knobs?.dyn) return 1;\n  const map = side.__dynFbKnobs === side.knobs\n    && side.__dynFbRev === side.tacticsRev && side.__dynFb\n    ? side.__dynFb : vNe(side).dynFb;\n  return map?.get(player)?.fam ?? 1;\n}\n// Substituição: o substituto herda os papéis nomeados do dono que sai.', 1), (['  let v = 0, committed = 0, holds = 0;\n  for (const p of pieces) {'], '  let v = 0, committed = 0, holds = 0;\n  for (const p of pieces) {\n    const net = p.kind === "fullback" && p.mode === "hold" ? 1\n      : famNet(p.fam ?? 1, famCpDyn(p), "dyn");', 1), (['      if (p.kind === "triangle")\n        v += ze === "cross" ? Q.triangleCross * duel : ze === "play" ? Q.trianglePlay : 0;\n      else if (p.kind === "fullback" && p.mode === "overlap")\n        v += ze === "cross" ? Q.overlapCross * duel : ze === "play" ? Q.overlapPlay : 0;\n      else if (p.kind === "fullback" && p.mode === "inverted")\n        v += ze === "play" ? Q.invertedPlay : ze === "cross" ? Q.invertedCross : 0;\n      else if (p.kind === "fullback" && p.mode === "hold")\n        v += ze === "cross" ? Q.holdCross : 0;\n      else if (p.kind === "wingMid")\n        v += ze === "play" ? Q.wingMidPlay : ze === "cross" ? Q.wingMidCross : 0;\n      else if (p.kind === "nine" && p.mode === "drop")\n        v += ze === "play" ? Q.nineDropPlay : ze === "cross" ? Q.nineDropCross : 0;\n      else if (p.kind === "nine" && p.mode === "wide")\n        v += ze === "cross" ? Q.nineWideCross * duel : ze === "play" ? Q.nineWidePlay : 0;'], '      if (p.kind === "triangle")\n        v += net * (ze === "cross" ? Q.triangleCross * duel : ze === "play" ? Q.trianglePlay : 0);\n      else if (p.kind === "fullback" && p.mode === "overlap")\n        v += net * (ze === "cross" ? Q.overlapCross * duel : ze === "play" ? Q.overlapPlay : 0);\n      else if (p.kind === "fullback" && p.mode === "inverted")\n        v += net * (ze === "play" ? Q.invertedPlay : ze === "cross" ? Q.invertedCross : 0);\n      else if (p.kind === "fullback" && p.mode === "hold")\n        v += ze === "cross" ? Q.holdCross : 0;\n      else if (p.kind === "wingMid")\n        v += net * (ze === "play" ? Q.wingMidPlay : ze === "cross" ? Q.wingMidCross : 0);\n      else if (p.kind === "nine" && p.mode === "drop")\n        v += net * (ze === "play" ? Q.nineDropPlay : ze === "cross" ? Q.nineDropCross : 0);\n      else if (p.kind === "nine" && p.mode === "wide")\n        v += net * (ze === "cross" ? Q.nineWideCross * duel : ze === "play" ? Q.nineWidePlay : 0);', 1), (['    if (p.kind === "triangle" || (p.kind === "fullback" && p.mode === "overlap")) committed++;'], '    if (p.kind === "triangle" || (p.kind === "fullback" && p.mode === "overlap")) committed += net;', 1), (['      if (p.kind === "fullback" && p.mode === "inverted") v += Q.invertedCounter;'], '      if (p.kind === "fullback" && p.mode === "inverted") v += net * Q.invertedCounter;', 1), (['const B=a.roleOf(D)==="overlapping",L=n.rotate==="WING"||dynFbMode(a,D,i)==="overlap"?1.45:1,'], 'const B=a.roleOf(D)==="overlapping",__ovF=dynFbMode(a,D,i)==="overlap"?dynFbFam(a,D):null,L=__ovF!==null?1+.45*__ovF:n.rotate==="WING"?1.45:1,', 1), (['const P=B||n.rotate==="WING"||dynFbMode(a,D,i)==="overlap"?6:5.2;'], 'const P=B||n.rotate==="WING"?6:__ovF!==null?5.2+.8*__ovF:5.2;', 1), (['yYe.set(D,e.t+P+(B?4.5+e.rng.next()*5.5:n.rotate==="WING"||dynFbMode(a,D,i)==="overlap"?5.5+e.rng.next()*6.5:7.5+e.rng.next()*8.5))'], 'yYe.set(D,e.t+P+(B?4.5+e.rng.next()*5.5:__ovF!==null?(7.5-2*__ovF)+e.rng.next()*(8.5-2*__ovF):n.rotate==="WING"?5.5+e.rng.next()*6.5:7.5+e.rng.next()*8.5))', 1), (['if(t!=="tucked"&&t!=="overlapping"&&t!=="inverted"&&dynFbMode(e,a)==="inverted"){const i=r==="WIDE"?17.5:r==="INSIDE"?6.5:se.SIX_WIDTH/2;return{group:"DM",across:n?r==="WIDE"?.2:.35:r==="WIDE"?.8:.65,metres:(n?1:-1)*i}}'], 'if(t!=="tucked"&&t!=="overlapping"&&t!=="inverted"&&dynFbMode(e,a)==="inverted"){const i=r==="WIDE"?17.5:r==="INSIDE"?6.5:se.SIX_WIDTH/2,__tg=n?r==="WIDE"?.2:.35:r==="WIDE"?.8:.65,__net=dynFbFam(e,a);return{group:"DM",across:a.slot.width+(__tg-a.slot.width)*__net,metres:(n?1:-1)*i*__net+(0.5-a.slot.width)*se.WIDTH*(1-__net)}}', 1), (['const __zonalAtk=n.role==="attack"&&![...(Lg.get(e.other(t.side))??[]).values()].some(E=>E.set&&E.a===r);__zonalAtk&&(s-=.6);'], 'const __zonalAtk=n.role==="attack"&&![...(Lg.get(e.other(t.side))??[]).values()].some(E=>E.set&&E.a===r),__known=Math.max(0,Math.min(1,a.drawn?.known??1));__zonalAtk&&(s-=.6*__known);', 1), (['c=(Ea(r.x,r.y,l.x,l.y)/(.85*r.topSpeed)+.35)*(__zonalAtk?1.5:1);'], 'c=(Ea(r.x,r.y,l.x,l.y)/(.85*r.topSpeed)+.35)*(__zonalAtk?1+.5*__known:1);', 1), (['k.err=.95}return k}const EE='], 'k.err=.95+(1-Math.max(0,Math.min(1,o.drawn?.known??1)))*.3}return k}const EE=', 1), (['flick=!!rec&&free>2.2&&(press<1.3||Math.abs(a.y-Ce)>5.5||l>10.5)'], 'flick=!!rec&&free>2.2+(1-i.known)*1.0&&(press<1.3||Math.abs(a.y-Ce)>5.5||l>10.5)', 1), (['ang=Math.atan2(ty-a.y,tx-a.x)+e.rng.gauss()*(.06+(1-a.heading)*.14)'], 'ang=Math.atan2(ty-a.y,tx-a.x)+e.rng.gauss()*(.06+(1-a.heading)*.14+(1-i.known)*.1)', 1)]
FAM_PATCHES_UI = [(['dynamics:dyn,onDynamics:dynSave,dynMen}){const[k,A]=J.useState(null)'], 'dynamics:dyn,onDynamics:dynSave,dynMen,famInfo}){const[k,A]=J.useState(null)', 1), (['dynOpen&&dynSave&&m.jsx(DynEditor,{dynamics:dynList,men:dynMen||[],rotation:F?.rotation,kit:i,onSave:dynSave,onClose:()=>setDynOpen(!1)})'], 'dynOpen&&dynSave&&m.jsx(DynEditor,{dynamics:dynList,men:dynMen||[],rotation:F?.rotation,kit:i,famInfo,onSave:dynSave,onClose:()=>setDynOpen(!1)})', 1), (['function DynEditor({ dynamics, men, rotation, kit, onSave, onClose }) {'], 'function DynEditor({ dynamics, men, rotation, kit, famInfo, onSave, onClose }) {', 1), (['                m.jsx("small", { className: "c-muted", children:\n                  `${dynPhaseName(p.phase)} · ${(p.kind === "nine" && p.mode === "drop" ? ["nine"] : DYN_KEYS[p.kind]).map(k => `${keyLabel[k]}: ${ownerName(p, k)}${p.owners?.[k] ? "" : " (automático)"}`).join(" · ")}` }),'], '                m.jsx("small", { className: "c-muted", children:\n                  `${dynPhaseName(p.phase)} · ${(p.kind === "nine" && p.mode === "drop" ? ["nine"] : DYN_KEYS[p.kind]).map(k => `${keyLabel[k]}: ${ownerName(p, k)}${p.owners?.[k] ? "" : " (automático)"}`).join(" · ")}` }),\n                famDynBlock(p, famInfo, dynamics, list.length),', 1), (['dynamics:l.dynamics,onDynamics:Ta?void 0:Fn=>ye({dynamics:Fn}),dynMen:'], 'dynamics:l.dynamics,onDynamics:Ta?void 0:Fn=>ye({dynamics:Fn}),famInfo:(()=>{try{return famInfoFor(i,"id"in lp?lp.id:s)}catch{return null}})(),dynMen:', 1), (['known:v,inMatch:k,triggers:A,onTriggers:C,state:E,squad:I}){const T=()=>{H.current(),f()};'], 'known:v,inMatch:k,triggers:A,onTriggers:C,state:E,squad:I,famInfo:famI}){const T=()=>{H.current(),f()};', 1), (['known:Y4,planMen:'], 'known:Y4,famInfo:(()=>{try{return famInfoFor(i,"id"in lp?lp.id:s)}catch{return null}})(),planMen:', 1), (['m.jsx(Pl,{className:"wlf-draw__grid",children:m.jsx(vi,{selected:!!X.theirs'], 'famBpBlock(A,famI,e.length),m.jsx(Pl,{className:"wlf-draw__grid",children:m.jsx(vi,{selected:!!X.theirs', 1)]
FAM_PATCHES = (FAM_PATCHES_HELPER + FAM_PATCHES_DADOS
               + FAM_PATCHES_MOTOR + FAM_PATCHES_UI)
_FAM_PRE = {}
def _fam_absorb(patches):
    for olds, new, want in patches:
        old = olds[0]
        for i in range(len(MAIN_PATCHES)):
            o, n, w = MAIN_PATCHES[i]
            if old in n and new not in n:
                _FAM_PRE.setdefault(i, n)
                MAIN_PATCHES[i] = (o, n.replace(old, new, 1), w)
                break
_fam_absorb(FAM_PATCHES)
MAIN_PATCHES = MAIN_PATCHES + FAM_PATCHES

# ---- v27 selecao por toque no desenhador de bola parada ----
# Toque sem arrastar no jogador (ferramenta Mover) seleciona, destaca,
# troca para Funcao e rola o painel ate a paleta. Tambem corrige o
# famI fora de escopo no RZn (v26). Remover a soma volta a v26.
SELECAO_PATCHES = [
    # campo (ULa): props de selecao
    (['allowKeeperPass:y=!1,allowKeeperRun:g=!1,defRoles:b,onClickMan:_})'],
     'allowKeeperPass:y=!1,allowKeeperRun:g=!1,defRoles:b,onClickMan:_,selectedMan:selM=-1,onSelectMan:onSel})', 1),
    # toque sem arrastar em Mover = selecionar (arrastar continua movendo)
    (['if(N(null),!Ky(Le,Ae))if(S.which==="ball")'],
     'if(N(null),S.which==="ours"&&S.i>0&&tN(Le,Ae)<=1.6)onSel?.(S.i);else if(!Ky(Le,Ae))if(S.which==="ball")', 1),
    # anel de selecao no jogador
    (['className:`wlf-draw__magnet wlf-splan__ours${te===0?" is-gk":""}${me?" is-carrier":""}${ge?" is-locked":""}${r==="role"&&te>0?" is-rolepick":""}`'],
     'className:`wlf-draw__magnet wlf-splan__ours${te===0?" is-gk":""}${me?" is-carrier":""}${ge?" is-locked":""}${r==="role"&&te>0?" is-rolepick":""}${te===selM?" is-selected":""}`', 1),
    # RZn: estado de selecao + refs de rolagem + famInfo (v26 quebrado)
    (['function RZn({plans:e,onChange:a,men:t,kit:o,cloth:n,known:r,readOnly:i,takers:s,plain:l}){const[c,d]=J.useState(e[0]?.id??null),[u,f]=J.useState("move"),[h,p]=J.useState("man")'],
     'function RZn({plans:e,onChange:a,men:t,kit:o,cloth:n,known:r,readOnly:i,takers:s,plain:l,famInfo:famI}){const[c,d]=J.useState(e[0]?.id??null),[u,f]=J.useState("move"),[h,p]=J.useState("man"),[selM,setSelM]=J.useState(-1),toolsRef=J.useRef(null),intentRef=J.useRef(null)', 1),
    (['J.useEffect(()=>{k(null)},[A?.id])'],
     'J.useEffect(()=>{k(null),setSelM(-1)},[A?.id])', 1),
    # pai (DZn) passa famInfo ao RZn
    (['m.jsx(RZn,{plans:p,onChange:L=>y?.(L),readOnly:!y,men:_??n.map(L=>({n:L.n,name:""})),kit:r,cloth:i,takers:h,known:v?.set,'],
     'm.jsx(RZn,{plans:p,onChange:L=>y?.(L),readOnly:!y,men:_??n.map(L=>({n:L.n,name:""})),kit:r,cloth:i,takers:h,known:v?.set,famInfo:famI,', 1),
    # campo recebe selecao; selecionar troca p/ Funcao e rola ate a paleta
    (['defRoles:A.roles,onClickMan:Y})'],
     'defRoles:A.roles,onClickMan:Y,selectedMan:selM,onSelectMan:xe=>{setSelM(xe),f("role"),setTimeout(()=>toolsRef.current?.scrollIntoView({block:"start",behavior:"smooth"}),60)}})', 1),
    # atribuir ATACAR rola ate a intencao
    (['We.forEach((ra,sa)=>{sa!==xe&&ra===ba&&(We[sa]=null)}),F(A.board,We)}'],
     'We.forEach((ra,sa)=>{sa!==xe&&ra===ba&&(We[sa]=null)}),F(A.board,We),setSelM(xe),ba==="attack"&&We[xe]&&setTimeout(()=>intentRef.current?.scrollIntoView({block:"start",behavior:"smooth"}),80)}', 1),
    # ancora de rolagem + banner do selecionado junto de Drawing/Funcao
    (['m.jsx("h3",{className:"t-section",children:w("splan.tools")}),m.jsx(Pl,{label:w("splan.tools"),className:"wlf-draw__grid",children:te.map'],
     'm.jsx("div",{ref:toolsRef,children:[m.jsx("h3",{className:"t-section",children:w("splan.tools")}),selM>0&&t[selM]?m.jsx("p",{className:"wlf-splan__note",children:`Selecionado: ${le(selM)} — escolha a função abaixo e toque nele no campo.`}):m.jsx("p",{className:"wlf-splan__note",children:"Toque num jogador no campo para selecionar e dar função."})]}),m.jsx(Pl,{label:w("splan.tools"),className:"wlf-draw__grid",children:te.map', 1),
    # ancora de rolagem da intencao
    (['t5(A.situation)&&A.roles?.includes("attack")&&m.jsxs(m.Fragment,{children:[m.jsx("span",{className:"wlf-ti__name",title:w("splan.intent.tip")'],
     't5(A.situation)&&A.roles?.includes("attack")&&m.jsxs("div",{ref:intentRef,style:{display:"flex",flexDirection:"column",gap:"var(--space-2)"},children:[m.jsx("span",{className:"wlf-ti__name",title:w("splan.intent.tip")', 1),
]
SELECAO_CSS = """/* WLF v27 selecao no desenhador: alvo de toque maior, anel do
   selecionado e botoes de ferramenta/paleta com altura de dedo. */
.wlf-splan__ours::before{content:"";position:absolute;inset:-12px;border-radius:999px}
.wlf-splan__ours.is-selected{z-index:7}
.wlf-splan__ours.is-selected::after{content:"";position:absolute;inset:-7px;border-radius:999px;border:3px solid var(--accent,#e11d48);box-shadow:0 0 0 3px color-mix(in srgb,var(--accent,#e11d48) 35%,transparent);pointer-events:none}
@media (pointer:coarse) and (max-height:560px){
  .wlf-mobile .wlf-splan .wlf-draw__grid>*{min-height:40px}
}
"""
MAIN_PATCHES = MAIN_PATCHES + SELECAO_PATCHES
MOBILE_CSS = MOBILE_CSS + SELECAO_CSS


# ---- v28 painel de funcoes de bola parada ----
# Secao FUNCOES no topo do painel direito: seletores por funcao
# (atacar/intencao/escora/bloquear/isca/sobra/rest; defensivo
# zona/homem/poste/saida), sem depender de tocar no puck.
# Remover a soma volta a v27.
PAINEL_FUNCOES_PATCHES = [(['Ge=!Q?null:(Q.own?__wlfAze:Gze).map(xe=>({role:xe,n:Q.men.filter(We=>We.role===xe).length})).filter(xe=>xe.n>0);return'], 'Ge=!Q?null:(Q.own?__wlfAze:Gze).map(xe=>({role:xe,n:Q.men.filter(We=>We.role===xe).length})).filter(xe=>xe.n>0);const __roleSlots=A?.roles?.length===11?A.roles:Array(11).fill(null);\nconst __slotsOf=__role=>__roleSlots.map((__r,__idx)=>__r===__role?__idx:-1).filter(__idx=>__idx>0);\nconst __setRole=(__role,__pos,__val)=>{if(!A)return;const We=Array(11).fill(null);__roleSlots.forEach((__r,__idx)=>We[__idx]=__r??null);const __cur=__slotsOf(__role);if(__cur[__pos])We[__cur[__pos]]=null;const __slot=Number(__val)||0;if(__slot>0)We[__slot]=__role;F(A.board,We);setSelM(__slot||-1)};\nconst __playerOpts=__cur=>[{id:"",label:"—"},...t.slice(1).map((__xe,__We)=>({id:String(__We+1),label:le(__We+1)})).filter(__xe=>{const __slot=Number(__xe.id);return __slot===__cur||(!__roleSlots[__slot]&&__slot!==ae)})];\nconst __roleRow=(__label,__role,__pos)=>{const __cur=__slotsOf(__role)[__pos]??0;return m.jsxs("div",{className:"wlf-splan__rolerow",children:[m.jsx("span",{className:"wlf-splan__rolelabel",children:__label}),m.jsx(_n,{label:__label,compact:!0,value:__cur?String(__cur):"",options:__playerOpts(__cur),onChange:__val=>__setRole(__role,__pos,__val)})]},`${__role}-${__pos}`)};\nconst __intentRow=m.jsxs("div",{className:"wlf-splan__rolerow",children:[m.jsx("span",{className:"wlf-splan__rolelabel",children:"INTENÇÃO"}),m.jsx(_n,{label:w("splan.intent"),compact:!0,value:A?.intent??"direct",options:["direct","flick","mixed"].map(__xe=>({id:__xe,label:w(`splan.intent.${__xe}`)})),onChange:__val=>A&&N({...A,intent:__val==="direct"?void 0:__val})})]},"intent");\nconst __escoraRow=m.jsxs("div",{className:"wlf-splan__rolerow",children:[m.jsx("span",{className:"wlf-splan__rolelabel",children:"ESCORA PRA"}),m.jsx(_n,{label:w("splan.intent.to"),compact:!0,value:A?.intentTo?String(A.intentTo):"",options:[{id:"",label:"—"},...t.slice(1).map((__xe,__We)=>({id:String(__We+1),label:le(__We+1)})).filter(__xe=>{const __slot=Number(__xe.id);return __slot!==ae&&__roleSlots[__slot]!=="attack"&&__roleSlots[__slot]!=="attack2"})],onChange:__val=>A&&N({...A,intentTo:__val?Number(__val):void 0,...(__val&&!A.intent?{intent:"flick"}:{})})})]},"escora");\nconst __funcoes=A?m.jsxs("div",{className:"wlf-splan__roles",children:[m.jsx("h3",{className:"t-section",children:"FUNÇÕES"}),m.jsx("p",{className:"wlf-splan__note",children:t5(A.situation)?"Preencha aqui quem faz o quê. O selo aparece no jogador e salva sozinho.":"Preencha aqui quem faz o quê na defesa. Salva sozinho."}),...(t5(A.situation)?[__roleRow("ATACAR","attack",0),__roleRow("ATACAR 2","attack2",0),__intentRow,__escoraRow,__roleRow("BLOQUEAR","block",0),__roleRow("BLOQUEAR 2","block",1),__roleRow("ISCA","decoy",0),__roleRow("ISCA 2","decoy2",0),__roleRow("SOBRA","edge",0),__roleRow("SOBRA 2","edge",1),__roleRow("REST","rest",0),__roleRow("REST 2","rest",1)]:[__roleRow("ZONA","zone",0),__roleRow("ZONA 2","zone",1),__roleRow("ZONA 3","zone",2),__roleRow("HOMEM","man",0),__roleRow("HOMEM 2","man",1),__roleRow("HOMEM 3","man",2),__roleRow("POSTE","post",0),__roleRow("SAÍDA","counter",0),__roleRow("SAÍDA 2","counter",1)]),famBpBlock(A,famI,e.length)]}):null;return', 1), (['m.jsxs(Ac,{className:"wlf-splan__form",children:[!i&&m.jsxs(m.Fragment,{children:[m.jsx(S4,'], 'm.jsxs(Ac,{className:"wlf-splan__form",children:[!i&&m.jsxs(m.Fragment,{children:[__funcoes,m.jsx(S4,', 1), (['t5(A.situation)&&A.roles?.includes("attack")&&m.jsxs("div",{ref:intentRef,style:{display:"flex",flexDirection:"column",gap:"var(--space-2)"},children:[m.jsx("span",{className:"wlf-ti__name",title:w("splan.intent.tip"),children:w("splan.intent")}),m.jsx(Pl,{label:w("splan.intent"),className:"wlf-draw__grid",children:["direct","flick","mixed"].map(xe=>m.jsx(vi,{selected:(A.intent??"direct")===xe,title:w("splan.intent.tip"),onClick:()=>N({...A,intent:xe==="direct"?void 0:xe}),children:w(`splan.intent.${xe}`)},xe))}),(A.intent==="flick"||A.intent==="mixed")&&m.jsxs(m.Fragment,{children:[m.jsx("span",{className:"wlf-ti__name",children:w("splan.intent.to")}),m.jsx(_n,{label:w("splan.intent.to"),value:A.intentTo?String(A.intentTo):"",options:[{id:"",label:w("rolepick.auto")},...t.slice(1).map((xe,We)=>({id:String(We+1),label:le(We+1)})).filter(xe=>A.roles?.[Number(xe.id)]!=="attack")],onChange:xe=>N({...A,intentTo:xe?Number(xe):void 0})})]})]}),famBpBlock(A,famI,e.length),t5(A.situation)&&A.roles?.includes("attack")&&m.jsxs(m.Fragment,{children:[m.jsx("span",{className:"wlf-ti__name",title:w("splan.intent.tip"),children:w("splan.intent")}),m.jsx(Pl,{label:w("splan.intent"),className:"wlf-draw__grid",children:["direct","flick","mixed"].map(xe=>m.jsx(vi,{selected:(A.intent??"direct")===xe,title:w("splan.intent.tip"),onClick:()=>N({...A,intent:xe==="direct"?void 0:xe}),children:w(`splan.intent.${xe}`)},xe))}),(A.intent==="flick"||A.intent==="mixed")&&m.jsxs(m.Fragment,{children:[m.jsx("span",{className:"wlf-ti__name",children:w("splan.intent.to")}),m.jsx(_n,{label:w("splan.intent.to"),value:A.intentTo?String(A.intentTo):"",options:[{id:"",label:w("rolepick.auto")},...t.slice(1).map((xe,We)=>({id:String(We+1),label:le(We+1)})).filter(xe=>A.roles?.[Number(xe.id)]!=="attack")],onChange:xe=>N({...A,intentTo:xe?Number(xe):void 0})})]})]}),famBpBlock(A,famI,e.length),'], '/*v28 intencao/familiaridade na secao FUNCOES; ancora v27: t5(A.situation)&&A.roles?.includes("attack")&&m.jsxs("div",{ref:intentRef,style:{display:"flex",flexDirection:"column",gap:"var(--space-2)"},children:[m.jsx("span",{className:"wlf-ti__name",title:w("splan.intent.tip") */', 1), (['We[xe]=We[xe]===ba?null:ba,We[xe]&&(ba==="attack"||ba==="decoy")&&We.forEach((ra,sa)=>{sa!==xe&&ra===ba&&(We[sa]=null)}),F(A.board,We)'], 'We[xe]=We[xe]===ba?null:ba;if(We[xe]&&(ba==="attack"||ba==="decoy"||ba==="block")){let __cnt=We.filter(ra=>ra===ba).length;We.forEach((ra,sa)=>{__cnt>2&&ra===ba&&sa!==xe&&(We[sa]=null,__cnt--)})}F(A.board,We),setSelM(xe),ba==="attack"&&We[xe]&&setTimeout(()=>intentRef.current?.scrollIntoView({block:"start",behavior:"smooth"}),80)/*v27: We.forEach((ra,sa)=>{sa!==xe&&ra===ba&&(We[sa]=null)}),F(A.board,We),setSelM(xe),ba==="attack"&&We[xe]&&setTimeout(()=>intentRef.current?.scrollIntoView({block:"start",behavior:"smooth"}),80)*/', 1), (['"splan.role.attack":"ATACAR",'], '"splan.role.attack":"ATACAR","splan.role.attack2":"ATACAR 2","splan.role.attack2.short":"A2","splan.role.attack2.tip":"Segundo atacante: ataca a entrega junto do principal.",', 1), (['"splan.role.decoy":"ISCA",'], '"splan.role.decoy":"ISCA","splan.role.decoy2":"ISCA 2","splan.role.decoy2.short":"I2","splan.role.decoy2.tip":"Segunda isca: arrasta outro marcador.",', 1), (['job:r=>r==="decoy"?"DECOY"'], 'job:r=>r==="decoy"||r==="decoy2"?"DECOY"', 1), (['reg:(p,role,known,restart,match,intent,intentTo)=>{__wlfAze.includes(role)?'], 'reg:(p,role,known,restart,match,intent,intentTo)=>{__wlfAze.includes(role)||role==="attack2"||role==="decoy2"?', 1), (['const n = r => roles.filter(x => x === r).length;'], 'const n = r => roles.filter(x => x === r || x === r + "2").length;', 1), (['xe.role==="attack"||xe.role==="decoy"?le(We):xe.n'], 'xe.role==="attack"||xe.role==="decoy"?Q.men.map((ra,sa)=>ra.role===xe.role?le(sa):null).filter(Boolean).join(", "):xe.n', 1)]
PAINEL_FUNCOES_CSS = '/* WLF v28 painel de funcoes: linhas compactas rotulo+seletor no\n   topo do painel direito, alvo de toque de dedo. */\n.wlf-splan__roles{display:flex;flex-direction:column;gap:6px}\n.wlf-splan__rolerow{display:grid;grid-template-columns:82px 1fr;align-items:center;gap:6px}\n.wlf-splan__rolelabel{font-size:11px;font-weight:700;letter-spacing:.04em;white-space:nowrap}\n.wlf-splan__rolerow .wlf-dropdown{min-height:38px;width:100%}\n@media (pointer:coarse) and (max-height:560px){\n  .wlf-mobile .wlf-splan__rolerow .wlf-dropdown{min-height:40px}\n}\n'
MAIN_PATCHES = MAIN_PATCHES + PAINEL_FUNCOES_PATCHES
MOBILE_CSS = MOBILE_CSS + PAINEL_FUNCOES_CSS

# v28 fix deploy: ancora real (intencao+familiaridade uma vez, sem duplicar)
_p = list(PAINEL_FUNCOES_PATCHES[2]); _p[0] = ['t5(A.situation)&&A.roles?.includes("attack")&&m.jsxs("div",{ref:intentRef,style:{display:"flex",flexDirection:"column",gap:"var(--space-2)"},children:[m.jsx("span",{className:"wlf-ti__name",title:w("splan.intent.tip"),children:w("splan.intent")}),m.jsx(Pl,{label:w("splan.intent"),className:"wlf-draw__grid",children:["direct","flick","mixed"].map(xe=>m.jsx(vi,{selected:(A.intent??"direct")===xe,title:w("splan.intent.tip"),onClick:()=>N({...A,intent:xe==="direct"?void 0:xe}),children:w(`splan.intent.${xe}`)},xe))}),(A.intent==="flick"||A.intent==="mixed")&&m.jsxs(m.Fragment,{children:[m.jsx("span",{className:"wlf-ti__name",children:w("splan.intent.to")}),m.jsx(_n,{label:w("splan.intent.to"),value:A.intentTo?String(A.intentTo):"",options:[{id:"",label:w("rolepick.auto")},...t.slice(1).map((xe,We)=>({id:String(We+1),label:le(We+1)})).filter(xe=>A.roles?.[Number(xe.id)]!=="attack")],onChange:xe=>N({...A,intentTo:xe?Number(xe):void 0})})]})]}),famBpBlock(A,famI,e.length),']; PAINEL_FUNCOES_PATCHES[2] = tuple(_p)
MAIN_PATCHES[-len(PAINEL_FUNCOES_PATCHES)+2] = PAINEL_FUNCOES_PATCHES[2]

# ---- v30 posicao automatica + adversario na area ----
# WLF v30 frente B — posicionamento automatico por funcao (bola parada
# ofensiva: cornerFor + freeKickFor, mesmo painel FUNCOES).
#
# Integracao (coordenador): colar este bloco no fim do
# tools/patch-ios-save.py (base v29) e somar DEPOIS de
# PAINEL_FUNCOES_PATCHES (as ancoras sao o codigo que a v28 criou):
#     MAIN_PATCHES = MAIN_PATCHES + POSICAO_PATCHES
# Reversao: remover a soma. Sem CSS, sem entrada, sem formato de save
# novo (so escreve board.ours[slot] = {x,y}, que ja existe).
#
# Regra de ouro (pedido do Patrick): reposiciona SOMENTE no evento de
# atribuicao/mudanca de funcao (seletor do FUNCOES, ferramenta Funcao
# tocando no puck, troca de INTENCAO, troca de ESCORA PRA). Nunca em
# render/reabertura/troca de selecao — arrasto manual posterior fica.
# Limpar a funcao ("—" / tocar de novo) nao move ninguem; trocar de
# funcao de novo reposiciona. Ver auditoria.md nesta pasta.
#
# Coordenadas do board: x 0..90 (ud), y 0..120 (zh); ofensivo ataca o
# gol de CIMA (y=0), bola do escanteio em (89,1) ou espelhada (1,1),
# goleiro proprio em (45,116). Conversao do motor (Yre): d=y/120*105 m
# do gol atacado, o=(x-45)/90*68 m do centro. Marca do penalti y=12,6;
# borda da area y=18,9 (16,5 m); meio-campo y=60.

_POS_HELPER = """/*v30 posicao automatica por funcao: so no evento de atribuicao*/
const __posFor=(__role,__pos,__intent)=>{if(!A||!t5(A.situation)||!X)return null;const s=(X.ball?.x??89)>=45?1:-1,by=X.ball?.y??0,it=__intent??A.intent??"direct",atk=__slotsOf("attack")[0],ap=atk&&X.ours[atk]?X.ours[atk]:{x:45,y:12};switch(__role){case "attack":return it==="flick"?{x:45+s*6,y:8}:it==="mixed"?{x:45+s*3,y:10}:{x:45,y:12};case "attack2":return{x:45-s*8,y:9};case "escora":return{x:45-s*5,y:10};case "block":return{x:ap.x+(__pos?s*-4.5:s*4.5),y:Math.max(4,ap.y-(__pos?2:2.5))};case "decoy":return{x:45-s*14,y:12};case "decoy2":return{x:45+s*15,y:15};case "edge":return __pos?{x:45+s*7,y:25}:{x:45-s*6,y:24};case "rest":return{x:__pos?54:36,y:Math.max(62,Math.min(76,by+24))};default:return null}};
const __posBoard=(__slot,__target,__base)=>{const bd0=__base??X;if(!bd0||!__target||__slot<=0||!bd0.ours?.[__slot])return null;const bd=SS(bd0),old=bd.ours[__slot],offs=[[0,0],[4,2],[-4,2],[7,-1],[-7,-1],[0,5],[0,-4]];let tgt=null;for(const[dx,dy]of offs){const c={x:Math.max(3,Math.min(87,__target.x+dx)),y:Math.max(3,Math.min(116,__target.y+dy))};if(bd.ours.every((p,i)=>i===__slot||Math.hypot(p.x-c.x,p.y-c.y)>=3.2)){tgt=c;break}}tgt??={x:Math.max(3,Math.min(87,__target.x)),y:Math.max(3,Math.min(116,__target.y))};bd.ours[__slot]=tgt;const near=(p,q)=>Math.hypot(p.x-q.x,p.y-q.y)<.7;bd.shapes=bd.shapes.map(sh=>{if(sh.kind!=="arrow")return sh;const pts=sh.pts.map(p=>({...p}));let ch=!1;if(near(pts[0],old)&&(!sh.thick||!(bd.ball&&near(pts[0],bd.ball)))){pts[0]={...tgt};ch=!0}if(sh.thick&&near(pts[pts.length-1],old)){pts[pts.length-1]={...tgt};ch=!0}return ch?{...sh,pts}:sh});return bd};
"""

POSICAO_PATCHES = [
    # 1) Helper + __setRole (seletores do painel FUNCOES): ao atribuir
    #    um jogador novo a linha, ele vai para a posicao tipica no
    #    mesmo F() que grava roles (undo desfaz funcao+posicao juntos).
    #    Base e X (board exibido, com batedor ja trocado), nao A.board:
    #    persistir A.board moveria o puck errado quando o batedor
    #    automatico trocou posicoes (Wze). Mesmo precedente do arrasto
    #    manual (O(boardExibido) preservando customKicker).
    [[
        'const __setRole=(__role,__pos,__val)=>{if(!A)return;'
        'const We=Array(11).fill(null);'
        '__roleSlots.forEach((__r,__idx)=>We[__idx]=__r??null);'
        'const __cur=__slotsOf(__role);'
        'if(__cur[__pos])We[__cur[__pos]]=null;'
        'const __slot=Number(__val)||0;'
        'if(__slot>0)We[__slot]=__role;'
        'F(A.board,We);setSelM(__slot||-1)};'
    ],
     _POS_HELPER +
     'const __setRole=(__role,__pos,__val)=>{if(!A)return;'
     'const We=Array(11).fill(null);'
     '__roleSlots.forEach((__r,__idx)=>We[__idx]=__r??null);'
     'const __cur=__slotsOf(__role);'
     'if(__cur[__pos])We[__cur[__pos]]=null;'
     'const __slot=Number(__val)||0;'
     'if(__slot>0)We[__slot]=__role;'
     'const __bd=__slot>0&&__slot!==__cur[__pos]'
     '?__posBoard(__slot,__posFor(__role,__pos)):null;'
     'F(__bd??A.board,We,__bd?A.customKicker:void 0);'
     'setSelM(__slot||-1)};',
     1],

    # 2) INTENCAO: trocar direct/flick/mixed leva o ATACAR ja atribuido
    #    para a zona da intencao (penalti / primeiro pau / entre os
    #    dois). Sem ATACAR, so grava a intencao, como antes. Usa N()
    #    (sem snapshot de undo), igual ao handler atual de intencao.
    [[
        'onChange:__val=>A&&N({...A,intent:__val==="direct"?void 0:__val})'
    ],
     'onChange:__val=>{if(!A)return;const __atk=__slotsOf("attack")[0];'
     'const __bd=__atk?__posBoard(__atk,__posFor("attack",0,__val)):null;'
     'N({...A,...(__bd?{board:__bd}:{}),'
     'intent:__val==="direct"?void 0:__val})}',
     1],

    # 3) ESCORA PRA: o recebedor do desvio vai para a zona central/
    #    segundo pau; se a intencao ainda era direct (undefined) e vira
    #    flick por este seletor, o ATACAR vai junto para o primeiro
    #    pau (mesmo evento). Limpar ("—") nao move ninguem.
    [[
        'onChange:__val=>A&&N({...A,intentTo:__val?Number(__val):void 0,'
        '...(__val&&!A.intent?{intent:"flick"}:{})})'
    ],
     'onChange:__val=>{if(!A)return;const __slot=Number(__val)||0;'
     'let __bd=__slot?__posBoard(__slot,__posFor("escora",0)):null;'
     'const __atk=__slotsOf("attack")[0];'
     'if(__slot&&!A.intent&&__atk&&__atk!==__slot)'
     '__bd=__posBoard(__atk,__posFor("attack",0,"flick"),__bd??X)??__bd;'
     'N({...A,...(__bd?{board:__bd}:{}),intentTo:__slot||void 0,'
     '...(__val&&!A.intent?{intent:"flick"}:{})})}',
     1],

    # 4) Ferramenta Funcao tocando no puck (handler Y): atribuir/trocar
    #    move igual ao painel; tocar de novo (desliga) nao move.
    #    __posFor/__posBoard sao const declarados mais abaixo no mesmo
    #    componente — seguro: Y so roda em clique, depois do render
    #    inteiro (sem TDZ). Defensivo: __posFor devolve null e o
    #    comportamento e o de antes, byte a byte no efeito.
    [[
        '__cnt--)})}F(A.board,We),setSelM(xe)'
    ],
     '__cnt--)})};'
     'const __bd=We[xe]?__posBoard(xe,__posFor(ba,'
     'We.filter((ra,sa)=>ra===ba&&sa<xe).length)):null;'
     'F(__bd??A.board,We,__bd?A.customKicker:void 0),setSelM(xe)',
     1],
]

#!/usr/bin/env python3
"""WLF v30 frente A — ADVERSÁRIO NA ÁREA no desenhador de escanteio ofensivo.

Formato igual ao MAIN_PATCHES do patch-ios-save.py v29: lista de
([olds...], new, want). Integrar DEPOIS da v29 (todas as âncoras também
ocorrem 1x no main.orig.js, conferido — original->v30 e v29->v30 funcionam).
CSS: anexar ADVERSARIO_CSS ao fim do MOBILE_CSS (depois do V29B_CSS).
Sem push/deploy aqui. Não muda formato de save: o overlay é calculado na
renderização e nunca gravado no plano (board.theirs salvo fica intacto).

O que faz (só situation==="cornerFor"):
  - Chip no canto do campinho (lado oposto ao da bola): "ADVERSÁRIO · MISTA"
    + nome do próximo adversário / "estimativa do motor". Toque liga/desliga
    (ligado por padrão; estado local do RZn, não persiste).
  - Discos azuis pointer-events:none sobre o campo: goleiro (G), zonais (Z)
    nos spots reais do motor (lae), marcadores homem a homem (H) do lado do
    gol de cada ameaça, com linha tracejada até o homem marcado, marcador da
    curta (C) e saída de contra-ataque (S). Suprime os ímãs cinza genéricos
    (board.theirs) enquanto o overlay está ligado; desligado, volta o
    comportamento atual.
  - Tipo de marcação e XI do próximo adversário vêm de fe.nextUserMatch() +
    kf() (mesma função que gera as táticas da IA) dentro de try/catch;
    qualquer falha cai no genérico MISTA (padrão do motor, ver auditoria.md).

Mapa dos patches:
  A1 helper global __wlfOppInfo/__wlfOppBuild antes do RZn.
  A2 ULa ganha prop opp.
  A3 chip liga/desliga dentro do campo (antes do svg).
  A4 linhas marcador->homem dentro do svg existente (viewBox 90x120).
  A5 suprime theirs genérico quando overlay ligado.
  A6 discos do adversário depois dos nossos, antes da bola.
  A7 RZn: estado showOpp (ligado) + oppInfo memoizado 1x por montagem.
  A8 RZn: calcula __opp antes do return (recalcula a cada arrasto, O(11)).
  A9 RZn passa opp para o ULa do plano.
"""

# ------------------------------------------------------------------ A1 helper
# __wlfOppInfo: próximo adversário + esquema + XI provável (kf = táticas IA).
# __wlfOppBuild: puro/testável; board/Q/roles/men/kicker/info/known/show.
_HELPER = r'''
const __wlfOppInfo=()=>{try{
const st=fe.peekState();if(!st||!st.userTeamId)return null;
const mt=fe.nextUserMatch();if(!mt)return null;
const oppId=mt.homeTeamId===st.userTeamId?mt.awayTeamId:mt.homeTeamId;
const team=gs(st).get(oppId);if(!team)return null;
const squad=st.playersMap?.[oppId]??[];if(!squad.length)return null;
const tac=kf(team,squad,team.leagueId);
const byId=new Map(squad.map(p=>[p.id,p]));
const xi=(tac.lineup??[]).map(id=>byId.get(id)).filter(Boolean);
if(xi.length<11)return null;
const at=p=>{try{return Wd(p)??{}}catch{return{}}};
const gk=xi.find(p=>p.position==="GK")??xi[0];
let out=xi.filter(p=>p!==gk).map(p=>({n:p.number??null,pos:p.position??"",
score:(at(p).aerial??.5)+(at(p).marking??.5),pace:at(p).pace??.5}));
const fw=out.filter(d=>d.pos==="FW").sort((a,b)=>b.pace-a.pace)[0]??null;
if(fw)out=out.filter(d=>d!==fw);
out.sort((a,b)=>b.score-a.score);
const mk=tac.detail?.setMarking??tac.instructions?.setMarking??
{man:"MAN",mixed:"MIXED",zonal:"ZONAL"}[tac.setPieces?.cornerAgainst];
const ownAerial={};
for(const p of st.playersMap?.[st.userTeamId]??[])
if(p.number!=null)ownAerial[p.number]=at(p).aerial??.5;
return{name:team.name??"",label:mk==="MAN"?"HOMEM A HOMEM":mk==="ZONAL"?"ZONAL":"MISTA",
zonal:mk==="MAN"?1:mk==="ZONAL"?10:3,gkN:gk?.number??null,defs:out,
outlet:fw?{n:fw.n}:null,ownAerial};
}catch{return null}};
const __wlfOppBuild=(board,Q,roles,men,kicker,info,known,show)=>{
if(!board||!Q||Q.kind!=="CORNER"||!Q.own)return null;
const side=board.ball&&board.ball.x<45?-1:1;
const head={label:info?info.label:"MISTA",
sub:info&&info.name?info.name+" · estimativa":"estimativa do motor",
side:side<0?"right":"left"};
if(!show)return{...head,men:[],hidden:!0};
const toXY=(d,o)=>({x:Math.max(2.5,Math.min(87.5,45+o*side/68*90)),
y:Math.max(2.8,Math.min(63,d/105*120))});
const lae=[[5.2,.3],[5,-2.8],[5.4,2.2],[8,2],[8.2,-2.6],[3,5.2],[11.5,.5],
[12.3,8.2],[11.8,12],[7.5,-7]];
const zonalN=info?.zonal??3;
let defs=info?.defs?.length?[...info.defs]:
Array.from({length:9},(_,i)=>({n:null,score:9-i}));
let shortDef=null;
if(Q.short!=null&&defs.length>zonalN+1)shortDef=defs.pop();
const out=[{kind:"gk",n:info?.gkN??null,badge:"G",tag:"GOL",...toXY(1.6,.15)}];
let di=0;const take=()=>defs[di++]??{n:null};
for(let i=0;i<Math.min(zonalN,defs.length);i++){
const d=take(),s=lae[Math.min(i,lae.length-1)];
out.push({kind:"zonal",n:d.n,badge:"Z",...toXY(s[0],s[1])});}
const goalSide=t=>{const vx=45-t.x,vy=-t.y,l=Math.hypot(vx,vy)||1;
return{x:Math.max(2.5,Math.min(87.5,t.x+vx/l*4.8)),
y:Math.max(2.8,Math.min(63,t.y+vy/l*4.8))}};
const threats=Q.men.map((mn,i)=>({i,mn,role:roles?.[i]??mn.role??null}))
.filter(({i,mn,role})=>i>0&&i!==kicker&&i!==Q.short&&
(role==="attack"||role==="decoy"||(!role&&mn.d<32)))
.sort((a,b)=>{
const sc=t=>(info?.ownAerial?.[men?.[t.i]?.n]??
(t.role==="attack"?.85:t.role==="decoy"?.8:.6))+
(t.role==="decoy"?.15*(known??1):0)+(t.role==="attack"?.02:0);
return sc(b)-sc(a);});
for(const t of threats){if(di>=defs.length)break;
const d=take(),a=t.mn.to??t.mn,target=toXY(a.d,a.o);
out.push({kind:"man",n:d.n,badge:"H",link:target,...goalSide(target)});}
let extra=0;
while(di<defs.length){const d=take(),
s=lae[Math.min(zonalN+extra,lae.length-1)];extra++;
out.push({kind:"zonal",n:d.n,badge:"Z",...toXY(s[0],s[1])});}
if(shortDef&&Q.short!=null&&Q.men[Q.short]){
const a=Q.men[Q.short].to??Q.men[Q.short],target=toXY(a.d,a.o);
out.push({kind:"short",n:shortDef.n,badge:"C",tag:"CURTA",link:target,
...goalSide(target)});}
if(!info||info.outlet)out.push({kind:"outlet",n:info?.outlet?.n??null,
badge:"S",tag:"SAÍDA",...toXY(48.5,-4)});
return{...head,men:out};};
'''

_ULA_SIG = ('function ULa({board:e,onChange:a,men:t,kit:o,cloth:n,tool:r,half:i,'
            'ballWays:s=2,lockedBall:l=!1,lockedPlayers:c,carrierIndex:d=-1,'
            'gluePlayerToBall:u=-1,constrainBall:f,reachRadius:h,'
            'zoneHighlight:p,allowKeeperPass:y=!1,allowKeeperRun:g=!1,'
            'defRoles:b,onClickMan:_')

ADVERSARIO_PATCHES = [
    # A1 helper antes do RZn
    [['const Yda=["mixed","zonal","man"];function RZn('],
     'const Yda=["mixed","zonal","man"];' + _HELPER + 'function RZn(', 1],
    # A2 prop opp no ULa
    [[_ULA_SIG], _ULA_SIG + ',opp:__opp', 1],
    # A3 chip dentro do campo, antes do svg
    [['children:[m.jsxs("svg",{className:"wlf-draw__svg"'],
     'children:[__opp&&m.jsxs("button",{type:"button",'
     'className:`wlf-splan__oppchip is-${__opp.side}`,'
     'title:"Adversário na área (estimativa do motor) — toque para '
     'mostrar/ocultar",onPointerDown:ee=>ee.stopPropagation(),'
     'onClick:()=>__opp.onToggle?.(),children:[__opp.hidden?'
     '"ADVERSÁRIO oculto":`ADVERSÁRIO · ${__opp.label}`,'
     'm.jsx("small",{children:__opp.hidden?"toque para mostrar":__opp.sub})]}),'
     'm.jsxs("svg",{className:"wlf-draw__svg"', 1],
    # A4 linhas marcador->homem no svg
    [['ce.length>=2&&ce.map((ee,te)=>{'],
     '__opp?.men?.filter(ee=>ee.link).map((ee,te)=>m.jsx("line",'
     '{className:"wlf-splan__opplink",x1:ee.x,y1:ee.y,x2:ee.link.x,'
     'y2:ee.link.y},`opp-link-${te}`)),'
     'ce.length>=2&&ce.map((ee,te)=>{', 1],
    # A5 suprime theirs genérico com overlay ligado
    [['e.theirs?.map((ee,te)=>{const ge=j(te);'],
     '(!__opp?.men?.length&&e.theirs)?.map((ee,te)=>{const ge=j(te);', 1],
    # A6 discos do adversário antes da bola (depois dos nossos)
    [['Y&&m.jsx("span",{className:`wlf-draw__magnet wlf-draw__ball'],
     '__opp?.men?.map((ee,te)=>m.jsxs("span",'
     '{className:`wlf-splan__opp is-${ee.kind}`,style:V(ee),'
     '"aria-hidden":!0,children:[ee.n??ee.badge,'
     'm.jsx("span",{className:"wlf-splan__oppbadge",children:ee.badge}),'
     'ee.tag&&m.jsx("span",{className:"wlf-splan__opptag",'
     'children:ee.tag})]},`opp-${te}`)),'
     'Y&&m.jsx("span",{className:`wlf-draw__magnet wlf-draw__ball', 1],
    # A7 estado + info memoizada no RZn
    [['[v,k]=J.useState(null),A=e.find(xe=>xe.id===c)'],
     '[v,k]=J.useState(null),[__showOpp,__setShowOpp]=J.useState(!0),'
     '__oppInfo=J.useMemo(()=>__wlfOppInfo(),[]),'
     'A=e.find(xe=>xe.id===c)', 1],
    # A8 calcula __opp antes do return do RZn
    [['return m.jsxs("div",{className:"wlf-splan",'
      '"data-guide-subpage":"tactics_setpieces"'],
     'const __opp=A&&A.situation==="cornerFor"&&X?'
     '(()=>{const __o=__wlfOppBuild(X,Q,A.roles,t,ae,__oppInfo,'
     'r?.(A.id)??1,__showOpp);'
     'return __o?{...__o,onToggle:()=>__setShowOpp(!__showOpp)}:null})():null;'
     'return m.jsxs("div",{className:"wlf-splan",'
     '"data-guide-subpage":"tactics_setpieces"', 1],
    # A9 passa opp ao ULa
    [['onClickMan:Y'], 'onClickMan:Y,opp:__opp', 1],
]

ADVERSARIO_CSS = r'''
/* v30 frente A: adversario na area (overlay do desenhador de escanteio).
   Discos azuis sem pointer-events: arrasto dos nossos intacto. */
.wlf-splan__opp{
  position:absolute;transform:translate(-50%,-50%);
  width:26px;height:26px;border-radius:50%;
  display:grid;place-items:center;
  background:#1d4ed8;color:#fff;
  font:800 11px/1 var(--font-sans);font-variant-numeric:tabular-nums;
  border:2px solid #dbeafe;
  box-shadow:0 1px 4px rgba(2,6,23,.55);
  pointer-events:none;z-index:4;opacity:.96;
}
.wlf-splan__opp.is-zonal{background:#2563eb}
.wlf-splan__opp.is-man{background:#1e3a8a}
.wlf-splan__opp.is-gk{background:#0f766e}
.wlf-splan__opp.is-short,.wlf-splan__opp.is-outlet{
  background:#334155;width:22px;height:22px;font-size:10px;opacity:.88;
}
.wlf-splan__oppbadge{
  position:absolute;right:-6px;top:-6px;
  min-width:13px;height:13px;padding:0 2px;border-radius:999px;
  display:grid;place-items:center;
  background:#eff6ff;color:#1d4ed8;border:1px solid #93c5fd;
  font:800 8px/1 var(--font-sans);pointer-events:none;
}
.wlf-splan__opptag{
  position:absolute;left:50%;top:calc(100% + 1px);
  transform:translateX(-50%);
  padding:1px 3px;border-radius:3px;white-space:nowrap;
  background:rgba(15,23,42,.82);color:#fff;
  font:700 8px/1.25 var(--font-sans);pointer-events:none;
}
.wlf-splan__opplink{
  stroke:#60a5fa;stroke-width:.55;stroke-dasharray:1.6 1.2;
  opacity:.85;pointer-events:none;
}
.wlf-splan__oppchip{
  position:absolute;top:6px;z-index:6;
  max-width:168px;padding:5px 7px;border-radius:8px;text-align:left;
  background:rgba(15,23,42,.84);color:#fff;
  border:1px solid rgba(147,197,253,.75);
  font:800 10px/1.25 var(--font-sans);cursor:pointer;
  touch-action:manipulation;
}
.wlf-splan__oppchip.is-left{left:6px}
.wlf-splan__oppchip.is-right{right:6px}
.wlf-splan__oppchip small{
  display:block;font-weight:600;font-size:9px;opacity:.85;
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis;
}
@media (orientation:landscape) and (max-height:560px){
  .wlf-splan__opp{width:24px;height:24px;font-size:10px}
  .wlf-splan__opp.is-short,.wlf-splan__opp.is-outlet{
    width:20px;height:20px;font-size:9px}
  .wlf-splan__oppchip{padding:6px;font-size:9.5px;max-width:132px;min-height:36px}
}
'''


def aplicar(text):
    """Aplica ADVERSARIO_PATCHES como o patch_main da v29 (idempotente)."""
    for olds, new, want in ADVERSARIO_PATCHES:
        if text.count(new) == want:
            continue
        found = [old for old in olds if text.count(old) == want]
        if len(found) != 1:
            raise SystemExit(
                f'ancora esperada {want}x, achou '
                f'{[text.count(o) for o in olds]}: {olds[0][:70]}...')
        text = text.replace(found[0], new)
    return text

MAIN_PATCHES = MAIN_PATCHES + POSICAO_PATCHES + ADVERSARIO_PATCHES
MOBILE_CSS = MOBILE_CSS + ADVERSARIO_CSS

# ---- v31 area ampliada + discos menores + escora-zona ----
#!/usr/bin/env python3
"""WLF v31 — AREA DO ESCANTEIO AMPLIADA no desenhador de bola parada.

Patrick: jogadores ja aparecem, mas tudo junto, bolinha gordinha grudada.
Correcao (so shell mobile paisagem baixa; desktop intacto):
  - Vista ampliada padrao no escanteio ofensivo: o painel do campo cobre
    lista+campo (FUNCOES continua visivel a direita) e o board e recortado
    por transform scale(1.12) ancorado no lado da bola: largura util
    ~540px em 844x390, visivel y<~34 (grande area + borda/SOBRA), bola e
    batedor dentro do recorte. Botao "Campo inteiro"/"Ampliar area" alterna.
  - Arrasto mapeia certo nos dois modos: F() do ULa usa
    getBoundingClientRect() do campo, que ja inclui o transform — a
    posicao gravada e a real do board (x 0..90, y 0..120), sem conversao
    nova. Teste unitario prova a inversa zoom<->campo.
  - Quem fica fora do recorte (REST, saida do adversario) vira indicador
    "v Nome" na borda inferior, na posicao x real mapeada.
  - Discos menores: puck 38->30px (28 no zoom, ~31px visual), adversario
    24->20px, nome menor. Espacamento entre centros ~2x o da v30.

Integrar DEPOIS da v30 (usa __opp). Sem formato de save novo.
"""

_HELPER = r'''
const __wlfZoomS=1.12;
const __wlfZoomMobile=()=>{try{return window.matchMedia(
"(orientation:landscape) and (max-height:560px)").matches}catch{return!1}};
const __wlfZoomDefault=(half,ball)=>half==="top"&&!!ball&&ball.y<=6&&
__wlfZoomMobile();
const __wlfZoomTx=ball=>ball&&ball.x<45?0:-12;
const __wlfZoomX=(x,ball)=>__wlfZoomTx(ball)+__wlfZoomS*(5+x);
'''

_ULA_SIG = ('function ULa({board:e,onChange:a,men:t,kit:o,cloth:n,tool:r,half:i,'
            'ballWays:s=2,lockedBall:l=!1,lockedPlayers:c,carrierIndex:d=-1,'
            'gluePlayerToBall:u=-1,constrainBall:f,reachRadius:h,'
            'zoneHighlight:p,allowKeeperPass:y=!1,allowKeeperRun:g=!1,'
            'defRoles:b,onClickMan:_')

_STATE_OLD = ('const v=J.useRef(null),[k,A]=J.useState(null),'
              '[C,E]=J.useState(-1),[I,T]=J.useState(null);')
_STATE_NEW = ('const v=J.useRef(null),[k,A]=J.useState(null),'
              '[C,E]=J.useState(-1),[I,T]=J.useState(null),'
              '[__zoom,__setZoom]=J.useState(()=>__wlfZoomDefault(i,e.ball));'
              'J.useEffect(()=>{const el=v.current?.closest?.('
              '".wlf-splan__board");el?.classList.toggle("is-zoom",__zoom);'
              'return()=>el?.classList.remove("is-zoom")},[__zoom]);')

_RETURN_OLD = ('return m.jsx("div",{className:"wlf-splan__pitch",'
               'children:m.jsx("div",{className:i==="full"'
               '?"wlf-splan__half is-full":i==="top"'
               '?"wlf-splan__half is-top":"wlf-splan__half is-bottom",'
               'children:m.jsx(lO,')
_RETURN_NEW = (
    'const __zoomBtn=i==="top"&&__wlfZoomMobile()?m.jsx("button",'
    '{type:"button",className:"wlf-splan__zoomtog",'
    'title:__zoom?"Voltar ao campo inteiro":"Ampliar a área do escanteio",'
    'onPointerDown:ee=>ee.stopPropagation(),'
    'onClick:()=>__setZoom(!__zoom),'
    'children:__zoom?"Campo inteiro":"Ampliar área"}):null,'
    '__zoomInds=__zoom?[...e.ours.map((ee,te)=>ee.y>36&&t[te]?.name?'
    '{x:ee.x,label:"↓ "+t[te].name,kind:"ours"}:null),'
    '...(__opp?.men??[]).map(ee=>ee.y>36?'
    '{x:ee.x,label:"↓ "+(ee.tag??("ADV "+(ee.n??ee.badge))),kind:"opp"}:null)]'
    '.filter(Boolean).map((ee,te)=>m.jsx("span",'
    '{className:`wlf-splan__zoomind is-${ee.kind}`,'
    'style:{left:`${__wlfZoomX(ee.x,e.ball)}%`},children:ee.label},'
    '`zoomind-${te}`)):[];'
    'return m.jsxs("div",{className:"wlf-splan__pitch",'
    'children:[m.jsx("div",{className:(i==="full"'
    '?"wlf-splan__half is-full":i==="top"'
    '?"wlf-splan__half is-top":"wlf-splan__half is-bottom")'
    '+(__zoom?" is-zoom":""),'
    'style:{"--wlf-zoom-tx":`${__wlfZoomTx(e.ball)}%`},'
    'children:m.jsx(lO,')

_END_OLD = '})})})})}const Dda='
_END_NEW = '})})}),__zoomBtn,__zoomInds]})}const Dda='

ZOOM_PATCHES = [
    [[_ULA_SIG], _HELPER + _ULA_SIG, 1],
    [[_STATE_OLD], _STATE_NEW, 1],
    [[_RETURN_OLD], _RETURN_NEW, 1],
    [[_END_OLD], _END_NEW, 1],
]

ZOOM_CSS = r'''
/* v31: area do escanteio ampliada + discos menores (mobile paisagem baixa).
   Zoom: painel do campo cobre lista+campo (FUNCOES visivel a direita),
   board recortado scale(1.12) ancorado no lado da bola via --wlf-zoom-tx.
   F() usa o rect transformado: arrasto grava posicao real. */
@media (orientation:landscape) and (max-height:560px){
  .wlf-mobile .wlf-splan{position:relative}
  .wlf-mobile .wlf-splan__pitch{position:relative}
  .wlf-mobile .wlf-splan__board.is-zoom{
    position:absolute;top:0;bottom:0;left:0;
    right:calc(258px + var(--gap-section,6px));z-index:30;
  }
  .wlf-mobile .wlf-splan__half.is-zoom{width:100%;height:100%}
  .wlf-mobile .wlf-splan__half.is-zoom>.wlf-board{
    transform:translateX(var(--wlf-zoom-tx,0%)) scale(1.12);
    transform-origin:top left;
  }
  /* chip do adversario dentro do campo transformado: volta p/ dentro */
  .wlf-mobile .wlf-splan__half.is-zoom .wlf-splan__oppchip{
    top:8px;transform:scale(.92);
  }
  .wlf-mobile .wlf-splan__half.is-zoom .wlf-splan__oppchip.is-left{
    left:9%;transform-origin:top left;
  }
  .wlf-mobile .wlf-splan__half.is-zoom .wlf-splan__oppchip.is-right{
    right:8%;transform-origin:top right;
  }
  .wlf-mobile .wlf-splan__zoomtog{
    position:absolute;right:8px;bottom:8px;z-index:40;
    min-height:36px;padding:6px 12px;border-radius:999px;
    background:rgba(15,23,42,.88);color:#fff;
    border:1px solid rgba(147,197,253,.8);
    font:800 11px/1 var(--font-sans);cursor:pointer;
    touch-action:manipulation;
  }
  .wlf-mobile .wlf-splan__zoomind{
    position:absolute;bottom:8px;z-index:39;transform:translateX(-50%);
    padding:3px 7px;border-radius:999px;white-space:nowrap;
    background:rgba(15,23,42,.85);color:#fff;
    font:700 9.5px/1.25 var(--font-sans);pointer-events:none;
  }
  .wlf-mobile .wlf-splan__zoomind.is-opp{
    background:rgba(30,58,138,.88);
  }
  /* discos menores no desenhador inteiro (zoom e campo inteiro) */
  .wlf-mobile .wlf-splan__pitch .wlf-puck{width:30px;height:34px}
  .wlf-mobile .wlf-splan__pitch .wlf-puck__face{
    width:30px;height:30px;font-size:11.5px;
  }
  .wlf-mobile .wlf-splan__pitch .wlf-splan__tag{
    font-size:8.5px;max-width:46px;
  }
  .wlf-mobile .wlf-splan__pitch .wlf-splan__opp{
    width:20px;height:20px;font-size:9.5px;border-width:1.5px;
  }
  .wlf-mobile .wlf-splan__pitch .wlf-splan__opp.is-short,
  .wlf-mobile .wlf-splan__pitch .wlf-splan__opp.is-outlet{
    width:18px;height:18px;font-size:9px;
  }
  /* no zoom o board escala 1.12: disco um pouco menor p/ ~31px visual */
  .wlf-mobile .wlf-splan__half.is-zoom .wlf-puck{width:28px;height:32px}
  .wlf-mobile .wlf-splan__half.is-zoom .wlf-puck__face{
    width:28px;height:28px;font-size:11px;
  }
  .wlf-mobile .wlf-splan__half.is-zoom .wlf-splan__tag{
    font-size:8px;max-width:52px;
  }
}
'''


def aplicar(text):
    for olds, new, want in ZOOM_PATCHES:
        if text.count(new) == want:
            continue
        found = [old for old in olds if text.count(old) == want]
        if len(found) != 1:
            raise SystemExit(
                f'ancora esperada {want}x, achou '
                f'{[text.count(o) for o in olds]}: {olds[0][:70]}...')
        text = text.replace(found[0], new)
    return text

#!/usr/bin/env python3
"""WLF v31 frente ESCORA-ZONA — escorar para uma AREA, nao para um nome.

Patrick: ESCORAR e para uma zona onde aliados esperam; ele escolhe/marca a
zona (presets ou arrastando no campinho ampliado), quem estiver nela ataca
o desvio. Precisao nao e 100%: depende de cabeceio/impulsao/disputa.

Motor (intentHeader): ja modela alvo + erro angular gaussiano
sigma=.06+(1-heading)*.14+(1-known)*.10 rad. Adaptacao: plan.intentZone
{x,y} (coords do board) vira alvo {d,o} na leitura (Yre), atravessa o
registro (reg) e o intentHeader mira o CENTRO DA ZONA com o mesmo ruido;
o aliado mais perto da zona e quem ataca o desvio (registerKick/noTouch).
Save antigo com intentTo (companheiro nomeado) continua funcionando:
zona ausente -> comportamento anterior; na tela, a zona aparece sobre o
companheiro antigo ate ele escolher uma zona (ai intentTo e limpo).

Dispersao honesta na tela: elipse = sigma do motor (distancia escorador->
zona x sigma angular; heading aproximado pelo aerial, que e o atributo
exposto na tela) e rotulo "±Xm · ~Y%" com Y = P(ganhar a disputa, aerial+
forca vs melhor marcador) x P(bola cair a <=2,2m do centro). Estimativa,
rotulada como tal; nao promete precisao que o motor nao entrega.

Integrar DEPOIS de adversario+zoom (usa __opp/__oppInfo). Sem save novo
alem do campo intentZone no plano (JSON generico; whitelists da UI
atualizadas: snapshot/undo/copia/leitura).
"""

_HELPER = r'''
const __wlfFlickPresets=s=>[
{id:"segundo-pau",label:"Segundo pau",x:45-8*s,y:9},
{id:"penalti",label:"Marca do pênalti",x:45,y:12.6},
{id:"pequena",label:"Entrada da pequena área",x:45,y:6},
{id:"borda",label:"Borda da área",x:45,y:19},
{id:"primeiro-pau",label:"Primeiro pau",x:45+10*s,y:7}];
const __wlfFlickPresetId=(zone,side)=>{
if(!zone)return"";
const p=__wlfFlickPresets(side).find(p=>
Math.abs(p.x-zone.x)<=1.5&&Math.abs(p.y-zone.y)<=1.5);
return p?p.id:"livre";};
const __wlfFlickCalc=(atk,zone,heading,strength,known,oppBest)=>{
const dx=(zone.x-atk.x)/90*68,dy=(zone.y-atk.y)/120*105,
dist=Math.max(1,Math.hypot(dx,dy)),
sigmaAng=.06+(1-heading)*.14+(1-known)*.10,
sigmaM=dist*sigmaAng,
clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),
win=1/(1+Math.exp(-(((heading+strength)/2-oppBest)*4))),
inZone=1-Math.exp(-(2.2*2.2)/(2*sigmaM*sigmaM));
return{dist,sigmaM,rx:clamp(sigmaM/68*90,2.5,14),
ry:clamp(sigmaM/105*120,2.5,14),win,inZone,
quality:Math.round(win*inZone*100)};};
'''

_ESCORA_OLD = (
    'const __escoraRow=m.jsxs("div",{className:"wlf-splan__rolerow",'
    'children:[m.jsx("span",{className:"wlf-splan__rolelabel",'
    'children:"ESCORA PRA"}),m.jsx(_n,{label:w("splan.intent.to"),compact:!0,'
    'value:A?.intentTo?String(A.intentTo):"",options:[{id:"",label:"—"},'
    '...t.slice(1).map((__xe,__We)=>({id:String(__We+1),label:le(__We+1)}))'
    '.filter(__xe=>{const __slot=Number(__xe.id);'
    'return __slot!==ae&&__roleSlots[__slot]!=="attack"'
    '&&__roleSlots[__slot]!=="attack2"})],'
    'onChange:__val=>{if(!A)return;const __slot=Number(__val)||0;'
    'let __bd=__slot?__posBoard(__slot,__posFor("escora",0)):null;'
    'const __atk=__slotsOf("attack")[0];'
    'if(__slot&&!A.intent&&__atk&&__atk!==__slot)'
    '__bd=__posBoard(__atk,__posFor("attack",0,"flick"),__bd??X)??__bd;'
    'N({...A,...(__bd?{board:__bd}:{}),intentTo:__slot||void 0,'
    '...(__val&&!A.intent?{intent:"flick"}:{})})}})]},"escora");')

_ESCORA_NEW = (
    'const __escoraSide=(X?.ball?.x??89)>=45?1:-1,'
    '__escoraRow=m.jsxs("div",{className:"wlf-splan__rolerow",'
    'children:[m.jsx("span",{className:"wlf-splan__rolelabel",'
    'children:"ESCORAR PARA"}),m.jsx(_n,{label:"Zona da escorada",compact:!0,'
    'value:A?.intentZone?__wlfFlickPresetId(A.intentZone,__escoraSide)'
    ':A?.intentTo?"legado":"",'
    'options:[{id:"",label:"—"},'
    '...__wlfFlickPresets(__escoraSide).map(__p=>({id:__p.id,label:__p.label})),'
    '{id:"livre",label:"Zona livre (arrastar no campo)"},'
    '...(A?.intentTo&&!A?.intentZone'
    '?[{id:"legado",label:"Companheiro (plano antigo)"}]:[])],'
    'onChange:__val=>{if(!A||__val==="legado")return;'
    'if(!__val){N({...A,intentZone:void 0,intentTo:void 0});return}'
    'const __p=__wlfFlickPresets(__escoraSide).find(__q=>__q.id===__val),'
    '__zone=__p?{x:__p.x,y:__p.y}:A.intentZone??{x:45-8*__escoraSide,y:9},'
    '__atk=__slotsOf("attack")[0];'
    'let __bd=null;'
    'if(!A.intent&&__atk)__bd=__posBoard(__atk,__posFor("attack",0,"flick"));'
    'N({...A,...(__bd?{board:__bd}:{}),intentZone:__zone,intentTo:void 0,'
    '...(!A.intent?{intent:"flick"}:{})})}})]},"escora");')

_FLICK_CALC = (
    'const __flick=(()=>{if(!A||!X||!t5(A.situation)||'
    '(A.intent!=="flick"&&A.intent!=="mixed"))return null;'
    'const __atk=(A.roles??[]).indexOf("attack");if(__atk<=0)return null;'
    'const __zone=A.intentZone??(A.intentTo&&X.ours[A.intentTo]'
    '?{x:X.ours[A.intentTo].x,y:X.ours[A.intentTo].y}:null);'
    'if(!__zone)return null;'
    'const __n=t[__atk]?.n,'
    '__head=__oppInfo?.ownAerial?.[__n]??.65,'
    '__str=__oppInfo?.ownStrength?.[__n]??.65,'
    '__known=Math.max(0,Math.min(1,r?.(A.id)??1)),'
    '__oppBest=__oppInfo?.defs?.length?__oppInfo.defs[0].score/2:.65,'
    '__c=__wlfFlickCalc(X.ours[__atk],__zone,__head,__str,__known,__oppBest);'
    'return{...__zone,atk:X.ours[__atk],rx:__c.rx,ry:__c.ry,'
    'label:`ZONA DA ESCORA ±${__c.sigmaM.toFixed(1).replace(".",",")}m'
    ' · ~${__c.quality}%`,'
    'sub:`estimativa · disputa ${__c.win>=.6?"favorável"'
    ':__c.win>=.45?"equilibrada":"difícil"} · arraste a zona`,'
    'onMove:__pt=>N({...A,intentZone:{'
    'x:Math.max(8,Math.min(82,Math.round(__pt.x*10)/10)),'
    'y:Math.max(3,Math.min(30,Math.round(__pt.y*10)/10))},'
    'intentTo:void 0,intent:A.intent??"flick"})};})();')

ESCORA_PATCHES = [
    # E1 helper antes do __wlfOppInfo
    [['const __wlfOppInfo=()=>{'], _HELPER + 'const __wlfOppInfo=()=>{', 1],
    # E2 ownStrength no oppInfo
    [['ownAerial[p.number]=at(p).aerial??.5;'],
     'ownAerial[p.number]=at(p).aerial??.5;'
     'ownStrength[p.number]=at(p).strength??.5;', 1],
    [['const ownAerial={};'], 'const ownAerial={},ownStrength={};', 1],
    [['outlet:fw?{n:fw.n}:null,ownAerial};'],
     'outlet:fw?{n:fw.n}:null,ownAerial,ownStrength};', 1],
    # E3 prop flick no ULa + ref de arrasto da zona
    [['onClickMan:_,opp:__opp'], 'onClickMan:_,opp:__opp,flick:__flick', 1],
    [['[__zoom,__setZoom]=J.useState(()=>__wlfZoomDefault(i,e.ball));'],
     '[__zoom,__setZoom]=J.useState(()=>__wlfZoomDefault(i,e.ball)),'
     '__flickDrag=J.useRef(!1);', 1],
    # E4 elipse + linha escorador->zona no svg
    [['__opp?.men?.filter(ee=>ee.link).map((ee,te)=>'],
     '__flick&&m.jsxs("g",{className:"wlf-splan__flickzone",'
     'pointerEvents:"none",children:['
     'm.jsx("ellipse",{cx:__flick.x,cy:__flick.y,rx:__flick.rx,ry:__flick.ry}),'
     'm.jsx("line",{x1:__flick.atk.x,y1:__flick.atk.y,'
     'x2:__flick.x,y2:__flick.y})]}),'
     '__opp?.men?.filter(ee=>ee.link).map((ee,te)=>', 1],
    # E5 rotulo + alca arrastavel da zona (antes dos discos do adversario)
    [['__opp?.men?.map((ee,te)=>m.jsxs("span",{className:`wlf-splan__opp'],
     '__flick&&m.jsxs("span",{className:"wlf-splan__flicktag",'
     'style:V(__flick),title:"Zona da escorada — arraste para posicionar. "'
     '+__flick.sub,onPointerDown:ee=>{ee.stopPropagation();'
     'ee.currentTarget.setPointerCapture?.(ee.pointerId);'
     '__flickDrag.current=!0},'
     'onPointerMove:ee=>{__flickDrag.current&&__flick.onMove?.(F(ee))},'
     'onPointerUp:()=>{__flickDrag.current=!1},'
     'onPointerCancel:()=>{__flickDrag.current=!1},'
     'children:[__flick.label,m.jsx("small",{children:__flick.sub})]}),'
     '__opp?.men?.map((ee,te)=>m.jsxs("span",{className:`wlf-splan__opp', 1],
    # E6 calcula __flick no RZn e passa ao ULa
    [['const __opp=A&&A.situation==="cornerFor"&&X?'],
     _FLICK_CALC + 'const __opp=A&&A.situation==="cornerFor"&&X?', 1],
    [['onClickMan:Y,opp:__opp'], 'onClickMan:Y,opp:__opp,flick:__flick', 1],
    # E7 seletor ESCORAR PARA (zona) no lugar de ESCORA PRA (nome)
    [[_ESCORA_OLD], _ESCORA_NEW, 1],
    # E8 whitelists da UI: snapshot, undo, copia, leitura Q
    [['...xe.intent?{intent:xe.intent,intentTo:xe.intentTo}:{},'
      '...xe.customKicker?{customKicker:!0}:{}}),F='],
     '...xe.intent?{intent:xe.intent,intentTo:xe.intentTo,'
     'intentZone:xe.intentZone}:{},'
     '...xe.customKicker?{customKicker:!0}:{}}),F=', 1],
    [['intent:xe.intent,intentTo:xe.intentTo};'],
     'intent:xe.intent,intentTo:xe.intentTo,intentZone:xe.intentZone};', 1],
    [['...A.intent?{intent:A.intent,intentTo:A.intentTo}:{},'
      '...A.customKicker?{customKicker:!0}:{}};a([...e,xe])'],
     '...A.intent?{intent:A.intent,intentTo:A.intentTo,'
     'intentZone:A.intentZone}:{},'
     '...A.customKicker?{customKicker:!0}:{}};a([...e,xe])', 1],
    [['Q=A&&X?Yre({situation:A.situation,board:X,roles:A.roles,'
      'intent:A.intent,intentTo:A.intentTo}):null'],
     'Q=A&&X?Yre({situation:A.situation,board:X,roles:A.roles,'
     'intent:A.intent,intentTo:A.intentTo,intentZone:A.intentZone}):null', 1],
    # E9 leitura Yre: zona vira {d,o} no homem do ATACAR
    [['ai>0&&(d[ai].intent=e.intent,'
      'e.intentTo>0&&e.intentTo!==ai&&(d[ai].intentTo=e.intentTo))'],
     'ai>0&&(d[ai].intent=e.intent,'
     'e.intentTo>0&&e.intentTo!==ai&&(d[ai].intentTo=e.intentTo),'
     'e.intentZone&&Number.isFinite(e.intentZone.x)'
     '&&(d[ai].intentZone=i(e.intentZone)))', 1],
    # E10 registro no motor
    [['reg:(p,role,known,restart,match,intent,intentTo)=>{'
      '__wlfAze.includes(role)||role==="attack2"||role==="decoy2"'
      '?info.set(p,{role,known:clamp(known,0,1),restart,at:match.t,'
      '...(intent?{intent,intentTo}:{})}):info.delete(p)}'],
     'reg:(p,role,known,restart,match,intent,intentTo,intentZone)=>{'
      '__wlfAze.includes(role)||role==="attack2"||role==="decoy2"'
      '?info.set(p,{role,known:clamp(known,0,1),restart,at:match.t,'
      '...(intent?{intent,intentTo,intentZone}:{})}):info.delete(p)}', 1],
    [['__wlfSP.reg(E,I.role,1-k,a,e,I.intent,I.intentTo)'],
     '__wlfSP.reg(E,I.role,1-k,a,e,I.intent,I.intentTo,I.intentZone)', 1],
    # E11 intentHeader mira a zona (legado intentTo intacto sem zona)
    [['const rec=i.intentTo?e.teams[a.side].onPitch.find('
      'p=>p.id===i.intentTo||e.teams[a.side].planKey(p)===i.intentTo):null;'
      'let flick=i.intent==="flick";'],
     'const rec=i.intentTo?e.teams[a.side].onPitch.find('
     'p=>p.id===i.intentTo||e.teams[a.side].planKey(p)===i.intentTo):null,'
     'zt=i.intentZone?{x:s-(s>52.5?1:-1)*i.intentZone.d,'
     'y:Ce+i.intentZone.o*(Math.sign(e.ball.y-Ce)||Math.sign(a.y-Ce)||1)}:null,'
     'zrec=zt?e.teams[a.side].onPitch.filter(p=>p!==a&&!p.sentOff)'
     '.sort((p,q)=>dist(p,zt)-dist(q,zt))[0]??null:null,'
     'recEff=zt?zrec:rec;let flick=i.intent==="flick";', 1],
    [['press=Math.min(press,dist(d,a));rec&&(free=Math.min(free,dist(d,rec)))}'
      'flick=!!rec&&'],
     'press=Math.min(press,dist(d,a));'
     '(zt||recEff)&&(free=Math.min(free,dist(d,zt??recEff)))}'
     'flick=!!(zt||recEff)&&', 1],
    [['if(flick&&(!rec||rec.sentOff||rec.injured))return!1;'],
     'if(flick&&!zt&&(!rec||rec.sentOff||rec.injured))return!1;', 1],
    [['to:rec?rec.id:null});if(flick){const tx=rec.x+rec.vx*.35,'
      'ty=rec.y+rec.vy*.35,'],
     'to:recEff?recEff.id:null});if(flick){'
     'const tx=zt?zt.x:rec.x+rec.vx*.35,ty=zt?zt.y:rec.y+rec.vy*.35,', 1],
    [['e.registerKick(a,"HEADER",rec,tx,ty);'
      'a.setAct(xa.HEADER,tS,ang);rec.noTouchT=0;return!0}'],
     'e.registerKick(a,"HEADER",recEff,tx,ty);'
     'a.setAct(xa.HEADER,tS,ang);recEff&&(recEff.noTouchT=0);return!0}', 1],
    # E12 familiaridade/complexidade contam a zona como contavam o nome
    [['+ (plan?.intentTo ? .8 : 0)'],
     '+ ((plan?.intentTo || plan?.intentZone) ? .8 : 0)', 1],
    [['|| (plan?.intent && plan?.intentTo)) cp += .5;'],
     '|| (plan?.intent && (plan?.intentTo || plan?.intentZone))) cp += .5;', 1],
    [['if ((old.intentTo ?? 0) !== (plan.intentTo ?? 0)) retention *= .65;'],
     'if ((old.intentTo ?? 0) !== (plan.intentTo ?? 0) || '
     'JSON.stringify(old.intentZone ?? null) !== '
     'JSON.stringify(plan.intentZone ?? null)) retention *= .65;', 1],
]

ESCORA_CSS = r'''
/* v31 escora-zona: elipse de dispersao + rotulo arrastavel da zona. */
.wlf-splan__flickzone ellipse{
  fill:rgba(74,222,128,.20);stroke:#4ade80;stroke-width:.55;
  stroke-dasharray:1.8 1.2;
}
.wlf-splan__flickzone line{
  stroke:#4ade80;stroke-width:.5;stroke-dasharray:1.6 1.2;opacity:.8;
}
.wlf-splan__flicktag{
  position:absolute;transform:translate(-50%,-130%);z-index:7;
  padding:4px 7px;border-radius:8px;text-align:center;white-space:nowrap;
  background:rgba(5,46,22,.88);color:#dcfce7;
  border:1px solid rgba(74,222,128,.85);
  font:800 9.5px/1.25 var(--font-sans);cursor:grab;touch-action:none;
}
.wlf-splan__flicktag small{
  display:block;font-weight:600;font-size:8.5px;opacity:.88;
}
@media (orientation:landscape) and (max-height:560px){
  .wlf-mobile .wlf-splan__flicktag{font-size:9px;padding:5px 7px}
  .wlf-mobile .wlf-splan__half.is-zoom .wlf-splan__flicktag{
    transform:translate(-50%,-130%) scale(.92);
  }
}
'''


def aplicar(text):
    for olds, new, want in ESCORA_PATCHES:
        if text.count(new) == want:
            continue
        found = [old for old in olds if text.count(old) == want]
        if len(found) != 1:
            raise SystemExit(
                f'ancora esperada {want}x, achou '
                f'{[text.count(o) for o in olds]}: {olds[0][:70]}...')
        text = text.replace(found[0], new)
    return text

MAIN_PATCHES = MAIN_PATCHES + ZOOM_PATCHES + ESCORA_PATCHES
MOBILE_CSS = MOBILE_CSS + ZOOM_CSS + ESCORA_CSS

# ---- v32 guardas: causa A5 false?.map + zoom/escora defensivos ----
#!/usr/bin/env python3
"""WLF v32 — frente-zoom: causa provada do boundary + guardas defensivas.

CAUSA PROVADA (fora da frente-zoom, achada ao exercitar o escanteio):
a expressao da v30 A5 `(!__opp?.men?.length&&e.theirs)?.map(...)`
lanca TypeError sempre que o overlay do adversario esta ligado
(men.length>0): `!length` e false, `false&&e.theirs` e false, e
`false?.map` NAO e undefined — ?. so guarda null/undefined, entao
chama undefined como funcao. Escanteio ofensivo (cornerFor, overlay
ligado por padrao) cai no error boundary em qualquer tela, mobile ou
desktop, com ou sem zoom. Correcao minima abaixo (ternario). O
coordenador deve conferir se outra frente ja incluiu esta mesma
correcao antes de integrar (ancora unica; aplicar() e idempotente,
mas duas copias na lista sao desnecessarias).

Guardas da frente-zoom sobre a v31 (sem feature nova):

Base: main ja com v31 aplicada (ancoras conferidas 1x no main v31
reproduzido dos originais; ver auditoria.md). Integrar DEPOIS da v31:
    MAIN_PATCHES = MAIN_PATCHES + ZOOM32_PATCHES
    MOBILE_CSS = MOBILE_CSS + ZOOM32_CSS   (vazio: nenhum CSS novo)
Sem formato de save novo. Nao muda o zoom valido (escanteio/falta
ofensiva mobile): mesmo default, mesmo botao, mesmos indicadores.

O que corrige (bug provado no teste-zoom-v32.mjs):
  - Vazamento de estado: __zoom e estado do ULa e sobrevive a troca de
    plano/situacao na mesma instancia. Abrir escanteio ofensivo (zoom
    ligado) e trocar para escanteio/falta defensiva (half="bottom") ou
    plano de momento (half="full") mantinha indicadores "v nome",
    classe is-zoom no half e is-zoom no .wlf-splan__board (board
    absoluto cobrindo a lista) numa tela sem botao para desligar.
    Agora tudo e gated por __zoomOn = __zoom && half==="top", e o
    efeito depende de [__zoom, half] para limpar a classe ao trocar.

Guardas (removem a frente-zoom como primeira a cair em dado malformado
que o ULa original/v30 tambem nao tolera; nao consertam dado invalido):
  - board/ball ausentes no inicializador, no style e nos indicadores
    (e?.ball); ours ausente vira [] nos indicadores.
  - entrada null/sem x finito em ours ou opp.men e ignorada nos
    indicadores; men ausente nao derruba o indicador (t?.[te]);
    opp.men nao-array vira [].
  - efeito: el?.classList?.toggle/remove (ref/ancestral sem classList
    nao derruba o commit).
"""

ZOOM32_PATCHES = [
    # CAUSA PROVADA (v30 A5): false?.map lanca com overlay ligado
    [['(!__opp?.men?.length&&e.theirs)?.map'],
     '(__opp?.men?.length?[]:e.theirs)?.map', 1],
    # inicializador: board ausente nao derruba no zoom (original cai depois)
    [['J.useState(()=>__wlfZoomDefault(i,e.ball))'],
     'J.useState(()=>__wlfZoomDefault(i,e?.ball))', 1],
    # efeito: so liga is-zoom no half de cima; limpa ao trocar de half
    [['el?.classList.toggle("is-zoom",__zoom);'
      'return()=>el?.classList.remove("is-zoom")},[__zoom])'],
     'el?.classList?.toggle("is-zoom",__zoom&&i==="top");'
     'return()=>el?.classList?.remove("is-zoom")},[__zoom,i])', 1],
    # __zoomOn: zoom efetivo (estado + half de cima)
    [['const __zoomBtn=i==="top"'],
     'const __zoomOn=__zoom&&i==="top",__zoomBtn=i==="top"', 1],
    # indicadores nossos: gated + guardas de dado
    [['__zoomInds=__zoom?[...e.ours.map((ee,te)=>ee.y>36&&t[te]?.name?'],
     '__zoomInds=__zoomOn?[...(e?.ours??[]).map((ee,te)=>'
     'ee&&Number.isFinite(ee.x)&&ee.y>36&&t?.[te]?.name?', 1],
    # indicadores do adversario: gated via __zoomOn + guardas de dado
    [['...(__opp?.men??[]).map(ee=>ee.y>36?'],
     '...(Array.isArray(__opp?.men)?__opp.men:[]).map(ee=>'
     'ee&&Number.isFinite(ee.x)&&ee.y>36?', 1],
    # classe is-zoom do half segue o zoom efetivo
    [['+(__zoom?" is-zoom":"")'], '+(__zoomOn?" is-zoom":"")', 1],
    # ball ausente no style/indicadores
    [['__wlfZoomTx(e.ball)'], '__wlfZoomTx(e?.ball)', 1],
    [['__wlfZoomX(ee.x,e.ball)'], '__wlfZoomX(ee.x,e?.ball)', 1],
]

ZOOM32_CSS = ""


def aplicar(text):
    for olds, new, want in ZOOM32_PATCHES:
        if text.count(new) == want:
            continue
        found = [old for old in olds if text.count(old) == want]
        if len(found) != 1:
            raise SystemExit(
                f'ancora esperada {want}x, achou '
                f'{[text.count(o) for o in olds]}: {olds[0][:70]}...')
        text = text.replace(found[0], new)
    return text

#!/usr/bin/env python3
"""WLF v32 frente ESCORA (defensiva) — guardas mínimas sobre a v31.

Base: main JÁ patchado pela v31 (âncoras são o texto v31, 1x cada;
integrar DEPOIS de ZOOM_PATCHES + ESCORA_PATCHES, ex.:
MAIN_PATCHES = MAIN_PATCHES + ESCORA_V32_PATCHES). Sem CSS novo, sem
entrada novo, sem formato de save novo, sem push/deploy aqui.

Bugs provados na v31 (ver auditoria.md + teste.py, que exercita o
código extraído do main v31 antes/depois):
  G1 loop ownStrength fora do for (p fora de escopo): __wlfOppInfo
     lançava ReferenceError capturado pelo try/catch e retornava null
     sempre — adversário genérico e estimativas no default.
  G2 __flick sem guarda de escorador/board: attack slot fora de
     X.ours (ou X.ours ausente) = TypeError no render do escanteio
     (error boundary); zona corrompida {x} sem y = elipse/rótulo NaN.
     Agora: posição/zona finitas ou null, try/catch de cinto, onMove
     ignora ponto não-finito. Plano antigo intentTo sem intentZone
     continua igual (zona sobre o companheiro).
  G3 __wlfFlickCalc: heading/strength/known/oppBest NaN (atributo
     faltante) gerava ±NaNm · ~NaN%; agora caem nos defaults.
  G4 __wlfFlickPresetId: zona corrompida vira "livre" explicitamente
     (null continua "").
  G5 seletor ESCORAR PARA: zona corrompida + intentTo mostra
     "legado" (com a opção presente) em vez de "livre"; escolher
     "livre" com zona corrompida grava zona padrão finita em vez de
     perpetuar {x} sem y e limpar o intentTo.
  G6 leitura Yre: intentZone exige x E y finitos (antes só x; y
     ausente virava d=0 silencioso).
  G7 motor intentHeader: intentZone exige d E o finitos; zona
     NaN/crua {x,y} gerava velocidade da bola NaN — agora cai no
     legado intentTo (ou sem flick, como antes da v31).
"""

_FLICK_OLD = (
    'const __flick=(()=>{if(!A||!X||!t5(A.situation)||'
    '(A.intent!=="flick"&&A.intent!=="mixed"))return null;'
    'const __atk=(A.roles??[]).indexOf("attack");if(__atk<=0)return null;'
    'const __zone=A.intentZone??(A.intentTo&&X.ours[A.intentTo]'
    '?{x:X.ours[A.intentTo].x,y:X.ours[A.intentTo].y}:null);'
    'if(!__zone)return null;'
    'const __n=t[__atk]?.n,'
    '__head=__oppInfo?.ownAerial?.[__n]??.65,'
    '__str=__oppInfo?.ownStrength?.[__n]??.65,'
    '__known=Math.max(0,Math.min(1,r?.(A.id)??1)),'
    '__oppBest=__oppInfo?.defs?.length?__oppInfo.defs[0].score/2:.65,'
    '__c=__wlfFlickCalc(X.ours[__atk],__zone,__head,__str,__known,__oppBest);'
    'return{...__zone,atk:X.ours[__atk],rx:__c.rx,ry:__c.ry,'
    'label:`ZONA DA ESCORA ±${__c.sigmaM.toFixed(1).replace(".",",")}m'
    ' · ~${__c.quality}%`,'
    'sub:`estimativa · disputa ${__c.win>=.6?"favorável"'
    ':__c.win>=.45?"equilibrada":"difícil"} · arraste a zona`,'
    'onMove:__pt=>N({...A,intentZone:{'
    'x:Math.max(8,Math.min(82,Math.round(__pt.x*10)/10)),'
    'y:Math.max(3,Math.min(30,Math.round(__pt.y*10)/10))},'
    'intentTo:void 0,intent:A.intent??"flick"})};})();')

_FLICK_NEW = (
    'const __flick=(()=>{try{if(!A||!X||!t5(A.situation)||'
    '(A.intent!=="flick"&&A.intent!=="mixed"))return null;'
    'const __atk=(A.roles??[]).indexOf("attack");if(__atk<=0)return null;'
    'const __atkPos=X.ours?.[__atk];'
    'if(!__atkPos||!Number.isFinite(__atkPos.x)'
    '||!Number.isFinite(__atkPos.y))return null;'
    'const __zoneOk=__z=>__z&&Number.isFinite(__z.x)'
    '&&Number.isFinite(__z.y)?{x:__z.x,y:__z.y}:null,'
    '__zone=__zoneOk(A.intentZone)'
    '??__zoneOk(A.intentTo?X.ours?.[A.intentTo]:null);'
    'if(!__zone)return null;'
    'const __n=t[__atk]?.n,'
    '__head=__oppInfo?.ownAerial?.[__n]??.65,'
    '__str=__oppInfo?.ownStrength?.[__n]??.65,'
    '__known=Math.max(0,Math.min(1,r?.(A.id)??1)),'
    '__oppBest=__oppInfo?.defs?.length?__oppInfo.defs[0].score/2:.65,'
    '__c=__wlfFlickCalc(__atkPos,__zone,__head,__str,__known,__oppBest);'
    'return{...__zone,atk:__atkPos,rx:__c.rx,ry:__c.ry,'
    'label:`ZONA DA ESCORA ±${__c.sigmaM.toFixed(1).replace(".",",")}m'
    ' · ~${__c.quality}%`,'
    'sub:`estimativa · disputa ${__c.win>=.6?"favorável"'
    ':__c.win>=.45?"equilibrada":"difícil"} · arraste a zona`,'
    'onMove:__pt=>{if(!__pt||!Number.isFinite(__pt.x)'
    '||!Number.isFinite(__pt.y))return;'
    'N({...A,intentZone:{'
    'x:Math.max(8,Math.min(82,Math.round(__pt.x*10)/10)),'
    'y:Math.max(3,Math.min(30,Math.round(__pt.y*10)/10))},'
    'intentTo:void 0,intent:A.intent??"flick"})}};'
    '}catch{return null}})();')

ESCORA_V32_PATCHES = [
    # G1 chaves no loop: ownStrength dentro do for/if
    [['if(p.number!=null)ownAerial[p.number]=at(p).aerial??.5;'
      'ownStrength[p.number]=at(p).strength??.5;'],
     'if(p.number!=null){ownAerial[p.number]=at(p).aerial??.5;'
     'ownStrength[p.number]=at(p).strength??.5}', 1],
    # G2 __flick defensivo (escorador/board/zona finitos + try/catch)
    [[_FLICK_OLD], _FLICK_NEW, 1],
    # G3 atributos nao-finitos caem nos defaults do calculo
    [['const __wlfFlickCalc=(atk,zone,heading,strength,known,oppBest)=>{\n'
      'const dx=(zone.x-atk.x)/90*68,dy=(zone.y-atk.y)/120*105,'],
     'const __wlfFlickCalc=(atk,zone,heading,strength,known,oppBest)=>{\n'
     'heading=Number.isFinite(heading)?heading:.65;'
     'strength=Number.isFinite(strength)?strength:.65;'
     'known=Number.isFinite(known)?known:1;'
     'oppBest=Number.isFinite(oppBest)?oppBest:.65;\n'
     'const dx=(zone.x-atk.x)/90*68,dy=(zone.y-atk.y)/120*105,', 1],
    # G4 preset de zona corrompida = livre (null continua "")
    [['if(!zone)return"";'],
     'if(!zone)return"";'
     'if(!Number.isFinite(zone.x)||!Number.isFinite(zone.y))'
     'return"livre";', 1],
    # G5 seletor: valor/opcao legado e onChange livre com zona sã
    [['value:A?.intentZone?__wlfFlickPresetId(A.intentZone,__escoraSide)'
      ':A?.intentTo?"legado":"",'],
     'value:A?.intentZone&&Number.isFinite(A.intentZone.x)'
     '&&Number.isFinite(A.intentZone.y)'
     '?__wlfFlickPresetId(A.intentZone,__escoraSide)'
     ':A?.intentTo?"legado":"",', 1],
    [['...(A?.intentTo&&!A?.intentZone'
      '?[{id:"legado",label:"Companheiro (plano antigo)"}]:[])'],
     '...(A?.intentTo&&!(A?.intentZone'
     '&&Number.isFinite(A.intentZone.x)'
     '&&Number.isFinite(A.intentZone.y))'
     '?[{id:"legado",label:"Companheiro (plano antigo)"}]:[])', 1],
    [['__zone=__p?{x:__p.x,y:__p.y}'
      ':A.intentZone??{x:45-8*__escoraSide,y:9},'],
     '__zone=__p?{x:__p.x,y:__p.y}'
     ':A.intentZone&&Number.isFinite(A.intentZone.x)'
     '&&Number.isFinite(A.intentZone.y)'
     '?{x:A.intentZone.x,y:A.intentZone.y}'
     ':{x:45-8*__escoraSide,y:9},', 1],
    # G6 leitura Yre exige x e y finitos
    [['e.intentZone&&Number.isFinite(e.intentZone.x)'
      '&&(d[ai].intentZone=i(e.intentZone))'],
     'e.intentZone&&Number.isFinite(e.intentZone.x)'
     '&&Number.isFinite(e.intentZone.y)'
     '&&(d[ai].intentZone=i(e.intentZone))', 1],
    # G7 motor exige d e o finitos (senao legado/sem flick)
    [['zt=i.intentZone?{x:s-(s>52.5?1:-1)*i.intentZone.d,'
      'y:Ce+i.intentZone.o*(Math.sign(e.ball.y-Ce)'
      '||Math.sign(a.y-Ce)||1)}:null,'],
     'zt=i.intentZone&&Number.isFinite(i.intentZone.d)'
     '&&Number.isFinite(i.intentZone.o)'
     '?{x:s-(s>52.5?1:-1)*i.intentZone.d,'
     'y:Ce+i.intentZone.o*(Math.sign(e.ball.y-Ce)'
     '||Math.sign(a.y-Ce)||1)}:null,', 1],
]

ESCORA_V32_CSS = ''  # nenhuma camada CSS nova


def aplicar(text):
    for olds, new, want in ESCORA_V32_PATCHES:
        if text.count(new) == want:
            continue
        found = [old for old in olds if text.count(old) == want]
        if len(found) != 1:
            raise SystemExit(
                f'ancora esperada {want}x, achou '
                f'{[text.count(o) for o in olds]}: {olds[0][:70]}...')
        text = text.replace(found[0], new)
    return text

MAIN_PATCHES = MAIN_PATCHES + ZOOM32_PATCHES + ESCORA_V32_PATCHES
MOBILE_CSS = MOBILE_CSS + ZOOM32_CSS + ESCORA_V32_CSS

# ---- v33: zoom sem tela preta + pinca/pan + discos/chip/fantasmas ----
#!/usr/bin/env python3
"""WLF v33 — frente-zoom: tela preta do Ampliar + zoom/pan no campinho.

Base: main+mobile.css ja com v32. Integrar DEPOIS da v32:
    MAIN_PATCHES = MAIN_PATCHES + ZOOM33_PATCHES
    MOBILE_CSS = MOBILE_CSS + ZOOM33_CSS   (no FIM: sobrescreve v31/v29b)
Sem formato de save novo. Desktop intacto (tudo gated mobile paisagem
baixa, como v31/v32).

Diagnostico (contas e prova em auditoria.md):
  1) FUNCOES some — provado por geometria do print: o board virava
     position:absolute (fora do fluxo do grid 158/1fr/252), o painel
     lateral (FUNCOES) era auto-posicionado na coluna do meio, debaixo
     do board (z-30), e a coluna da direita ficava vazia.
  2) Campo preto — os unicos deltas do modo ampliado eram: painel
     absoluto cobrindo o grid, half width/height:100% e transform
     translate+scale no .wlf-board (container-type:inline-size +
     overflow:hidden, dentro de half overflow:hidden e painel com
     clip-path). Sem Safari aqui nao da para isolar qual delta o
     WebKit nao pinta; a correcao remove os tres.

Correcao + zoom/pan (mesma tecnica, sem transform):
  - Grid em fluxo: com board.is-zoom, :has() muda as colunas para
    1fr 252px, esconde a lista e fixa board na coluna 1 e FUNCOES
    (side) na coluna 2, a direita. Sem :has, degrada para o grid
    normal com FUNCOES visivel (nunca preto/coberto).
  - Recorte por posicionamento/tamanho: half absolute inset:0 no
    pitch; board absolute com width/left/top em cqw a partir da
    vista {k,l,t} (k = largura do board em larguras do half;
    l/t = deslocamento em larguras do half). Nivel area k=1.12 e
    EXATAMENTE o enquadramento que a v31 tentava com scale(1.12).
  - Zoom: botoes + / - (passo x1.25, k 1..2.5, ancora no centro) e
    pinca de dois dedos (continuo, ancora no ponto medio + pan do
    ponto medio). Pan: arrastar o fundo com a ferramenta mover (ou
    nenhuma); arrastar jogador continua arrastando jogador (alvo
    .wlf-draw__magnet nao inicia pan; pinca cancela o arrasto em
    curso). Botao "Campo inteiro" volta; "Ampliar area" reabre na
    area do lado da bola.
  - Coordenadas: F() do ULa ja usa getBoundingClientRect() do campo
    (layout real, sem transform), entao a posicao gravada e a real
    do board (x 0..90, y 0..120) em qualquer k/pan. Teste prova a
    inversa tela<->campo e o arrasto gravando exato em cada nivel.
  - Discos nao crescem com k: tamanho via var --wlf-puck/--wlf-opp
    ~28/sqrt(k/1.12)px (20..30px), legivel no detalhe sem tapar.
"""

_HELPER_OLD = """const __wlfZoomS=1.12;
const __wlfZoomMobile=()=>{try{return window.matchMedia(
"(orientation:landscape) and (max-height:560px)").matches}catch{return!1}};
const __wlfZoomDefault=(half,ball)=>half==="top"&&!!ball&&ball.y<=6&&
__wlfZoomMobile();
const __wlfZoomTx=ball=>ball&&ball.x<45?0:-12;
const __wlfZoomX=(x,ball)=>__wlfZoomTx(ball)+__wlfZoomS*(5+x);"""

_HELPER_NEW = """const __wlfZoomMobile=()=>{try{return window.matchMedia(
"(orientation:landscape) and (max-height:560px)").matches}catch{return!1}};
const __wlfZoomDefault=(half,ball)=>half==="top"&&!!ball&&ball.y<=6&&
__wlfZoomMobile();
/* vista {k,l,t}: board com largura k x half, left l e top t em
   larguras do half (l,t<=0). ah = altura/largura do half. */
const __wlfZoomInit=ball=>({k:1.12,l:ball&&ball.x<45?0:-.12,t:0});
const __wlfZoomClamp=(vw,ah)=>{const k=Math.max(1,Math.min(2.5,vw.k));
return{k,l:Math.max(1-k,Math.min(0,vw.l)),
t:Math.max(ah-1.4*k,Math.min(0,vw.t))}};
const __wlfZoomAnchor=(vw,k2,px,py,ah)=>{const fx=(px-vw.l)/vw.k,
fy=(py-vw.t)/(1.4*vw.k);return __wlfZoomClamp(
{k:k2,l:px-fx*k2,t:py-fy*1.4*k2},ah)};
const __wlfZoomX=(x,vw)=>vw.l*100+vw.k*(5+x);"""

_STATE_OLD = ('[__zoom,__setZoom]=J.useState(()=>__wlfZoomDefault(i,e?.ball)),'
              '__flickDrag=J.useRef(!1);')
_STATE_NEW = ('[__zoom,__setZoom]=J.useState(()=>__wlfZoomDefault(i,e?.ball)),'
              '[__zoomView,__setZoomView]=J.useState('
              '()=>__wlfZoomInit(e?.ball)),'
              '__zoomPtrs=J.useRef(new Map()),'
              '__zoomGesture=J.useRef(null),'
              '__flickDrag=J.useRef(!1);')

# handlers + botoes +/- injetados antes do __zoomBtn existente
_HANDLERS = (
    '__zoomPitch=()=>v.current?.closest?.(".wlf-splan__pitch"),'
    '__zoomAh=()=>{const el=__zoomPitch();'
    'return el&&el.clientWidth?el.clientHeight/el.clientWidth:.506},'
    '__zoomStep=f=>__setZoomView(vw=>__wlfZoomAnchor('
    'vw,vw.k*f,.5,__zoomAh()/2,__zoomAh())),'
    '__zoomPD=ee=>{if(!__zoomOn)return;const pts=__zoomPtrs.current;'
    'pts.set(ee.pointerId,{x:ee.clientX,y:ee.clientY});'
    'if(pts.size===2){const ab=[...pts.values()];'
    '__zoomGesture.current={mode:"pinch",'
    'd:Math.hypot(ab[0].x-ab[1].x,ab[0].y-ab[1].y)||1,view:__zoomView,'
    'mid:{x:(ab[0].x+ab[1].x)/2,y:(ab[0].y+ab[1].y)/2}};'
    'N(null);A(null);E(-1);ee.stopPropagation();return}'
    'if(pts.size===1&&(r==="move"||r==="none")&&'
    '!ee.target?.closest?.(".wlf-draw__magnet,button,input"))'
    '__zoomGesture.current={mode:"pan",x:ee.clientX,y:ee.clientY,'
    'view:__zoomView}},'
    '__zoomPM=ee=>{const pts=__zoomPtrs.current;'
    'if(!pts.has(ee.pointerId))return;'
    'pts.set(ee.pointerId,{x:ee.clientX,y:ee.clientY});'
    'const g=__zoomGesture.current,el=__zoomPitch();'
    'if(!g||!el||!el.clientWidth)return;'
    'const rect=el.getBoundingClientRect(),ah=rect.height/rect.width;'
    'if(g.mode==="pinch"&&pts.size>=2){const ab=[...pts.values()],'
    'd=Math.hypot(ab[0].x-ab[1].x,ab[0].y-ab[1].y)||1,'
    'mid={x:(ab[0].x+ab[1].x)/2,y:(ab[0].y+ab[1].y)/2};'
    'let vw=__wlfZoomAnchor(g.view,g.view.k*d/g.d,'
    '(g.mid.x-rect.left)/rect.width,(g.mid.y-rect.top)/rect.width,ah);'
    'vw=__wlfZoomClamp({k:vw.k,'
    'l:vw.l+(mid.x-g.mid.x)/rect.width,'
    't:vw.t+(mid.y-g.mid.y)/rect.width},ah);'
    '__setZoomView(vw);ee.stopPropagation();ee.preventDefault?.()}'
    'else if(g.mode==="pan"&&pts.size===1)'
    '__setZoomView(__wlfZoomClamp({k:g.view.k,'
    'l:g.view.l+(ee.clientX-g.x)/rect.width,'
    't:g.view.t+(ee.clientY-g.y)/rect.width},ah))},'
    '__zoomPU=ee=>{__zoomPtrs.current.delete(ee.pointerId);'
    'if(__zoomPtrs.current.size===0)__zoomGesture.current=null;'
    'else if(__zoomGesture.current?.mode==="pinch")'
    '__zoomGesture.current={mode:"dead"}},'
    '__zoomBtns=__zoomOn&&__wlfZoomMobile()?[m.jsx("button",'
    '{type:"button",className:"wlf-splan__zoomtog is-zout",'
    '"aria-label":"Diminuir zoom","aria-disabled":__zoomView.k<=1.001,'
    'onPointerDown:ee=>ee.stopPropagation(),'
    'onClick:()=>__zoomStep(1/1.25),children:"−"},"zoom-out"),'
    'm.jsx("button",{type:"button",'
    'className:"wlf-splan__zoomtog is-zin",'
    '"aria-label":"Aumentar zoom","aria-disabled":__zoomView.k>=2.499,'
    'onPointerDown:ee=>ee.stopPropagation(),'
    'onClick:()=>__zoomStep(1.25),children:"+"},"zoom-in")]:null,'
)

ZOOM33_PATCHES = [
    # helper: vista {k,l,t} pura/testavel no lugar de scale/tx fixos
    [[_HELPER_OLD], _HELPER_NEW, 1],
    # estado da vista + refs de gesto (hooks incondicionais)
    [[_STATE_OLD], _STATE_NEW, 1],
    # handlers de pinca/pan + botoes +/- antes do botao existente
    [['const __zoomOn=__zoom&&i==="top",__zoomBtn='],
     'const __zoomOn=__zoom&&i==="top",' + _HANDLERS + '__zoomBtn=', 1],
    # Ampliar reabre na area do lado da bola; Campo inteiro so desliga
    [['onClick:()=>__setZoom(!__zoom),children:__zoom?"Campo inteiro"'],
     'onClick:()=>{if(!__zoom)__setZoomView(__wlfZoomInit(e?.ball));'
     '__setZoom(!__zoom)},children:__zoom?"Campo inteiro"', 1],
    # indicadores seguem a vista e ficam dentro do painel no detalhe
    [['style:{left:`${__wlfZoomX(ee.x,e?.ball)}%`}'],
     'style:{left:`${Math.max(6,Math.min(94,'
     '__wlfZoomX(ee.x,__zoomView)))}%`}', 1],
    # gestos em capture no pitch (pinca vence arrasto/desenho)
    [['return m.jsxs("div",{className:"wlf-splan__pitch",children:['],
     'return m.jsxs("div",{className:"wlf-splan__pitch",'
     'onPointerDownCapture:__zoomPD,onPointerMoveCapture:__zoomPM,'
     'onPointerUpCapture:__zoomPU,onPointerCancelCapture:__zoomPU,'
     'children:[', 1],
    # vars da vista + tamanho dos discos no half
    [['style:{"--wlf-zoom-tx":`${__wlfZoomTx(e?.ball)}%`}'],
     'style:{"--wlf-zoom-tx":`${__zoomView.l*100}%`,'
     '"--wlf-zoom-k":__zoomView.k,"--wlf-zoom-l":__zoomView.l,'
     '"--wlf-zoom-t":__zoomView.t,'
     '"--wlf-disc-k":.909*(.85+.15*__zoomView.k/1.12),'
     '"--wlf-puck":`${Math.max(20,Math.min(30,'
     '28*Math.sqrt(1.12/__zoomView.k)))}px`,'
     '"--wlf-opp":`${Math.max(14,Math.min(22,'
     '20*Math.sqrt(1.12/__zoomView.k)))}px`}', 1],
    # botoes +/- junto do Campo inteiro/indicadores
    [['__zoomBtn,__zoomInds]})}const Dda='],
     '__zoomBtn,__zoomBtns,__zoomInds]})}const Dda=', 1],
]

ZOOM33_CSS = r'''
/* v33 frente-zoom: sem painel absoluto, sem transform no board.
   Grid em fluxo (FUNCOES a direita), recorte por tamanho/posicao
   do board a partir da vista {k,l,t} em cqw (pitch e container
   size). Anexar DEPOIS de todo o CSS da v32. */
@media (orientation:landscape) and (max-height:560px){
  /* lista sai, board ocupa a esquerda, FUNCOES fica a direita */
  .wlf-mobile .wlf-splan:has(>.wlf-splan__board.is-zoom){
    grid-template-columns:minmax(0,1fr) 252px!important;
  }
  .wlf-mobile .wlf-splan:has(>.wlf-splan__board.is-zoom)
    >.wlf-splan__list{display:none!important}
  .wlf-mobile .wlf-splan:has(>.wlf-splan__board.is-zoom)
    >.wlf-splan__board{grid-column:1}
  .wlf-mobile .wlf-splan:has(>.wlf-splan__board.is-zoom)
    >.wlf-splan__side{grid-column:2}
  /* board volta ao fluxo: nada cobrindo lista/FUNCOES */
  .wlf-mobile .wlf-splan__board.is-zoom{
    position:relative;top:auto;bottom:auto;left:auto;right:auto;
    z-index:auto;content-visibility:visible;contain-intrinsic-size:none;
  }
  .wlf-mobile .wlf-splan__pitch:has(>.wlf-splan__half.is-zoom){
    touch-action:none;overscroll-behavior:contain;
  }
  /* janela do recorte: tamanho definido pelo pitch, sem %/cqh */
  .wlf-mobile .wlf-splan__half.is-zoom{
    position:absolute;inset:0;width:auto;height:auto;overflow:hidden;
    content-visibility:visible;contain:none;
  }
  /* board maior que a janela, posicionado pela vista; fallback
     112%/tx% (= area v31) se cqw nao existir */
  .wlf-mobile .wlf-splan__half.is-zoom>.wlf-board{
    transform:none;top:0;left:var(--wlf-zoom-tx,0%);width:112%;
    left:calc(var(--wlf-zoom-l,0)*100cqw);
    top:calc(var(--wlf-zoom-t,0)*100cqw);
    width:calc(var(--wlf-zoom-k,1.12)*100cqw);
    content-visibility:visible;contain:none;
  }
  /* chip do adversario sem scale: volta p/ dentro da janela */
  .wlf-mobile .wlf-splan__half.is-zoom .wlf-splan__oppchip{
    top:8px;transform:none;
  }
  .wlf-mobile .wlf-splan__half.is-zoom .wlf-splan__oppchip.is-left{
    left:8px;
  }
  .wlf-mobile .wlf-splan__half.is-zoom .wlf-splan__oppchip.is-right{
    right:8px;
  }
  /* zona da escora: so o translate original, sem scale */
  .wlf-mobile .wlf-splan__half.is-zoom .wlf-splan__flicktag{
    transform:translate(-50%,-130%);
  }
  /* discos legiveis sem crescer com o zoom */
  .wlf-mobile .wlf-splan__half.is-zoom .wlf-puck{
    width:var(--wlf-puck,28px);height:calc(var(--wlf-puck,28px) + 4px);
  }
  .wlf-mobile .wlf-splan__half.is-zoom .wlf-puck__face{
    width:var(--wlf-puck,28px);height:var(--wlf-puck,28px);
  }
  .wlf-mobile .wlf-splan__half.is-zoom .wlf-splan__opp{
    width:var(--wlf-opp,20px);height:var(--wlf-opp,20px);
  }
  /* botoes + / - acima do Campo inteiro */
  .wlf-mobile .wlf-splan__zoomtog.is-zin,
  .wlf-mobile .wlf-splan__zoomtog.is-zout{
    bottom:52px;width:38px;height:38px;padding:0;
    display:grid;place-items:center;font-size:18px;
  }
  .wlf-mobile .wlf-splan__zoomtog.is-zin{right:8px}
  .wlf-mobile .wlf-splan__zoomtog.is-zout{right:52px}
  .wlf-mobile .wlf-splan__zoomtog[aria-disabled="true"]{opacity:.45}
}
'''


def aplicar(text):
    for olds, new, want in ZOOM33_PATCHES:
        if text.count(new) == want:
            continue
        found = [old for old in olds if text.count(old) == want]
        if len(found) != 1:
            raise SystemExit(
                f'ancora esperada {want}x, achou '
                f'{[text.count(o) for o in olds]}: {olds[0][:70]}...')
        text = text.replace(found[0], new)
    return text

#!/usr/bin/env python3
"""WLF v33 frente A — discos menores, sem fantasmas, chip fora da area.

Base: main ja com v32 (ancoras conferidas 1x no main v32 reproduzido
dos originais; ver auditoria.md). Integrar DEPOIS da v32:
    MAIN_PATCHES = MAIN_PATCHES + DISCOS_PATCHES
    MOBILE_CSS   = MOBILE_CSS + DISCOS_CSS      (CSS por ultimo: vence a v31)
Sem formato de save novo; board.theirs salvo fica intacto (so nao renderiza
no escanteio ofensivo). Nao mexe em zoom/pan (frente zoom), FUNCOES, escora.

1) DISCOS (so paisagem baixa, shell mobile): a reducao v31 PEGOU na face
   (30px; nucleo vermelho medido no print ~29px CSS), mas o disco VISUAL
   e a arte .wlf-puck:before a 130% da largura => 39px campo inteiro,
   40,8px no zoom (28 x 1,3 x 1,12). Agora puck 21px => arte 27,3px
   visual campo inteiro, face/numero 21px/10px, nome 8px max 40px.
   Alvo de toque preservado com padding de 5px no magnet (hit ~31px,
   igual ao disco antigo) sem crescer o desenho; tag/selo reposicionados.

   COMPENSACAO DE ZOOM (contrato com a frente zoom/pinca): todo tamanho
   de disco/nome/selo/bola multiplica por var(--wlf-disc-k). k=1 campo
   inteiro; k=0,909 no zoom atual (scale 1,12). Quem aplicar transform
   scale(s) no board (pinca/botoes +-) deve setar inline, no mesmo
   elemento do transform ou num ancestral do board (.wlf-splan__half /
   .wlf-splan__pitch):
       --wlf-disc-k: (0.85 + 0.15*s) / s
   Assim o disco de tela cresce so 15% do zoom (legivel, nunca gigante):
     s=1    face 21,0  arte 27,3  numero 10,0  nome 8,0   (campo inteiro)
     s=1,12 face 21,4  arte 27,8  numero 10,2  nome 8,1   (area, atual)
     s=1,5  face 22,6  arte 29,3  numero 10,8  nome 8,6
     s=2    face 24,2  arte 31,4  numero 11,5  nome 9,2   (detalhe)
     s=2,5  face 25,7  arte 33,4  numero 12,3  nome 9,8
     s=3    face 27,3  arte 35,5  numero 13,0  nome 10,4  (maximo)
   k por s: 1,5->0,717  2->0,575  2,5->0,490  3->0,433.
   Sem setar k, o disco escala junto com o board (comportamento antigo).

2) FANTASMAS: ocultar o adversario (men=[]) fazia o A5 voltar a renderizar
   os bonequinhos cinza originais (board.theirs). Agora, havendo overlay
   do escanteio ofensivo (__opp presente, ligado OU oculto), theirs nunca
   renderiza: oculto = nada do adversario; mostrar = discos azuis.
   Fora do escanteio ofensivo (__opp null) theirs segue como na v32.

3) CHIP: sai de dentro do campo (ULa) e vai para o cabecalho do painel
   do campo (RZn), na mesma faixa de PLANO/Familiaridade, como pilula
   fina de 26px, texto curto ("Adversario - HxH" / "Adversario oculto";
   detalhe completo no title). Toque liga/desliga igual. Vale tambem no
   desktop (chip estatico no cabecalho, sem cobrir jogador).
"""

_CHIP_OLD = (
    'children:[__opp&&m.jsxs("button",{type:"button",'
    'className:`wlf-splan__oppchip is-${__opp.side}`,'
    'title:"Adversário na área (estimativa do motor) — toque para '
    'mostrar/ocultar",onPointerDown:ee=>ee.stopPropagation(),'
    'onClick:()=>__opp.onToggle?.(),children:[__opp.hidden?'
    '"ADVERSÁRIO oculto":`ADVERSÁRIO · ${__opp.label}`,'
    'm.jsx("small",{children:__opp.hidden?"toque para mostrar":__opp.sub})]}),'
    'm.jsxs("svg",{className:"wlf-draw__svg"'
)
_CHIP_NEW = 'children:[m.jsxs("svg",{className:"wlf-draw__svg"'

_HEAD_OLD = (
    'children:(()=>{const xe=r?.(A.id);return xe!==void 0?'
    'm.jsxs(wt,{tone:xe>=.8?"plus":xe>=.5?"neutral":"warn",'
    'label:`${w("splan.known")} ${Math.round(xe*100)}%`,'
    'children:[w("splan.known")," ",Math.round(xe*100),"%"]}):null})()}),'
    'm.jsx(ULa,'
)
_HEAD_NEW = (
    'children:m.jsxs(m.Fragment,{children:[__opp&&m.jsx("button",'
    '{type:"button",'
    'className:`wlf-splan__oppchip is-head${__opp.hidden?" is-hidden":""}`,'
    'title:`Adversário · ${__opp.label}'
    '${__opp.sub?" — "+__opp.sub:""} · toque para '
    '${__opp.hidden?"mostrar":"ocultar"}`,'
    'onPointerDown:ee=>ee.stopPropagation(),'
    'onClick:()=>__opp.onToggle?.(),'
    'children:__opp.hidden?"Adversário oculto":'
    '`Adversário · ${__opp.label==="HOMEM A HOMEM"?"H×H":__opp.label}`}),'
    '(()=>{const xe=r?.(A.id);return xe!==void 0?'
    'm.jsxs(wt,{tone:xe>=.8?"plus":xe>=.5?"neutral":"warn",'
    'label:`${w("splan.known")} ${Math.round(xe*100)}%`,'
    'children:[w("splan.known")," ",Math.round(xe*100),"%"]}):null})()]} )}),'
    'm.jsx(ULa,'
)

DISCOS_PATCHES = [
    # 3) chip fora do campo: remove do ULa
    [[_CHIP_OLD], _CHIP_NEW, 1],
    # 3) chip no cabecalho do painel, ao lado de Familiaridade
    [[_HEAD_OLD], _HEAD_NEW, 1],
    # 2) oculto sem fantasmas: theirs suprimido sempre que ha overlay
    [['(__opp?.men?.length?[]:e.theirs)?.map((ee,te)=>{const ge=j(te);'],
     '(__opp?[]:e.theirs)?.map((ee,te)=>{const ge=j(te);', 1],
]

DISCOS_CSS = r'''
/* v33 frente A: discos de verdade menores + chip no cabecalho.
   Visual do disco = arte :before a 130% do puck (main.css). Puck 21px
   => 27,3px visual campo inteiro (v31: 30px => 39px). Todo tamanho
   multiplica por --wlf-disc-k (compensacao de zoom; ver patches.py):
   k=1 campo inteiro, k=.909 no zoom atual scale(1.12); pinca/botoes
   setam k=(.85+.15*s)/s inline no half/pitch. Seletores com 4 classes
   + CSS por ultimo vencem as regras v31 (inclusive .is-zoom). */
.wlf-splan__oppchip.is-head{
  position:static;display:inline-flex;align-items:center;gap:6px;
  flex:none;height:26px;min-height:26px;max-width:none;
  padding:0 9px;border-radius:999px;white-space:nowrap;
  font:800 10px/1 var(--font-sans);
}
.wlf-splan__oppchip.is-head:before{
  content:"";width:7px;height:7px;border-radius:50%;flex:none;
  background:#3b82f6;box-shadow:0 0 0 1.5px #dbeafe;
}
.wlf-splan__oppchip.is-head.is-hidden{
  opacity:.75;border-style:dashed;
}
.wlf-splan__oppchip.is-head.is-hidden:before{
  background:#64748b;box-shadow:0 0 0 1.5px #94a3b8;
}
@media (orientation:landscape) and (max-height:560px){
  /* faixa do cabecalho numa linha so: nota encolhe com reticencias */
  .wlf-mobile .wlf-splan__board>.wlf-sechead{flex-wrap:nowrap}
  .wlf-mobile .wlf-splan__board>.wlf-sechead>.wlf-sechead__note{
    min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;
  }
  /* com chip na faixa, a nota (repetida na lista de planos) cede o lugar */
  .wlf-mobile .wlf-splan__board>.wlf-sechead:has(.wlf-splan__oppchip)>.wlf-sechead__note{
    display:none;
  }
  .wlf-mobile .wlf-splan__board>.wlf-sechead>:is(h2,.wlf-badge){flex:none}

  .wlf-mobile .wlf-splan__half{--wlf-disc-k:1}
  .wlf-mobile .wlf-splan__half.is-zoom{--wlf-disc-k:.909}

  /* alvo de toque sem crescer o desenho: padding no magnet */
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half :is(.wlf-splan__ours,.wlf-splan__theirs){
    padding:calc(5px*var(--wlf-disc-k,1));
  }
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half .wlf-puck{
    width:calc(21px*var(--wlf-disc-k,1));
    height:calc(24px*var(--wlf-disc-k,1));
  }
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half .wlf-puck__face{
    width:calc(21px*var(--wlf-disc-k,1));
    height:calc(21px*var(--wlf-disc-k,1));
    font-size:calc(10px*var(--wlf-disc-k,1));
  }
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half .wlf-splan__tag{
    top:calc(100% - 4px*var(--wlf-disc-k,1));
    font-size:calc(8px*var(--wlf-disc-k,1));
    max-width:calc(40px*var(--wlf-disc-k,1));
    padding:0 calc(3px*var(--wlf-disc-k,1));
  }
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half .wlf-splan__role{
    right:0;top:0;
    min-width:calc(13px*var(--wlf-disc-k,1));
    height:calc(13px*var(--wlf-disc-k,1));
    padding:0 calc(2px*var(--wlf-disc-k,1));
    font-size:calc(7.5px*var(--wlf-disc-k,1));
  }
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half .wlf-splan__ours.is-carrier:after{
    inset:calc(2px*var(--wlf-disc-k,1));
  }
  /* adversario azul proporcional (18px campo inteiro) */
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half .wlf-splan__opp{
    width:calc(18px*var(--wlf-disc-k,1));
    height:calc(18px*var(--wlf-disc-k,1));
    font-size:calc(9.5px*var(--wlf-disc-k,1));
    border-width:calc(1.5px*var(--wlf-disc-k,1));
  }
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half .wlf-splan__opp:is(.is-short,.is-outlet){
    width:calc(16px*var(--wlf-disc-k,1));
    height:calc(16px*var(--wlf-disc-k,1));
    font-size:calc(9px*var(--wlf-disc-k,1));
  }
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half .wlf-splan__oppbadge{
    right:calc(-6px*var(--wlf-disc-k,1));
    top:calc(-6px*var(--wlf-disc-k,1));
    min-width:calc(13px*var(--wlf-disc-k,1));
    height:calc(13px*var(--wlf-disc-k,1));
    font-size:calc(8px*var(--wlf-disc-k,1));
  }
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half .wlf-splan__opptag{
    top:calc(100% + 1px*var(--wlf-disc-k,1));
    font-size:calc(8px*var(--wlf-disc-k,1));
    padding:calc(1px*var(--wlf-disc-k,1)) calc(3px*var(--wlf-disc-k,1));
  }
  /* bola e rotulo da escora acompanham a mesma compensacao */
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half .wlf-draw__ball{
    width:calc(14px*var(--wlf-disc-k,1));
    height:calc(14px*var(--wlf-disc-k,1));
  }
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half .wlf-splan__flicktag{
    transform:translate(-50%,-130%) scale(var(--wlf-disc-k,1));
  }
}
'''


def aplicar(text):
    for olds, new, want in DISCOS_PATCHES:
        if text.count(new) == want and all(text.count(o) == 0 for o in olds):
            continue
        found = [old for old in olds if text.count(old) == want]
        if len(found) != 1:
            raise SystemExit(
                f'ancora esperada {want}x, achou '
                f'{[text.count(o) for o in olds]}: {olds[0][:70]}...')
        text = text.replace(found[0], new)
    return text

MAIN_PATCHES = MAIN_PATCHES + ZOOM33_PATCHES + DISCOS_PATCHES
MOBILE_CSS = MOBILE_CSS + ZOOM33_CSS + DISCOS_CSS

# ---- v34: setas so com funcao + zona discreta + selos/indicadores/chip ----
#!/usr/bin/env python3
"""WLF v34 frente A — setas so com algo marcado + zona da escora discreta.

Base: main ja com v33 (ancoras conferidas 1x no main v33 reproduzido
dos originais; ver auditoria.md). Integrar DEPOIS da v33:
    MAIN_PATCHES = MAIN_PATCHES + SETAS_PATCHES
    MOBILE_CSS   = MOBILE_CSS + SETAS_CSS     (CSS por ultimo)
Sem formato de save novo e NENHUMA shape apagada: o motor le as setas
salvas (trajetoria = destino da bola, corrida = movimento do homem);
aqui so muda o que o desenhador MOSTRA. Apagar continua sendo a
ferramenta borracha, que mostra todas as setas para poder apagar.

Regras de visibilidade (so no desenhador de bola parada, i.e. quando
defRoles vem como array; planos de momento nao tem defRoles e ficam
identicos a v33):
  - Corrida (amarela, fina): so aparece se a origem casa (Ky, <0,7
    unid.) com jogador que tem funcao marcada, e o selecionado ou e
    o batedor. Jogador sem funcao/instrucao nao ganha seta; seta cuja
    origem nao casa com ninguem (orfa de preset/movimento) some.
    Ferramentas corrida/borracha mostram todas (editar sem cegar).
  - Trajetoria da bola (azul, era grossa 1,4): sempre visivel mas
    fina/discreta (0,5, opacidade .5); destaque (0,85/.95) ao
    selecionar o batedor ou com a ferramenta bola. Os selos de etapa
    1/2 da cadeia curta acompanham o destaque (somem no repouso).
  - Ligacao marcador->atacante (tracejada azul do overlay): so se o
    alvo tem funcao (attack/decoy), e a curta, ou esta selecionado.
    Ameaca sem funcao perto do gol nao ganha ligacao orfa.
  - Linha/elipse da escora: mantidas (intencao+zona marcadas), mais
    finas e com menos preenchimento via CSS.

Zona da escora: rotulo no campo vira chip pequeno de uma linha
("±1,1m") fora da elipse, do lado oposto ao centro do gol e um pouco
abaixo do centro da zona (fora do aglomerado), com a mesma alca de
arrasto (agora com offset: a zona nao pula para o dedo). A info
completa ("ZONA DA ESCORA ±1,1m · ~33% · estimativa · disputa ...
· arraste a zona") vai para o painel FUNCOES, logo abaixo da linha
ESCORAR PARA. Para isso o calculo __flick sobe para antes de
__funcoes (dependencias A/X/t/r/N/__oppInfo ja existem ali) e a
copia antiga e removida; comportamento e valores identicos.
Nao mexe em zoom/pinca/pan, drag de jogador, nem na zona arrastavel
(onMove/clamps iguais).
"""

# Calculo __flick exato da v33 (1285 chars), para mover de lugar.
_FLICK = 'const __flick=(()=>{try{if(!A||!X||!t5(A.situation)||(A.intent!=="flick"&&A.intent!=="mixed"))return null;const __atk=(A.roles??[]).indexOf("attack");if(__atk<=0)return null;const __atkPos=X.ours?.[__atk];if(!__atkPos||!Number.isFinite(__atkPos.x)||!Number.isFinite(__atkPos.y))return null;const __zoneOk=__z=>__z&&Number.isFinite(__z.x)&&Number.isFinite(__z.y)?{x:__z.x,y:__z.y}:null,__zone=__zoneOk(A.intentZone)??__zoneOk(A.intentTo?X.ours?.[A.intentTo]:null);if(!__zone)return null;const __n=t[__atk]?.n,__head=__oppInfo?.ownAerial?.[__n]??.65,__str=__oppInfo?.ownStrength?.[__n]??.65,__known=Math.max(0,Math.min(1,r?.(A.id)??1)),__oppBest=__oppInfo?.defs?.length?__oppInfo.defs[0].score/2:.65,__c=__wlfFlickCalc(__atkPos,__zone,__head,__str,__known,__oppBest);return{...__zone,atk:__atkPos,rx:__c.rx,ry:__c.ry,label:`ZONA DA ESCORA ±${__c.sigmaM.toFixed(1).replace(".",",")}m · ~${__c.quality}%`,sub:`estimativa · disputa ${__c.win>=.6?"favorável":__c.win>=.45?"equilibrada":"difícil"} · arraste a zona`,onMove:__pt=>{if(!__pt||!Number.isFinite(__pt.x)||!Number.isFinite(__pt.y))return;N({...A,intentZone:{x:Math.max(8,Math.min(82,Math.round(__pt.x*10)/10)),y:Math.max(3,Math.min(30,Math.round(__pt.y*10)/10))},intentTo:void 0,intent:A.intent??"flick"})}};}catch{return null}})();'

# Rotulo curto no campo + info completa para o painel FUNCOES.
_LABEL_OLD = ('label:`ZONA DA ESCORA ±${__c.sigmaM.toFixed(1)'
              '.replace(".",",")}m · ~${__c.quality}%`,')
_LABEL_NEW = ('label:`±${__c.sigmaM.toFixed(1).replace(".",",")}m`,'
              'info:`ZONA DA ESCORA ±${__c.sigmaM.toFixed(1)'
              '.replace(".",",")}m · ~${__c.quality}%`,')

# Helpers de visibilidade, inseridos junto de ce=W() no ULa (G e o
# render so chamam depois, entao o closure enxerga tudo inicializado).
_VIS = (
    'ce=W(),__splanArrows=Array.isArray(b),'
    '__manAt=__pt=>e.ours.map((__p,__i)=>__i)'
    '.filter(__i=>__i>0&&Ky(__pt,e.ours[__i])),'
    '__ballHot=(selM>=0&&selM===d)||r==="ball",'
    '__runHot=__ee=>__manAt(__ee.pts[0]).some(__i=>__i===selM),'
    '__arrowShow=__ee=>{if(__ee.kind!=="arrow"||!__splanArrows)'
    'return!0;if(r==="eraser"||r==="run"||__ee.thick)return!0;'
    'return __manAt(__ee.pts[0])'
    '.some(__i=>b[__i]||__i===selM||__i===d)},ue=')

# Espessura/opacidade no render G: trajetoria fina, corrida discreta,
# destaque so no selecionado/batedor; rascunho (te===null) cheio.
_G_OLD = 'he={stroke:ge,strokeWidth:ee.thick?1.4:.75,strokeDasharray:'
_G_NEW = (
    'he={stroke:ge,strokeWidth:ee.thick'
    '?(__splanArrows?(__ballHot?.85:.5):1.4)'
    ':(__splanArrows&&ee.kind==="arrow"'
    '?(__runHot(ee)?.75:.55):.75),'
    'opacity:te===null||!__splanArrows?1'
    ':ee.thick?(__ballHot?.95:.5)'
    ':ee.kind==="arrow"?(__runHot(ee)?.95:.6):1,'
    'strokeDasharray:')

# Chip da zona: fora da elipse, lado oposto ao centro, arrasto com
# offset (zona nao pula), texto curto de uma linha.
_TAG_OLD = (
    '__flick&&m.jsxs("span",{className:"wlf-splan__flicktag",'
    'style:V(__flick),title:"Zona da escorada — arraste para posicionar. "'
    '+__flick.sub,onPointerDown:ee=>{ee.stopPropagation();'
    'ee.currentTarget.setPointerCapture?.(ee.pointerId);'
    '__flickDrag.current=!0},'
    'onPointerMove:ee=>{__flickDrag.current&&__flick.onMove?.(F(ee))},'
    'onPointerUp:()=>{__flickDrag.current=!1},'
    'onPointerCancel:()=>{__flickDrag.current=!1},'
    'children:[__flick.label,m.jsx("small",{children:__flick.sub})]}),')
_TAG_NEW = (
    '__flick&&m.jsx("span",{className:"wlf-splan__flicktag",'
    'style:(()=>{const __out=__flick.x<45?-1:1,'
    '__edge=__flick.x+__out*(__flick.rx+1.5),'
    '__dir=__edge<4||__edge>86?-__out:__out;return{'
    'left:`${Math.max(3,Math.min(97,'
    '__flick.x+__dir*(__flick.rx+1.5)))/ud*100}%`,'
    'top:`${Math.min(97,__flick.y+__flick.ry*.6)/zh*100}%`,'
    'transform:`translate(${__dir<0?"-100%":"0"},-50%) '
    'scale(var(--wlf-disc-k,1))`,'
    'transformOrigin:__dir<0?"100% 50%":"0 50%"}})(),'
    'title:__flick.info+" · "+__flick.sub,'
    'onPointerDown:ee=>{ee.stopPropagation();'
    'ee.currentTarget.setPointerCapture?.(ee.pointerId);'
    'const __pt=F(ee);__flickDrag.current='
    '{dx:__flick.x-__pt.x,dy:__flick.y-__pt.y}},'
    'onPointerMove:ee=>{const __dr=__flickDrag.current;'
    'if(__dr){const __pt=F(ee);'
    '__flick.onMove?.({x:__pt.x+__dr.dx,y:__pt.y+__dr.dy})}},'
    'onPointerUp:()=>{__flickDrag.current=!1},'
    'onPointerCancel:()=>{__flickDrag.current=!1},'
    'children:__flick.label}),')

_FLICK2 = _FLICK.replace(_LABEL_OLD, _LABEL_NEW)
assert _FLICK2 != _FLICK and _FLICK.count(_LABEL_OLD) == 1

SETAS_PATCHES = [
    # S1 bola parada sempre passa roles como array (mesmo vazio):
    # distingue do plano de momento (sem defRoles) no ULa.
    [['defRoles:A.roles,onClickMan:Y'],
     'defRoles:__roleSlots,onClickMan:Y', 1],
    # S2 helpers de visibilidade no ULa
    [['ce=W(),ue='], _VIS, 1],
    # S3 espessura/opacidade das setas no render G
    [[_G_OLD], _G_NEW, 1],
    # S4 filtro de exibicao (indices da borracha preservados)
    [['e.shapes.map((ee,te)=>G(ee,te))'],
     'e.shapes.map((ee,te)=>__arrowShow(ee)?G(ee,te):null)', 1],
    # S5 selos de etapa so com batedor selecionado / ferramenta bola
    [['ce.length>=2&&ce.map'],
     'ce.length>=2&&__ballHot&&ce.map', 1],
    # S6 ligacao do marcador carrega dono/funcao (overlay adversario)
    [['out.push({kind:"man",n:d.n,badge:"H",link:target,'
      '...goalSide(target)});'],
     'out.push({kind:"man",n:d.n,badge:"H",link:target,'
     'linkMan:t.i,linkRole:t.role,...goalSide(target)});', 1],
    [['out.push({kind:"short",n:shortDef.n,badge:"C",tag:"CURTA",'
      'link:target,\n...goalSide(target)});'],
     'out.push({kind:"short",n:shortDef.n,badge:"C",tag:"CURTA",'
     'link:target,linkMan:Q.short,linkRole:"short",'
     '\n...goalSide(target)});', 1],
    # S7 ligacao orfa (alvo sem funcao e nao selecionado) nao desenha
    [['__opp?.men?.filter(ee=>ee.link).map'],
     '__opp?.men?.filter(ee=>ee.link&&(ee.linkRole'
     '||ee.linkMan===selM)).map', 1],
    # S8 __flick sobe para antes de __funcoes (info no painel), ja
    # com rotulo curto + info completa (_FLICK2)...
    [['const __funcoes='], _FLICK2 + 'const __funcoes=', 1],
    # S9 ...e a copia antiga sai (sobra so a de cima)
    [[_FLICK + 'const __opp='], '/*v34 flick unico*/const __opp=', 1],
    # S10 info completa no painel FUNCOES, abaixo de ESCORAR PARA
    [['__intentRow,__escoraRow,__roleRow("BLOQUEAR"'],
     '__intentRow,__escoraRow,'
     '__flick&&m.jsx("p",{className:'
     '"wlf-splan__note wlf-splan__flickinfo",'
     'children:`${__flick.info} · ${__flick.sub}`},"flickinfo"),'
     '__roleRow("BLOQUEAR"', 1],
    # S11 chip pequeno fora do aglomerado + arrasto com offset
    [[_TAG_OLD], _TAG_NEW, 1],
]

SETAS_CSS = r'''
/* v34 frente A: zona da escora discreta. Elipse/linha finas, chip de
   uma linha fora da elipse (posicao/transform inline no JS, com a
   compensacao --wlf-disc-k do zoom), info completa no FUNCOES.
   Especificidade igual a das regras v31/v33: vence por vir depois. */
.wlf-splan__flickzone ellipse{
  fill:rgba(74,222,128,.08);stroke-width:.35;
}
.wlf-splan__flickzone line{
  stroke-width:.35;opacity:.55;
}
.wlf-splan__flicktag{
  padding:2px 6px;border-radius:999px;
  background:rgba(5,46,22,.72);
  border-color:rgba(74,222,128,.55);
  font:800 8.5px/1.3 var(--font-sans);
}
.wlf-splan__flickinfo{margin:2px 0 6px}
/* alvo de toque do arrasto maior que o chip visual */
.wlf-splan__flicktag:after{content:"";position:absolute;inset:-9px}
@media (orientation:landscape) and (max-height:560px){
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half .wlf-splan__flicktag{
    font-size:8.5px;padding:3px 6px;
  }
}
'''


def aplicar(text):
    for olds, new, want in SETAS_PATCHES:
        if text.count(new) == want and (
                olds[0] in new or text.count(olds[0]) == 0):
            continue
        found = [old for old in olds if text.count(old) == want]
        if len(found) != 1:
            raise SystemExit(
                f'ancora esperada {want}x, achou '
                f'{[text.count(o) for o in olds]}: {olds[0][:70]}...')
        text = text.replace(found[0], new)
    return text

#!/usr/bin/env python3
"""WLF v34 frente B — selos/indicadores + chip do adversario honesto.

Base: main+mobile.css ja com v33 (ancoras conferidas 1x no main v33
reproduzido dos originais; ver auditoria.md). Integrar DEPOIS da v33:
    MAIN_PATCHES = MAIN_PATCHES + SELOS_PATCHES
    MOBILE_CSS   = MOBILE_CSS + SELOS_CSS     (CSS por ultimo)
Sem formato de save novo. Mantem: adversario ligavel/desligavel (chip
no cabecalho, onToggle intacto), zoom/pinca/pan, arrasto de jogador,
FUNCOES/selecao (selM), escora, familiaridade, mod, autosave.

Patrick (prints v33): selos H/Z/S e discos azuis aglomerados no
primeiro pau poluindo; linhas homem a homem; indicadores
"v nome"/SAIDA na borda sobrepostos.

1) SELOS: no mobile paisagem baixa ("compacto") o disco azul mostra
   SO o numero (a cor ja diz o tipo: zonal/man/gk/curta-saida; o
   esquema esta no chip). Selo H/C e a linha HxH aparecem so para o
   jogador SELECIONADO (selM, o mesmo estado do anel/FUNCOES): o
   marcador dele ganha selo + anel + linha solida fina. Para isso
   __wlfOppBuild passa a guardar `man` (indice do nosso jogador) nos
   marcadores man/short. Tags GOL/CURTA somem no compacto (posicao
   obvia / curta aparece ao selecionar o homem da curta); SAIDA fica
   (disco longe da area). Sem numero (fallback generico) a letra
   continua sendo o conteudo do disco, sem selo duplicado.
   Desktop/portrait: selos, tags e linhas como na v33 (so mais finos).
   Disco azul menor no compacto: 18->16px (curta/saida 16->14,5px),
   via --wlf-disc-k como na v33 (zoom area: 14,5/13,2px de tela).

2) LINHAS HxH: compacto = so a do selecionado; nos demais casos
   traco mais fino/discreto (stroke .55->.4, opacidade .85->.55);
   a do selecionado e solida .7/opacidade .95 (classe is-sel).

3) INDICADORES DE BORDA: layout puro __wlfIndLayout(items, vista):
   estima a largura de cada pilula (conservador, pitch de 440px),
   ordena por prioridade (nossos > SAIDA > ADV generico), espalha
   cada fileira na ordem do x real (deslocamento maximo 7% do pitch)
   e empilha em ate 3 fileiras (bottom 8/30/52px) sem sobreposicao,
   com teto
   a direita por fileira (75/75/80% do pitch: nao entra debaixo dos
   botoes Campo inteiro/+/-). O que nao couber em 3 fileiras vira
   uma pilula "v +N" na 4a fileira a esquerda — limitar sem sumir
   em silencio. Pilula menor: fonte 9px, max-width 88px c/ reticencias.

4) CHIP HONESTO: o esquema (H×H/MISTA/ZONAL) e fato do motor
   (setMarking do proximo adversario) e continua como fato; a
   "estimativa" e so o XI/posicoes. Chip: "Adversario · H×H" +
   subtexto "Corinthians · XI provavel" (nome real do proximo
   adversario). Sem leitura do esquema (mk fora de MAN/MIXED/ZONAL
   ou info nula) o rotulo vira "esquema nao observado" — nunca mais
   "MISTA · estimativa do motor" silencioso (antes, mk desconhecido
   caia em MISTA e info nula idem). As posicoes genericas (3 zonais)
   nao mudam; so o rotulo para de afirmar o que nao observou.
   Subtexto some no campo inteiro mobile (cabecalho estreito) e no
   rotulo longo de nao-observado; nos dois casos continua no title.
"""

# ------------------------------------------------------------- helper
# Layout dos indicadores de borda (puro/testavel). items: {x,label,kind}
# com x em coords do board (0..90); vw = vista {k,l,t} do zoom v33.
_IND_HELPER = r'''
/* v34 frente B: indicadores da borda sem sobreposicao. Largura
   estimada conservadora (pitch de 440px; no 844x390 o pitch do zoom
   tem 476px, entao sobra folga). Cada fileira (bottom 8/30/52)
   espalha as pilulas na ordem do x real, deslocando no maximo 7%
   do pitch (~33px) da posicao verdadeira; se nao couber, sobe de
   fileira. Teto a direita 75/75/80% p/ nao ficar sob os botoes
   Campo inteiro/+/-. Prioridade: nossos, depois SAIDA, depois ADV
   generico; excedente vira "v +N" numa 4a fileira. */
const __wlfIndPack=(items,lim)=>{
const it=[...items].sort((a,b)=>a.left-b.left);
for(const ee of it){ee.t=Math.max(1+ee.w/2,
Math.min(lim-ee.w/2,ee.left));ee.lo=Math.max(1+ee.w/2,ee.t-7);ee.hi=Math.min(lim-ee.w/2,ee.t+7);ee.c=ee.t;}
for(let n=0;n<40;n++){
for(let i=0;i<it.length;i++)it[i].c=Math.max(it[i].lo,
i?it[i-1].c+(it[i-1].w+it[i].w)/2+1.2:-1e9);
for(let i=it.length-1;i>=0;i--)it[i].c=Math.min(it[i].hi,
i<it.length-1?it[i+1].c-(it[i].w+it[i+1].w)/2-1.2:1e9);}
const ok=it.every((ee,i)=>ee.c>=ee.lo-.01&&ee.c<=ee.hi+.01&&
(!i||ee.c-it[i-1].c>=(it[i-1].w+ee.w)/2+1.19));
return ok?it.map(ee=>({...ee,left:ee.c})):null;};
const __wlfIndLayout=(items,vw)=>{
const lim=[75,75,80],rows=[[],[],[]],dropped=[];
const prio=ee=>ee.kind==="ours"?0:/SAÍDA/.test(ee.label)?1:2;
const prep=(items||[]).filter(Boolean).map(ee=>({
...ee,w:Math.min(92,16+String(ee.label).length*5)/4.4,
left:Math.max(6,Math.min(94,__wlfZoomX(ee.x,vw)))}));
prep.sort((a,b)=>prio(a)-prio(b)||a.left-b.left);
for(const ee of prep){let done=!1;
for(let row=0;row<3&&!done;row++){
const packed=__wlfIndPack([...rows[row],ee],lim[row]);
if(packed){rows[row]=packed.map(p=>({...p,row}));done=!0;}}
if(!done)dropped.push(ee);}
const placed=rows.flat();
if(dropped.length)placed.push(
{label:"↓ +"+dropped.length,kind:"more",left:7,row:3,w:10});
return placed.sort((a,b)=>a.row-b.row||a.left-b.left);};
'''

SELOS_PATCHES = [
    # ---- chip honesto: esquema desconhecido nao vira MISTA ----
    [['label:mk==="MAN"?"HOMEM A HOMEM":mk==="ZONAL"?"ZONAL":"MISTA"'],
     'label:mk==="MAN"?"HOMEM A HOMEM":mk==="ZONAL"?"ZONAL"'
     ':mk==="MIXED"?"MISTA":"esquema não observado"', 1],
    [['const head={label:info?info.label:"MISTA",\n'
      'sub:info&&info.name?info.name+" · estimativa"'
      ':"estimativa do motor",'],
     'const head={label:info?info.label:"esquema não observado",\n'
     'sub:info?(info.name?info.name+" · XI provável":"XI provável")'
     ':"XI e posições estimados",', 1],
    # chip: subtexto visivel (nome + XI provavel) + classe is-unknown
    [['className:`wlf-splan__oppchip is-head'
      '${__opp.hidden?" is-hidden":""}`'],
     'className:`wlf-splan__oppchip is-head'
     '${__opp.hidden?" is-hidden":""}'
     '${__opp.label==="esquema não observado"?" is-unknown":""}`', 1],
    [['children:__opp.hidden?"Adversário oculto":'
      '`Adversário · ${__opp.label==="HOMEM A HOMEM"?"H×H":__opp.label}`'],
     'children:__opp.hidden?"Adversário oculto":'
     'm.jsxs(m.Fragment,{children:[`Adversário · '
     '${__opp.label==="HOMEM A HOMEM"?"H×H":__opp.label}`,'
     '__opp.sub&&m.jsx("small",{children:__opp.sub})]})', 1],

    # ---- marcador sabe quem ele marca (p/ selo/linha do selecionado) ----
    [['out.push({kind:"man",n:d.n,badge:"H",link:target,'
      'linkMan:t.i,linkRole:t.role,...goalSide(target)});'],
     'out.push({kind:"man",n:d.n,badge:"H",man:t.i,link:target,'
     'linkMan:t.i,linkRole:t.role,...goalSide(target)});', 1],
    [['out.push({kind:"short",n:shortDef.n,badge:"C",tag:"CURTA",'
      'link:target,linkMan:Q.short,linkRole:"short",'],
     'out.push({kind:"short",n:shortDef.n,badge:"C",tag:"CURTA",'
     'man:Q.short,link:target,linkMan:Q.short,linkRole:"short",', 1],

    # ---- helper de layout dos indicadores ----
    [['const __wlfZoomX=(x,vw)=>vw.l*100+vw.k*(5+x);'],
     'const __wlfZoomX=(x,vw)=>vw.l*100+vw.k*(5+x);' + _IND_HELPER, 1],

    # ---- compacto (mobile paisagem baixa) + indicadores com layout ----
    [['__zoomInds=__zoomOn?[...(e?.ours??[])'],
     '__oppCompact=__wlfZoomMobile(),'
     '__zoomInds=__zoomOn?__wlfIndLayout([...(e?.ours??[])', 1],
    [['.filter(Boolean).map((ee,te)=>m.jsx("span",'
      '{className:`wlf-splan__zoomind is-${ee.kind}`,'
      'style:{left:`${Math.max(6,Math.min(94,'
      '__wlfZoomX(ee.x,__zoomView)))}%`},children:ee.label},'
      '`zoomind-${te}`))'],
     '.filter(Boolean),__zoomView).map((ee,te)=>m.jsx("span",'
     '{className:`wlf-splan__zoomind is-${ee.kind}`,'
     'style:{left:`${ee.left}%`,bottom:`${8+ee.row*22}px`},'
     'children:ee.label},`zoomind-${te}`))', 1],

    # ---- linhas HxH: compacto so a do selecionado ----
    [['__opp?.men?.filter(ee=>ee.link&&(ee.linkRole'
      '||ee.linkMan===selM)).map((ee,te)=>m.jsx("line",'
      '{className:"wlf-splan__opplink",x1:ee.x,y1:ee.y,'
      'x2:ee.link.x,y2:ee.link.y},`opp-link-${te}`))'],
     '__opp?.men?.filter(ee=>ee.link&&(ee.linkRole'
     '||ee.linkMan===selM)&&'
     '(!__oppCompact||ee.man===selM)).map((ee,te)=>m.jsx("line",'
     '{className:`wlf-splan__opplink'
     '${ee.man===selM?" is-sel":""}`,x1:ee.x,y1:ee.y,'
     'x2:ee.link.x,y2:ee.link.y},`opp-link-${te}`))', 1],

    # ---- disco azul: so numero no compacto; selo/tag do selecionado ----
    [['__opp?.men?.map((ee,te)=>m.jsxs("span",'
      '{className:`wlf-splan__opp is-${ee.kind}`,style:V(ee),'
      '"aria-hidden":!0,children:[ee.n??ee.badge,'
      'm.jsx("span",{className:"wlf-splan__oppbadge",'
      'children:ee.badge}),'
      'ee.tag&&m.jsx("span",{className:"wlf-splan__opptag",'
      'children:ee.tag})]},`opp-${te}`))'],
     '__opp?.men?.map((ee,te)=>m.jsxs("span",'
     '{className:`wlf-splan__opp is-${ee.kind}'
     '${ee.man!=null&&ee.man===selM?" is-sel":""}`,style:V(ee),'
     '"aria-hidden":!0,children:[ee.n??ee.badge,'
     '(!__oppCompact||ee.man===selM)&&ee.n!=null&&'
     'm.jsx("span",{className:"wlf-splan__oppbadge",'
     'children:ee.badge}),'
     'ee.tag&&(!__oppCompact||ee.kind==="outlet"||ee.man===selM)&&'
     'm.jsx("span",{className:"wlf-splan__opptag",'
     'children:ee.tag})]},`opp-${te}`))', 1],
]

SELOS_CSS = r'''
/* v34 frente B: selos/indicadores discretos + subtexto do chip.
   Anexar DEPOIS de todo o CSS da v33 (vence DISCOS_CSS por ordem,
   mesmos seletores de 4 classes no disco azul). */
/* linhas HxH finas/discretas; a do selecionado, solida e visivel */
.wlf-splan__opplink{
  stroke-width:.4;stroke-dasharray:1.4 1.1;opacity:.55;
}
.wlf-splan__opplink.is-sel{
  stroke:#93c5fd;stroke-width:.7;stroke-dasharray:none;opacity:.95;
}
/* marcador do jogador selecionado: anel na cor da selecao */
.wlf-splan__opp.is-sel{
  z-index:5;box-shadow:0 0 0 2px var(--accent,#e11d48),
    0 1px 4px rgba(2,6,23,.55);
}
/* subtexto do chip: nome do adversario + XI provavel */
.wlf-splan__oppchip.is-head small{
  font-size:8.5px;font-weight:600;opacity:.72;white-space:nowrap;
  padding-left:7px;border-left:1px solid rgba(147,197,253,.45);
}
@media (orientation:landscape) and (max-height:560px){
  /* disco azul menor: so o numero, sem selo/tag no aglomerado */
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half .wlf-splan__opp{
    width:calc(16px*var(--wlf-disc-k,1));
    height:calc(16px*var(--wlf-disc-k,1));
    font-size:calc(9px*var(--wlf-disc-k,1));
    border-width:calc(1.25px*var(--wlf-disc-k,1));
    opacity:.94;
  }
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half
    .wlf-splan__opp:is(.is-short,.is-outlet){
    width:calc(14.5px*var(--wlf-disc-k,1));
    height:calc(14.5px*var(--wlf-disc-k,1));
    font-size:calc(8.5px*var(--wlf-disc-k,1));
  }
  /* selo quando aparece (selecionado): menor e mais discreto */
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half .wlf-splan__oppbadge{
    right:calc(-4px*var(--wlf-disc-k,1));
    top:calc(-4px*var(--wlf-disc-k,1));
    min-width:calc(11px*var(--wlf-disc-k,1));
    height:calc(11px*var(--wlf-disc-k,1));
    font-size:calc(7px*var(--wlf-disc-k,1));
    opacity:.92;
  }
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half .wlf-splan__opptag{
    font-size:calc(7px*var(--wlf-disc-k,1));
    padding:0 calc(2px*var(--wlf-disc-k,1));
    opacity:.85;
  }
  /* selo de funcao dos nossos acompanha a escala (13 -> 11,5px) */
  .wlf-mobile .wlf-splan__pitch .wlf-splan__half .wlf-splan__role{
    min-width:calc(11.5px*var(--wlf-disc-k,1));
    height:calc(11.5px*var(--wlf-disc-k,1));
    font-size:calc(7px*var(--wlf-disc-k,1));
  }
  /* indicadores da borda: pilula menor, teto de largura c/ reticencias;
     fileira (bottom) vem inline do __wlfIndLayout */
  .wlf-mobile .wlf-splan__pitch .wlf-splan__zoomind{
    padding:2px 6px;max-width:88px;
    overflow:hidden;text-overflow:ellipsis;
    font-size:9px;opacity:.92;
  }
  .wlf-mobile .wlf-splan__pitch .wlf-splan__zoomind.is-more{
    background:rgba(51,65,85,.92);
  }
  /* cabecalho estreito (campo inteiro) ou rotulo longo: subtexto
     sai da pilula e fica no title, p/ nao estourar a faixa */
  .wlf-mobile .wlf-splan__board:not(.is-zoom)
    .wlf-splan__oppchip.is-head small,
  .wlf-mobile .wlf-splan__oppchip.is-head.is-unknown small{
    display:none;
  }
}
'''


def aplicar(text):
    """Aplica SELOS_PATCHES sobre o main v33 (idempotente)."""
    for olds, new, want in SELOS_PATCHES:
        if text.count(new) == want:
            continue
        found = [old for old in olds if text.count(old) == want]
        if len(found) != 1:
            raise SystemExit(
                f'ancora esperada {want}x, achou '
                f'{[text.count(o) for o in olds]}: {olds[0][:70]}...')
        text = text.replace(found[0], new)
    return text

MAIN_PATCHES = MAIN_PATCHES + SETAS_PATCHES + SELOS_PATCHES
MOBILE_CSS = MOBILE_CSS + SETAS_CSS + SELOS_CSS

# ---- v35: zoom/pinca/pan sem re-render por pointermove ----
#!/usr/bin/env python3
"""WLF v35 — frente-gesto: crash ao dar zoom (pinca/pan) no campinho.

Causa (v33/v34): __zoomPM chamava __setZoomView a CADA pointermove
(iOS dispara ate ~120/s) e getBoundingClientRect() a cada evento.
Cada setState re-renderizava o ULa inteiro (board de ate 1190x1666px
em cqw, ~22 discos com face, adversario, setas SVG, rotulos,
indicadores, painel FUNCOES) e mudava as CSS vars --wlf-zoom-k/l/t,
forcando layout+paint da subarvore gigante a cada evento, com
leitura de rect logo depois (layout thrash). Num aparelho ja no
limite de memoria (mundo+mod residentes), o pico de layout/paint
repetido derruba a aba (jetsam) — "as vezes crasha ao dar zoom".

Correcao, sem mudar gesto nem coordenadas:
  - Durante o gesto NENHUM setState: a vista calculada vai p/ um ref
    e e aplicada no maximo 1x por frame (requestAnimationFrame)
    direto nas CSS vars do half (DOM), sem re-render React.
  - Rect do pitch medido 1x no inicio do gesto (cache), nunca por
    move. Delta minimo (<1px de pinca/pan) nem agenda frame.
  - Commit unico no fim do gesto (pointerup/cancel, ou pinca que
    vira 1 dedo): 1 setState com a vista final. Botoes +/- e
    Ampliar/Campo inteiro descartam pendencia antes de aplicar.
  - Tamanho dos discos (--wlf-puck/--wlf-opp) congela durante o
    gesto (so muda no commit): face nao reescala/redecodifica por
    frame.
  - Classe is-zooming no pitch durante o gesto: rotulos/tags/linhas
    ocultos e sem sombra (menos paint), contain:paint no half.
    Sem will-change (camada gigante residente = mais memoria).
  - gesturestart do Safari neutralizado so enquanto o gesto nosso
    esta ativo (guard global instalado 1x, listener passivo=false).
  - Tudo em try/catch: falha no gesto degrada p/ vista anterior,
    nunca derruba pagina/jogo. Cleanup: rAF cancelado e classe
    removida no commit/cancel.
"""

_STATE_OLD = ('__zoomPtrs=J.useRef(new Map()),'
              '__zoomGesture=J.useRef(null),')
_STATE_NEW = ('__zoomPtrs=J.useRef(new Map()),'
              '__zoomGesture=J.useRef(null),'
              '__zoomLive=J.useRef(null),__zoomRaf=J.useRef(0),')

_STEP_OLD = ('__zoomStep=f=>__setZoomView(vw=>__wlfZoomAnchor('
             'vw,vw.k*f,.5,__zoomAh()/2,__zoomAh())),')
_STEP_NEW = ('__zoomStep=f=>{try{if(__zoomRaf.current)'
             'cancelAnimationFrame(__zoomRaf.current)}catch{}'
             '__zoomRaf.current=0;const base=__zoomLive.current||__zoomView;'
             '__zoomLive.current=null;'
             '__setZoomView(__wlfZoomAnchor(base,base.k*f,.5,'
             '__zoomAh()/2,__zoomAh()))},')

# handlers PD/PM/PU da v33, verbatim (ancora unica no main v34)
_HANDLERS_OLD = (
    '__zoomPD=ee=>{if(!__zoomOn)return;const pts=__zoomPtrs.current;'
    'pts.set(ee.pointerId,{x:ee.clientX,y:ee.clientY});'
    'if(pts.size===2){const ab=[...pts.values()];'
    '__zoomGesture.current={mode:"pinch",'
    'd:Math.hypot(ab[0].x-ab[1].x,ab[0].y-ab[1].y)||1,view:__zoomView,'
    'mid:{x:(ab[0].x+ab[1].x)/2,y:(ab[0].y+ab[1].y)/2}};'
    'N(null);A(null);E(-1);ee.stopPropagation();return}'
    'if(pts.size===1&&(r==="move"||r==="none")&&'
    '!ee.target?.closest?.(".wlf-draw__magnet,button,input"))'
    '__zoomGesture.current={mode:"pan",x:ee.clientX,y:ee.clientY,'
    'view:__zoomView}},'
    '__zoomPM=ee=>{const pts=__zoomPtrs.current;'
    'if(!pts.has(ee.pointerId))return;'
    'pts.set(ee.pointerId,{x:ee.clientX,y:ee.clientY});'
    'const g=__zoomGesture.current,el=__zoomPitch();'
    'if(!g||!el||!el.clientWidth)return;'
    'const rect=el.getBoundingClientRect(),ah=rect.height/rect.width;'
    'if(g.mode==="pinch"&&pts.size>=2){const ab=[...pts.values()],'
    'd=Math.hypot(ab[0].x-ab[1].x,ab[0].y-ab[1].y)||1,'
    'mid={x:(ab[0].x+ab[1].x)/2,y:(ab[0].y+ab[1].y)/2};'
    'let vw=__wlfZoomAnchor(g.view,g.view.k*d/g.d,'
    '(g.mid.x-rect.left)/rect.width,(g.mid.y-rect.top)/rect.width,ah);'
    'vw=__wlfZoomClamp({k:vw.k,'
    'l:vw.l+(mid.x-g.mid.x)/rect.width,'
    't:vw.t+(mid.y-g.mid.y)/rect.width},ah);'
    '__setZoomView(vw);ee.stopPropagation();ee.preventDefault?.()}'
    'else if(g.mode==="pan"&&pts.size===1)'
    '__setZoomView(__wlfZoomClamp({k:g.view.k,'
    'l:g.view.l+(ee.clientX-g.x)/rect.width,'
    't:g.view.t+(ee.clientY-g.y)/rect.width},ah))},'
    '__zoomPU=ee=>{__zoomPtrs.current.delete(ee.pointerId);'
    'if(__zoomPtrs.current.size===0)__zoomGesture.current=null;'
    'else if(__zoomGesture.current?.mode==="pinch")'
    '__zoomGesture.current={mode:"dead"}},'
)

_HANDLERS_NEW = (
    # rect medido 1x por gesto; vista aplicada via CSS vars no rAF,
    # sem setState durante o gesto; commit unico no fim.
    '__zoomRect=()=>{try{const el=__zoomPitch();'
    'if(!el||!el.clientWidth)return null;'
    'const r=el.getBoundingClientRect();'
    'return{left:r.left,top:r.top,width:r.width,ah:r.height/r.width}'
    '}catch{return null}},'
    '__zoomApply=vw=>{try{const el=__zoomPitch()'
    '?.querySelector?.(".wlf-splan__half.is-zoom");if(!el)return;'
    'const st=el.style;st.setProperty("--wlf-zoom-k",vw.k);'
    'st.setProperty("--wlf-zoom-l",vw.l);'
    'st.setProperty("--wlf-zoom-t",vw.t);'
    'st.setProperty("--wlf-zoom-tx",vw.l*100+"%")}catch{}},'
    '__zoomQueue=vw=>{__zoomLive.current=vw;'
    'if(__zoomRaf.current)return;'
    '__zoomRaf.current=requestAnimationFrame(()=>{'
    '__zoomRaf.current=0;const v=__zoomLive.current;'
    'if(v)__zoomApply(v)})},'
    '__zoomCommit=()=>{try{if(__zoomRaf.current)'
    'cancelAnimationFrame(__zoomRaf.current)}catch{}'
    '__zoomRaf.current=0;const v=__zoomLive.current;'
    '__zoomLive.current=null;'
    'try{__zoomPitch()?.classList?.remove("is-zooming")}catch{}'
    'if(v)__setZoomView(v)},'
    '__zoomBegin=()=>{try{__zoomPitch()?.classList?.add("is-zooming");'
    'if(!window.__wlfGestureGuard){window.__wlfGestureGuard=1;'
    'document.addEventListener("gesturestart",ev=>{try{'
    'if(document.querySelector(".wlf-splan__pitch.is-zooming"))'
    'ev.preventDefault()}catch{}},{passive:!1})}}catch{}},'
    '__zoomPD=ee=>{try{if(!__zoomOn)return;'
    'if(ee.target?.closest?.("button,input"))return;'
    'const pts=__zoomPtrs.current;'
    'if(pts.size>=2&&!pts.has(ee.pointerId))return;'
    'pts.set(ee.pointerId,{x:ee.clientX,y:ee.clientY});'
    'const view=__zoomLive.current||__zoomView;'
    'if(pts.size===2){const ab=[...pts.values()];'
    '__zoomGesture.current={mode:"pinch",'
    'd:Math.hypot(ab[0].x-ab[1].x,ab[0].y-ab[1].y)||1,view,'
    'mid:{x:(ab[0].x+ab[1].x)/2,y:(ab[0].y+ab[1].y)/2},'
    'rect:__zoomRect(),lastD:0,lastMid:null};'
    '__zoomBegin();N(null);A(null);E(-1);'
    'ee.stopPropagation();ee.preventDefault?.();return}'
    'if(pts.size===1&&(r==="move"||r==="none")&&'
    '!ee.target?.closest?.(".wlf-draw__magnet,button,input")){'
    '__zoomGesture.current={mode:"pan",x:ee.clientX,y:ee.clientY,'
    'view,rect:__zoomRect(),lastX:ee.clientX,lastY:ee.clientY};'
    '__zoomBegin()}}catch{}},'
    '__zoomPM=ee=>{try{const pts=__zoomPtrs.current;'
    'if(!pts.has(ee.pointerId))return;'
    'pts.set(ee.pointerId,{x:ee.clientX,y:ee.clientY});'
    'const g=__zoomGesture.current;'
    'if(!g||!g.rect||!g.rect.width)return;'
    'const rect=g.rect,ah=rect.ah;'
    'if(g.mode==="pinch"&&pts.size>=2){const ab=[...pts.values()],'
    'd=Math.hypot(ab[0].x-ab[1].x,ab[0].y-ab[1].y)||1,'
    'mid={x:(ab[0].x+ab[1].x)/2,y:(ab[0].y+ab[1].y)/2};'
    'if(Math.abs(d-g.lastD)<1&&g.lastMid&&'
    'Math.abs(mid.x-g.lastMid.x)<1&&Math.abs(mid.y-g.lastMid.y)<1)'
    '{ee.stopPropagation();return}'
    'g.lastD=d;g.lastMid=mid;'
    'let vw=__wlfZoomAnchor(g.view,g.view.k*d/g.d,'
    '(g.mid.x-rect.left)/rect.width,(g.mid.y-rect.top)/rect.width,ah);'
    'vw=__wlfZoomClamp({k:vw.k,'
    'l:vw.l+(mid.x-g.mid.x)/rect.width,'
    't:vw.t+(mid.y-g.mid.y)/rect.width},ah);'
    '__zoomQueue(vw);ee.stopPropagation();ee.preventDefault?.()}'
    'else if(g.mode==="pan"&&pts.size===1){'
    'if(Math.abs(ee.clientX-g.lastX)<1&&'
    'Math.abs(ee.clientY-g.lastY)<1)return;'
    'g.lastX=ee.clientX;g.lastY=ee.clientY;'
    '__zoomQueue(__wlfZoomClamp({k:g.view.k,'
    'l:g.view.l+(ee.clientX-g.x)/rect.width,'
    't:g.view.t+(ee.clientY-g.y)/rect.width},ah))}}catch{}},'
    '__zoomPU=ee=>{try{__zoomPtrs.current.delete(ee.pointerId);'
    'if(__zoomPtrs.current.size===0){'
    '__zoomGesture.current=null;__zoomCommit()}'
    'else if(__zoomGesture.current?.mode==="pinch"){'
    '__zoomGesture.current={mode:"dead"};__zoomCommit()}}catch{}},'
)

# Ampliar/Campo inteiro: descarta vista pendente do gesto
_LOST_OLD = 'onPointerUpCapture:__zoomPU,onPointerCancelCapture:__zoomPU,'
_LOST_NEW = ('onPointerUpCapture:__zoomPU,onPointerCancelCapture:__zoomPU,'
             'onLostPointerCapture:__zoomPU,')

_TOG_OLD = ('onClick:()=>{if(!__zoom)__setZoomView(__wlfZoomInit(e?.ball));'
            '__setZoom(!__zoom)}')
_TOG_NEW = ('onClick:()=>{__zoomLive.current=null;'
            'if(!__zoom)__setZoomView(__wlfZoomInit(e?.ball));'
            '__setZoom(!__zoom)}')

GESTO_PATCHES = [
    [[_STATE_OLD], _STATE_NEW, 1],
    [[_STEP_OLD], _STEP_NEW, 1],
    [[_HANDLERS_OLD], _HANDLERS_NEW, 1],
    [[_LOST_OLD], _LOST_NEW, 1],
    [[_TOG_OLD], _TOG_NEW, 1],
]

GESTO_CSS = r'''
/* v35 frente-gesto: durante pinca/pan, menos paint por frame.
   Rotulos/tags/linhas somem so no gesto e voltam no commit;
   contain:paint isola o repaint no half (ja overflow:hidden).
   Sem will-change: camada do board gigante residente custa
   memoria, que e justamente o pico que derruba a aba. */
@media (orientation:landscape) and (max-height:560px){
  .wlf-mobile .wlf-splan__half.is-zoom{contain:paint}
  .wlf-mobile .wlf-splan__pitch.is-zooming .wlf-splan__tag,
  .wlf-mobile .wlf-splan__pitch.is-zooming .wlf-splan__opptag,
  .wlf-mobile .wlf-splan__pitch.is-zooming .wlf-splan__flicktag,
  .wlf-mobile .wlf-splan__pitch.is-zooming .wlf-splan__opplink,
  .wlf-mobile .wlf-splan__pitch.is-zooming .wlf-splan__oppbadge{
    visibility:hidden;
  }
  .wlf-mobile .wlf-splan__pitch.is-zooming .wlf-puck__face,
  .wlf-mobile .wlf-splan__pitch.is-zooming .wlf-splan__opp{
    box-shadow:none;
  }
}
'''


def aplicar(text):
    for olds, new, want in GESTO_PATCHES:
        if text.count(new) == want:
            continue
        found = [old for old in olds if text.count(old) == want]
        if len(found) != 1:
            raise SystemExit(
                f'ancora esperada {want}x, achou '
                f'{[text.count(o) for o in olds]}: {olds[0][:70]}...')
        text = text.replace(found[0], new)
    return text

MAIN_PATCHES = MAIN_PATCHES + GESTO_PATCHES
MOBILE_CSS = MOBILE_CSS + GESTO_CSS

# ---- v36: abertura de partida serializada ----
#!/usr/bin/env python3
"""WLF v36 — frente-partida: abertura de partida serializada.

Sintoma (Patrick, iPhone 13 paisagem): clicar em passar/próximo jogo
no calendário trava e fecha antes de iniciar a primeira partida.

O que a v35 ainda fazia em PARALELO nesse caminho (main v35):
  - Cs (preparar próximo jogo): OS() disparado sem await JUNTO com
    prepareNextMatchInSlices() — parse dos chunks da partida
    (LiveMatchModal+deps ~836KB, view, Commentator) competindo com a
    simulação fatiada do mundo.
  - _0 (abrir a partida): Promise.all([OS(), GGn()]) — flush/espera
    do save worker junto com o parse dos módulos; e o autosave por
    timer podia disparar no meio do carregamento.
  - OS: etapas sequenciais, mas SEM timeout — chunk que pendura
    pendura a abertura (watch/stands/cerimônia idem, via finally).
  - Kd (simulação rápida): cWe() sem evict, sem pausa, sem timeout.

Correção (só mobile bT(); desktop = caminho original):
  1. __wlfMatchSeq: executor de etapas um-a-um com pausa p/ GC,
     timeout por etapa, teto total, botão de escape e cartão de
     etapas honesto em pt-BR (progresso = etapas concluídas/total,
     sem timer falso). Etapa que estoura NÃO empilha a próxima em
     cima do import em voo (resto é pulado e carrega sob demanda,
     como na pré-carga v11); etapa que falha degrada só ela, salvo
     abortOnError. Nunca lança, nunca tela eterna.
  2. Cs: sem OS() em paralelo; evict agressivo antes de preparar e
     evict+pausa depois da simulação, antes de devolver o hub.
  3. _0: salvar (só se o gate de dias do autosave estiver devido —
     flushSave(!1) + espera do save worker GGn) -> pausa -> evict ->
     tela da partida (cWe) -> abre a tela (f(!0)) -> só então, em
     cadeia de fundo com o mesmo cartão, 3D (rSe) e comentários
     (Inr), qualidade final cheia, sem travar a abertura. Escape/
     timeout abre a tela pelo caminho antigo (Suspense carrega sob
     demanda); rejeição do cWe mantém o fallback existente
     (playMatchWithoutScreen/playBannedMatchInSlices).
  4. Kd: evict+pausa, cWe com timeout/escape, mesma cadeia de fundo.
  5. $0 (avançar no calendário): evict agressivo antes de caminhar
     quando o destino alcança o dia do próximo jogo do usuário.
  6. OS: mesmas etapas de sempre, agora com timeout por etapa e
     teto total — quem espera no finally sempre é liberado.

Limites honestos: workers pesados e faces da partida nascem dentro
do chunk LiveMatchModal (não patchável pelo deploy main+entrada+css).
O gate global de workers da v10 NÃO é reintroduzido (a v11 o removeu
de propósito: workers nativos, serialização é por etapas). Aqui a
serialização garante que save, simulação, parse de módulos e mount
da tela não coincidem; dentro do modal, quem manda é o chunk.
Mod normal (fotos/escudos sob demanda do próprio jogo), qualidade
cheia (adiar sim, rebaixar não), autosave por dias intacto, formato
de save intacto. Reversão: retirar a soma PARTIDA_PATCHES.
"""

# ------------------------------------------------------------- P1 helper
_HELPER_OLD = 'globalThis.__wlfYield=ms=>new Promise(r=>setTimeout(r,ms));'

HELPER_JS = r'''
;/*v36-partida*/globalThis.__wlfMatchSeq=(()=>{let token=0;
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
function overlay(title,steps,escapeLabel,onEscape,bg){try{
if(typeof document==="undefined"||!document.body)return null;
document.getElementById("wlf-matchload")?.remove();
const el=document.createElement("div");el.id="wlf-matchload";
el.setAttribute("role","status");el.setAttribute("aria-live","polite");
el.style.cssText=(bg?"position:fixed;left:6px;bottom:14px;pointer-events:none;opacity:.94;":"position:fixed;left:50%;bottom:14px;transform:translateX(-50%);")+"z-index:99980;background:rgba(8,14,24,.94);color:#fff;border:1px solid rgba(255,255,255,.18);border-radius:14px;padding:10px 14px;font:600 13px/1.4 system-ui,sans-serif;min-width:min(340px,88vw);max-width:88vw;box-shadow:0 10px 30px rgba(0,0,0,.45)";
const t=document.createElement("div");t.textContent=title;el.append(t);
const rows=steps.map(s=>{const r=document.createElement("div");
r.style.cssText="opacity:.65;font-weight:500;display:flex;justify-content:space-between;gap:12px";
const a=document.createElement("span");a.textContent=s.label;
const b=document.createElement("span");b.textContent="aguardando";
r.append(a,b);el.append(r);return{r,b}});
const bar=document.createElement("div");
bar.style.cssText="height:5px;border-radius:99px;background:rgba(255,255,255,.18);margin-top:8px;overflow:hidden";
const fill=document.createElement("div");
fill.style.cssText="height:100%;width:0%;background:#46ce8c;border-radius:99px;transition:width .3s";
bar.append(fill);el.append(bar);
const btn=document.createElement("button");btn.type="button";
btn.textContent=escapeLabel;
btn.style.cssText="pointer-events:auto;margin-top:8px;padding:7px 14px;border-radius:99px;cursor:pointer;border:1px solid rgba(255,255,255,.35);background:transparent;color:#e7f7fa;font:600 12px system-ui,sans-serif";
btn.addEventListener("click",onEscape);el.append(btn);
document.body.append(el);
const label={carregando:"carregando…",pronto:"pronto",
demorou:"demorou — seguindo",falhou:"falhou — seguindo",pulado:"pulado"};
return{set(i,state,done,total){try{
rows[i].b.textContent=label[state]||state;
rows[i].r.style.opacity=state==="carregando"?"1":".75";
fill.style.width=(total?Math.round(100*done/total):100)+"%"}catch{}},
remove(){try{el.remove()}catch{}}}}catch{return null}}
return async(steps,opts={})=>{const my=++token;
const deadline=Date.now()+(opts.cap||45000);let escaped=false;
const doEscape=()=>{escaped=true};
try{opts.onEscapeReady?.(doEscape)}catch{}
const ui=opts.overlay===false?null:overlay(
opts.title||"Preparando a partida",steps,
opts.escape||"Abrir sem esperar",doEscape,opts.bg);
const results=[];let done=0,stop=false;
const mark=(i,state)=>{try{opts.onStep?.(i,state,steps[i])}catch{}
if(my===token)ui?.set(i,state,done,steps.length)};
try{for(let i=0;i<steps.length;i++){const s=steps[i];
if(stop||escaped||Date.now()>=deadline){
results.push({status:"skipped"});
done++;mark(i,"pulado");continue}
mark(i,"carregando");
const budget=Math.max(1,Math.min(s.timeout||20000,deadline-Date.now()));
let timer=0;
const race=new Promise(res=>{
timer=setTimeout(()=>res({status:"timeout"}),budget)});
const work=Promise.resolve().then(()=>s.run()).then(
v=>({status:"fulfilled",value:v}),
e=>({status:"rejected",reason:e}));
const esc=new Promise(res=>{const iv=setInterval(()=>{
if(escaped||(opts.bg&&my!==token)){clearInterval(iv);
res({status:"escaped"})}},120);
work.then(()=>clearInterval(iv));race.then(()=>clearInterval(iv))});
const r=await Promise.race([work,race,esc]);clearTimeout(timer);
results.push(r);done++;
mark(i,r.status==="fulfilled"?"pronto":
r.status==="timeout"?"demorou":
r.status==="escaped"?"pulado":"falhou");
if(r.status==="escaped")stop=true;
else if(r.status==="timeout"&&!s.continueOnTimeout)stop=true;
else if(r.status==="rejected"&&s.abortOnError)stop=true;
if(!stop&&s.pause)await sleep(s.pause);
}}catch(e){while(results.length<steps.length)
results.push({status:"rejected",reason:e})}
finally{if(my===token){await sleep(opts.hold??350);ui?.remove()}}
return results}})();
'''

_HELPER_NEW = _HELPER_OLD + HELPER_JS

# ------------------------------------------------------------- P2 OS
_OS_OLD = (
    'OS=()=>bT()?(async()=>{fe.evictTransientCaches(!0);'
    'await __wlfYield(200);'
    'globalThis.__wlfProgOn&&__wlfProg(2,"Carregando a partida…",'
    '"Preparando a partida");'
    'const a=await Promise.allSettled([cWe()]);await __wlfYield(120);'
    'globalThis.__wlfProgOn&&__wlfProg(3,"Montando o estádio da partida…",'
    '"Preparando a partida");'
    'const b=await Promise.allSettled([rSe()]);await __wlfYield(80);'
    'const c=await Promise.allSettled([Inr()]);return[a[0],b[0],c[0]]})()'
    ':Promise.allSettled([cWe(),rSe(),Inr()])'
)
_OS_NEW = (
    '/*v36-partida*/OS=()=>bT()?__wlfMatchSeq(['
    '{label:"Liberando memória",run:async()=>{'
    'fe.evictTransientCaches(!0);await __wlfYield(200)},'
    'timeout:5e3,pause:100,continueOnTimeout:!0},'
    '{label:"Carregando a tela da partida",run:()=>{'
    'globalThis.__wlfProgOn&&__wlfProg(2,"Carregando a partida…",'
    '"Preparando a partida");return cWe()},timeout:2e4,pause:150},'
    '{label:"Carregando o 3D da partida",run:()=>{'
    'globalThis.__wlfProgOn&&__wlfProg(3,"Montando o estádio da partida…",'
    '"Preparando a partida");return rSe()},timeout:2e4,pause:100},'
    '{label:"Carregando os comentários",run:()=>Inr(),timeout:12e3,pause:0}'
    '],{overlay:!1,cap:55e3,hold:0}).then(r=>[r[1],r[2],r[3]])'
    ':Promise.allSettled([cWe(),rSe(),Inr()])'
)

# ------------------------------------------------------------- P3 _0
_FALLBACK = (
    'R3(ie.reason,"matchScreenLoad"),Ej();let Pe=!1;'
    'return await Eq(async()=>{Pe=fe.touchlineBanned()'
    '?!!await fe.playBannedMatchInSlices()'
    ':fe.playMatchWithoutScreen()},"matchScreenLoad")'
    '&&Pe&&ii(w("crash.matchScreen"),!1),!1'
)
_0_OLD = (
    '_0=async()=>{bT()&&__wlfProg(1,"Liberando memória…",'
    '"Preparando a partida");'
    'const[[ie]]=await Promise.all([OS(),GGn()]);'
    'bT()&&(__wlfProg(4,"Abrindo a partida…","Preparando a partida"),'
    'setTimeout(()=>__wlfProg(0),700));'
    'if(ie.status==="rejected"){' + _FALLBACK + '}'
    'return fe.evictTransientCaches(!0),f(!0),!0}'
)
_BG_CHAIN = (
    '__wlfMatchSeq(['
    '{label:"Carregando o 3D da partida",run:()=>rSe(),'
    'timeout:2e4,pause:200},'
    '{label:"Carregando os comentários",run:()=>Inr(),timeout:12e3,pause:0}'
    '],{title:"Partida aberta — terminando de preparar",cap:35e3,'
    'escape:"Fechar aviso",bg:!0,hold:600})'
)
_0_NEW = (
    '/*v36-partida*/_0=async()=>{'
    'if(!bT()){const[[ie]]=await Promise.all([OS(),GGn()]);'
    'if(ie.status!=="rejected")return fe.evictTransientCaches(!0),f(!0),!0;'
    + _FALLBACK + '}'
    'try{__wlfProg(0);fe.holdSavesForMoment(!0)}catch{}'
    'const res=await __wlfMatchSeq(['
    '{label:"Conferindo o salvamento",run:async()=>{'
    'try{if(fe.autosaveDue?.())await fe.flushSave(!1)}catch{}'
    'await GGn()},timeout:2e4,pause:250,continueOnTimeout:!0},'
    '{label:"Liberando memória",run:async()=>{'
    'fe.evictTransientCaches(!0);await __wlfYield(200)},'
    'timeout:5e3,pause:150,continueOnTimeout:!0},'
    '{label:"Carregando a tela da partida",run:()=>cWe(),'
    'timeout:2e4,pause:200,abortOnError:!0}'
    '],{title:"Preparando a partida",cap:45e3,'
    'escape:"Abrir sem esperar",hold:0});'
    'const ie=res[2]||{status:"skipped"};'
    'if(ie.status==="rejected"){' + _FALLBACK + '}'
    'fe.evictTransientCaches(!0),f(!0);'
    'ie.status==="fulfilled"&&' + _BG_CHAIN + ';'
    'return!0}'
)

# ------------------------------------------------------------- P4 Cs
_CS_OLD = (
    'Cs=async()=>{if(Lo.current)return!1;Lo.current=!0;'
    'const ie=fe.currentDate();mIe(),'
    'io({from:ie,to:ie,date:ie,title:w("ui.preparingWorld"),match:!0}),'
    'OS(),await Are();'
    'try{return await Eq(()=>fe.prepareNextMatchInSlices(),"openMatch",!0)'
    '?!Sn(fe.getState())&&!!fe.nextUserMatch():!1}'
    'finally{io(null),Lo.current=!1}}'
)
_CS_NEW = (
    '/*v36-partida*/Cs=async()=>{if(Lo.current)return!1;Lo.current=!0;'
    'const ie=fe.currentDate();mIe(),'
    'io({from:ie,to:ie,date:ie,title:w("ui.preparingWorld"),match:!0}),'
    'bT()&&fe.evictTransientCaches(!0),await Are();'
    'try{const ok=await Eq(()=>fe.prepareNextMatchInSlices(),'
    '"openMatch",!0);'
    'if(ok&&bT()){fe.evictTransientCaches(!0);await __wlfYield(250)}'
    'return ok?!Sn(fe.getState())&&!!fe.nextUserMatch():!1}'
    'finally{io(null),Lo.current=!1}}'
)

# ------------------------------------------------------------- P5 Kd
_KD_OLD = (
    'Kd=(ie="FLOW",Pe="full")=>{if(tl()||Lo.current)return;'
    'Lo.current=!0,g(ie),_(Pe),Ej();const ma=F?.kind==="youth";'
    'cWe().catch(()=>{}).finally(()=>{Lo.current=!1,p(!0),Ia(!1),'
    'da(null),ot(!1),O(null),ma?x(!0):f(!0)})}'
)
_KD_NEW = (
    '/*v36-partida*/Kd=(ie="FLOW",Pe="full")=>{'
    'if(tl()||Lo.current)return;'
    'Lo.current=!0,g(ie),_(Pe),Ej();const ma=F?.kind==="youth";'
    'const abrir=res=>{Lo.current=!1,p(!0),Ia(!1),da(null),ot(!1),'
    'O(null),ma?x(!0):f(!0);'
    'res?.[1]?.status==="fulfilled"&&' + _BG_CHAIN + '};'
    'bT()?__wlfMatchSeq(['
    '{label:"Liberando memória",run:async()=>{'
    'fe.evictTransientCaches(!0);await __wlfYield(200)},'
    'timeout:5e3,pause:150,continueOnTimeout:!0},'
    '{label:"Carregando a tela da partida",run:()=>cWe(),'
    'timeout:2e4,pause:200}'
    '],{title:"Preparando a partida",cap:35e3,'
    'escape:"Abrir sem esperar",hold:0}).then(abrir,()=>abrir(null))'
    ':cWe().catch(()=>{}).finally(()=>abrir(null))}'
)

# ------------------------------------------------- P6 $0 evict pré-avanço
_ADV_OLD = 'rt>ma&&(mIe(),io({from:ma,to:rt,date:ma,'
_ADV_NEW = (
    'rt>ma&&(bT()&&fe.nextUserMatch()?.date<=rt&&'
    'fe.evictTransientCaches(!0),/*v36-partida*/mIe(),'
    'io({from:ma,to:rt,date:ma,'
)

PARTIDA_PATCHES = [
    [[_HELPER_OLD], _HELPER_NEW, 1],
    [[_OS_OLD], _OS_NEW, 1],
    [[_0_OLD], _0_NEW, 1],
    [[_CS_OLD], _CS_NEW, 1],
    [[_KD_OLD], _KD_NEW, 1],
    [[_ADV_OLD], _ADV_NEW, 1],
]


def aplicar(text):
    """Aplica PARTIDA_PATCHES sobre o main v35 (idempotente)."""
    for olds, new, want in PARTIDA_PATCHES:
        if text.count(new) == want:
            continue
        found = [old for old in olds if text.count(old) == want]
        if len(found) != 1:
            raise SystemExit(
                f'ancora esperada {want}x, achou '
                f'{[text.count(o) for o in olds]}: {olds[0][:70]}...')
        text = text.replace(found[0], new)
    return text

A3_MAPDEPS = [
    (['const cWe=()=>pe(()=>import("./LiveMatchModal-D3O0stCa.js"),__vite__mapDeps([121,110,122,28,11,16,8,7,1,2,9,3,67,45,68,114,6,12,19,18,87,92,123]))'],
     'const cWe=()=>pe(()=>import("./LiveMatchModal-D3O0stCa.js"),__vite__mapDeps([68,123]))',
     1),
    (['Inr=()=>pe(()=>import("./Commentator-BTghuqFF.js").then(e=>e.a),__vite__mapDeps([19,1,2,18]))'],
     'Inr=()=>pe(()=>import("./Commentator-BTghuqFF.js").then(e=>e.a),[])',
     1),
    (['const a=await pe(()=>import("./stage-DzRMlpzf.js"),__vite__mapDeps([26,1,2,11,12,16,8,7,9,3,15,10,17,4,18,27,5,28]))'],
     'const a=await pe(()=>import("./stage-DzRMlpzf.js"),[])',
     1),
]


PARTIDA_PATCHES = PARTIDA_PATCHES + A3_MAPDEPS

MAIN_PATCHES = MAIN_PATCHES + PARTIDA_PATCHES

def patch_main(path):
    text = open(path, encoding='utf-8').read()
    for idx, (olds, new, want) in enumerate(MAIN_PATCHES):
        if new in text:
            if text.count(new) != want:
                raise SystemExit(f'{path}: patch novo ocorre {text.count(new)}x, esperado {want}: {new[:60]}...')
            print(f'{path}: patch ja aplicado, pulando')
            continue
        if idx in _FAM_PRE and _FAM_PRE[idx] in text:
            print(f'{path}: camada pre-FAM ja aplicada, pulando')
            continue
        found = [old for old in olds if text.count(old) == want]
        if len(found) > 1:
            found = [max(found, key=len)]
        if len(found) != 1 and (new[:60] in text or ('Ue=async' in olds[0] and '__wlfStadiumLive' in text)):
            print(f'{path}: patch ja aplicado (editado depois), pulando')
            continue
        if len(found) != 1:
            counts = [text.count(old) for old in olds]
            raise SystemExit(f'{path}: padrao esperado {want}x, achou {counts}: {olds[0][:60]}...')
        text = text.replace(found[0], new)
        print(f'{path}: patch aplicado')
    open(path, 'w', encoding='utf-8').write(text)


# ---- v29 cache/PWA + renderizacao FUNCOES ----
# Causa: SW serve /assets/* force-cache e o main mantem o mesmo nome
# entre deploys -> PWA roda main antigo para sempre (FUNCOES v28 nao
# aparecia). Cura no entrada (auto-cura 1x/build, sem tocar
# save/IDB/OPFS) + badge "WLF v29" + marcador no main.
# Render: flex:none nos filhos do form, seletor 38px de verdade,
# reset de rolagem ao trocar de plano. Remover as somas volta a v28.
# WLF v29 — frente CACHE/PWA: integracao no tools/patch-ios-save.py
# (a partir do patch-ios-save-v28-fix.py). NAO e um arquivo novo servido
# ao jogo: o coordenador cola este bloco no patch e chama
# patch_entrada_v29(text) dentro de patch_entrada(), DEPOIS do loop
# PERF_PATCHES_ENTRADA e ANTES do open(path, "w") final.
#
# Por que ali: patch_entrada() trunca o entrada a partir de
# "const landscape" e substitui pelo ENTRADA_UX; tudo da v29 fica ANTES
# desse marcador (boot), entao sobrevive a re-execucoes do patch.
# Idempotente: se o marcador WLF_BUILD ja esta no texto, nao mexe.
# Reversao: remover a chamada (e o MOBILE_CSS + V29_CSS) e redeployar.
#
# Opcional, recomendado: embutir o marcador exato da build no main,
# somando a MAIN_PATCHES uma entrada ancorada num trecho unico, ex.:
#   [["function hb(e,a=!1){"], "/*WLF_BUILD_v37*/function hb(e,a=!1){", 1]]
# (conferir unicidade da ancora no bundle da vez). Sem isso, a cura
# aceita o marcador de recurso "wlf-splan__roles" (secao FUNCOES, v28+).

V29_ENTRADA = r'''
// WLF v29 — frente CACHE/PWA: auto-cura do cache HTTP do main (entrada.js).
//
// Problema (auditoria.md): o SW serve /assets/* com cache:"force-cache"
// (cache HTTP mesmo vencido, para sempre) e o main mantem o mesmo nome
// hasheado entre deploys (main-QO8AsoDG.js editado em lugar pelo patch).
// Resultado: entrada novo (shell network-first) + main velho para sempre.
// Cache-bust por query (main.js?v=29) NAO serve: os chunks lazy importam
// "./main-QO8AsoDG.js" plain e carregariam uma segunda copia stale.
//
// Cura, 1x por build, antes do ensurePrivateGame():
//  1. Se ha SW controlando a pagina: desregistra e recarrega 1x
//     (guard em sessionStorage). Desregistrar NAO apaga OPFS (pacote/mod),
//     IndexedDB (save) nem localStorage — so tira o interceptador.
//  2. Sem SW controlando, busca as URLs PLAIN com cache:"reload":
//     index + mobile.css + main. Isso ignora o cache HTTP (inclusive a
//     entrada "immutable" de 1 ano vinda do fallback OPFS) e ATUALIZA a
//     entrada do cache HTTP sob a URL plain. Depois o boot normal
//     re-registra o SW e o force-cache dele passa a servir os bytes novos.
//  3. Confere um marcador da build no stream do main (sem guardar os
//     20 MB em RAM: leitura em fluxo, so o rabo de sobreposicao fica).
//     Sem marcador ou sem rede: NAO marca a build como vista, o jogo abre
//     na versao antiga (OPFS) e tenta de novo numa proxima abertura
//     (throttle de 1 h apos falha, para nao recarregar a cada abertura
//     offline).
//  4. Badge discreto "WLF v29" no canto (wlfBuildBadge, chamado apos o
//     import do index) para o Patrick/coordenador saberem qual build
//     esta rodando de verdade no aparelho.
//
// NUNCA apaga IndexedDB/OPFS/save. A unica limpeza e Cache Storage
// (caches.*), que o SW atual nem usa — feita so por higiene na cura.
// Reversao: remover a camada V29 do patch (integracao.py) e redeployar;
// o marcador localStorage wlf.build fica inerte.
//
// A cada release futura: trocar WLF_BUILD (ex.: "v30") e, idealmente,
// o coordenador embutir o comentario /*WLF_BUILD_v30*/ no main via
// MAIN_PATCHES; sem isso, o marcador de recurso abaixo continua valendo
// enquanto a secao FUNCOES existir no main.

const WLF_BUILD = "v37";
const WLF_BUILD_MARKERS = ["WLF_BUILD_" + WLF_BUILD, "wlf-splan__roles"];
const WLF_HEAL_URLS = [
  "/assets/index-DfLvwi3l.js",
  "/mobile.css",
  "/assets/main-QO8AsoDG.js", // por ultimo: e ele que carrega o marcador
];
const WLF_HEAL_FAIL_THROTTLE_MS = 60 * 60 * 1000;

function wlfBuildSeen() {
  try { return localStorage.getItem("wlf.build"); } catch { return null; }
}

// Le o corpo em fluxo descartando os bytes (atualiza o cache HTTP sem
// segurar 20 MB em RAM) e procura os marcadores com sobreposicao de rabo.
async function wlfReloadFetch(url, aviso, markers) {
  const ctrl = typeof AbortController !== "undefined" ? new AbortController() : null;
  const timer = ctrl ? setTimeout(() => ctrl.abort(), 180000) : 0;
  try {
    const res = await fetch(url, { cache: "reload", signal: ctrl?.signal });
    if (!res.ok) throw Error(url + " HTTP " + res.status);
    const total = Number(res.headers?.get?.("content-length")) || 0;
    let done = 0, found = !markers?.length, tail = "", lastShown = -1;
    const decoder = markers?.length ? new TextDecoder() : null;
    const scan = (text) => {
      if (found || !text) return;
      const hay = tail + text;
      if (markers.some((m) => hay.includes(m))) found = true;
      tail = hay.slice(-64);
    };
    if (res.body?.getReader) {
      const reader = res.body.getReader();
      for (;;) {
        const { done: fim, value } = await reader.read();
        if (fim) break;
        done += value.byteLength;
        if (decoder && !found) scan(decoder.decode(value, { stream: true }));
        if (aviso && total > 1024 * 1024) {
          const pct = Math.floor((100 * done) / total);
          if (pct !== lastShown && pct % 5 === 0) {
            lastShown = pct;
            aviso.textContent =
              "Atualizando o jogo (" + WLF_BUILD + ")… " + pct + "%";
          }
        }
      }
      if (decoder && !found) scan(decoder.decode());
    } else {
      const buf = await res.arrayBuffer();
      if (decoder) scan(decoder.decode(buf));
    }
    return found;
  } finally {
    if (timer) clearTimeout(timer);
  }
}

async function wlfHealCache(aviso) {
  // SW novo no futuro: pede update a cada abertura e ao voltar ao app,
  // sem recarregar a pagina (o SW atual ja faz skipWaiting+claim; a
  // proxima abertura usa o SW novo). Nao bloqueia o boot.
  try {
    const sw = navigator.serviceWorker;
    if (sw?.getRegistration) {
      const pedir = () =>
        sw.getRegistration().then((r) => r?.update?.()).catch(() => {});
      pedir();
      let ultimo = Date.now();
      document.addEventListener?.("visibilitychange", () => {
        if (document.visibilityState === "visible" &&
            Date.now() - ultimo > 5 * 60 * 1000) {
          ultimo = Date.now();
          pedir();
        }
      });
    }
  } catch {}

  if (wlfBuildSeen() === WLF_BUILD) return;

  const guardKey = "wlf.heal." + WLF_BUILD;
  let guard = null;
  try { guard = sessionStorage.getItem(guardKey); } catch {}

  if (!guard) {
    let falhouEm = 0;
    try { falhouEm = Number(localStorage.getItem("wlf.heal.fail")) || 0; } catch {}
    if (Date.now() - falhouEm < WLF_HEAL_FAIL_THROTTLE_MS) return;
  }

  const controlado = !!navigator.serviceWorker?.controller;
  if (controlado && !guard) {
    // Tira o interceptador e recarrega 1x. OPFS/IndexedDB/save intactos:
    // unregister() nao apaga armazenamento nenhum da origem.
    try { sessionStorage.setItem(guardKey, "1"); } catch {}
    if (aviso) aviso.textContent = "Atualizando o jogo (" + WLF_BUILD + ")…";
    try {
      const regs = await navigator.serviceWorker.getRegistrations();
      await Promise.all(regs.map((r) => r.unregister().catch(() => false)));
    } catch {}
    location.reload();
    await new Promise(() => {}); // nao segue o boot nesta pagina
    return;
  }

  // Sem SW controlando: refresh das URLs plain direto no cache HTTP.
  try {
    if (aviso) aviso.textContent = "Atualizando o jogo (" + WLF_BUILD + ")…";
    // Higiene apenas: o SW atual nao usa Cache Storage (auditoria.md).
    // Save e IndexedDB, pacote/mod e OPFS — nada disso e tocado aqui.
    try {
      if (typeof caches !== "undefined") {
        for (const nome of await caches.keys()) await caches.delete(nome);
      }
    } catch {}
    let marcadorOk = false;
    for (const url of WLF_HEAL_URLS) {
      const ehMain = url.endsWith("main-QO8AsoDG.js");
      const achou = await wlfReloadFetch(
        url, aviso, ehMain ? WLF_BUILD_MARKERS : null);
      if (ehMain) marcadorOk = achou;
    }
    if (!marcadorOk) throw Error("marcador da build nao encontrado no main");
    try {
      localStorage.setItem("wlf.build", WLF_BUILD);
      localStorage.removeItem("wlf.heal.fail");
      sessionStorage.removeItem(guardKey);
    } catch {}
    if (aviso) aviso.textContent = "Carregando clubes e transmissões…";
  } catch (e) {
    // Offline ou main ainda antigo no servidor: abre o jogo como esta
    // (OPFS) e tenta de novo depois do throttle. Nunca trava a abertura.
    try {
      localStorage.setItem("wlf.heal.fail", String(Date.now()));
      sessionStorage.removeItem(guardKey);
    } catch {}
    if (aviso) aviso.textContent = "Carregando clubes e transmissões…";
  }
}


function wlfSplanTopo() {
  try {
    var forms = document.querySelectorAll(".wlf-mobile .wlf-splan__side .wlf-splan__form");
    forms.forEach(function (f) {
      if (!f.dataset.wlfTopo) {
        f.dataset.wlfTopo = "1";
        f.scrollTop = 0;
        requestAnimationFrame(function () { f.scrollTop = 0; });
      }
    });
  } catch {}
}
try {
  new MutationObserver(function () { wlfSplanTopo(); })
    .observe(document.documentElement, { childList: true, subtree: true });
} catch {}

function wlfBuildBadge() {
  try {
    if (document.getElementById("wlf-build-badge")) return;
    const d = document.createElement("div");
    d.id = "wlf-build-badge";
    d.textContent = "WLF " + WLF_BUILD;
    d.title = "Build do jogo rodando neste aparelho";
    // Estilo inline de proposito: nao depende do mobile.css (que pode
    // ser justamente o arquivo stale). mobile-v29.css traz o mesmo
    // visual como camada, para quem preferir manter no CSS.
    d.style.cssText =
      "position:fixed;left:6px;z-index:99990;pointer-events:none;" +
      "bottom:calc(env(safe-area-inset-bottom,0px) + 6px);" +
      "font:600 10px system-ui,sans-serif;letter-spacing:.04em;" +
      "color:#e7f7fa;opacity:.55;background:rgba(13,23,31,.55);" +
      "padding:2px 6px;border-radius:999px";
    document.body.append(d);
    globalThis.__wlfBuild = WLF_BUILD;
  } catch {}
}
'''

V29_CSS = r'''
/* WLF v29 — frente CACHE/PWA (fragmento ADITIVO: colar no FIM do
   MOBILE_CSS do patch, como as camadas anteriores).
   Badge de build criado pelo entrada (wlfBuildBadge). O entrada ja
   aplica o mesmo visual inline, porque o mobile.css pode ser o arquivo
   stale; este bloco e a versao mantida em CSS e vence o inline apenas
   onde usar !important — aqui, so reforca posicao/seguranca em paisagem
   baixa sem mudar o desenho. */
#wlf-build-badge {
  position: fixed !important;
  left: 6px !important;
  bottom: calc(env(safe-area-inset-bottom, 0px) + 6px) !important;
  z-index: 99990 !important;
  pointer-events: none !important;
  user-select: none;
  -webkit-user-select: none;
}
'''

# MOBILE_CSS = MOBILE_CSS + V29_CSS   # junto das outras somas de CSS


def patch_entrada_v29(text):
    if "const WLF_BUILD" in text:
        print("entrada: camada v29 cache ja presente, pulando")
        return text
    boot_old = "try{\nawait ensurePrivateGame();"
    boot_new = V29_ENTRADA + "\nawait wlfHealCache(aviso);\n" + boot_old
    if text.count(boot_old) != 1:
        raise SystemExit(
            f"entrada: ancora de boot v29 achou {text.count(boot_old)}x")
    text = text.replace(boot_old, boot_new)
    import_old = (
        "aviso.textContent='Preparando o jogo…';\n"
        "await import('/assets/index-DfLvwi3l.js');"
        "await wlfPreload3D(aviso)")
    import_new = (
        "aviso.textContent='Preparando o jogo…';\n"
        "await import('/assets/index-DfLvwi3l.js');"
        "wlfBuildBadge();wlfSplanTopo();await wlfPreload3D(aviso)")
    if text.count(import_old) != 1:
        raise SystemExit(
            f"entrada: ancora de import v29 achou {text.count(import_old)}x")
    text = text.replace(import_old, import_new)
    print("entrada: camada v29 cache aplicada")
    return text


# Chamada dentro de patch_entrada(), depois do loop PERF_PATCHES_ENTRADA:
#     text = patch_entrada_v29(text)
#     open(path, "w", encoding="utf-8").write(text)


V29_RENDER_CSS = '/* WLF v29 frente RENDERIZACAO — painel FUNCOES (bola parada), mobile.\n   Aditivo: anexar ao fim do MOBILE_CSS (depois de PAINEL_FUNCOES_CSS).\n   So paisagem baixa do shell mobile; desktop intacto.\n   Motivos (auditoria.md nesta pasta):\n   1) .wlf-splan__form e flex-column rolavel e os filhos nao tinham\n      flex:none — dependiam do min-height:auto (risco de encolhimento\n      no WebKit, a secao some/cola no resto).\n   2) O min-height:38/40px do PAINEL_FUNCOES_CSS nunca valia: a regra\n      generica .wlf-dropdown{min-height:44px!important} vencia. Linha\n      real = 44px, secao FUNCOES ~705px num formulario visivel de\n      ~234px. Aqui 38px com especificidade maior, tambem !important.\n   3) .wlf-panel tem content-visibility:auto em paisagem coarse;\n      painel do splan contem o formulario rolavel — isentar.\n   4) overflow-anchor:none + justify-content:flex-start: topo sempre\n      alcancavel, sem ancoragem empurrando a rolagem. */\n@media (orientation:landscape) and (max-height:560px){\n  .wlf-mobile .wlf-splan>.wlf-panel{\n    content-visibility:visible;\n    contain-intrinsic-size:none;\n  }\n  .wlf-mobile .wlf-splan__form{\n    justify-content:flex-start;\n    overflow-anchor:none;\n    scroll-padding-top:0;\n  }\n  .wlf-mobile .wlf-splan__form>*,\n  .wlf-mobile .wlf-splan__roles>*{\n    flex:none;\n  }\n  .wlf-mobile .wlf-splan__rolerow{\n    grid-template-columns:76px minmax(0,1fr);\n  }\n  .wlf-mobile .wlf-splan__rolerow .wlf-dropdown{\n    height:38px!important;\n    min-height:38px!important;\n    min-width:0!important;\n    width:100%;\n  }\n}\n'

V29_MAIN_PATCHES = [
  [["function hb(e,a=!1){"], "/*WLF_BUILD_v37*/function hb(e,a=!1){", 1],
  [["toolsRef=J.useRef(null)"], "toolsRef=J.useRef(null),formRef=J.useRef(null)", 1],
  [["J.useEffect(()=>{k(null),setSelM(-1)},[A?.id])"],
    "J.useEffect(()=>{k(null),setSelM(-1);if(formRef.current)formRef.current.scrollTop=0},[A?.id])", 1],
  [['m.jsxs(Ac,{className:"wlf-splan__form",children:[!i&&m.jsxs(m.Fragment,{children:[__funcoes,'],
    'm.jsxs(Ac,{ref:formRef,className:"wlf-splan__form",children:[!i&&m.jsxs(m.Fragment,{children:[__funcoes,', 1],
]
V29B_CSS = '\n/* v29b mobile: FUNCOES visivel de primeira no shell mobile.\n   Painel direito mais largo, secao em 2 colunas compactas (12 linhas\n   viram 6), filhos sem encolher, topo alcancavel. */\n@media (orientation:landscape) and (max-height:560px){\n  .wlf-mobile .wlf-splan{\n    grid-template-columns:158px minmax(0,1fr) 252px!important;\n  }\n  .wlf-mobile .wlf-splan__form{scroll-behavior:auto}\n  .wlf-mobile .wlf-splan__roles{\n    display:grid!important;\n    grid-template-columns:minmax(0,1fr) minmax(0,1fr);\n    gap:5px 6px;\n    flex:none!important;\n    height:auto!important;\n    min-height:min-content!important;\n    overflow:visible!important;\n    position:relative;\n    z-index:1;\n  }\n  .wlf-mobile .wlf-splan__roles>h3,\n  .wlf-mobile .wlf-splan__roles>.wlf-splan__note,\n  .wlf-mobile .wlf-splan__roles>*:last-child{\n    grid-column:1/-1;\n  }\n  .wlf-mobile .wlf-splan__rolerow{\n    display:flex!important;\n    flex-direction:column;\n    align-items:stretch;\n    gap:2px;\n    min-width:0;\n  }\n  .wlf-mobile .wlf-splan__rolelabel{font-size:10px}\n  .wlf-mobile .wlf-splan__rolerow .wlf-dropdown{\n    height:36px!important;\n    min-height:36px!important;\n    min-width:0!important;\n    width:100%!important;\n  }\n}\n'
MAIN_PATCHES = MAIN_PATCHES + V29_MAIN_PATCHES
MOBILE_CSS = MOBILE_CSS + V29_CSS + V29_RENDER_CSS + V29B_CSS


_patch_entrada_v28 = patch_entrada
def patch_entrada(path):
    _patch_entrada_v28(path)
    text = open(path, encoding="utf-8").read()
    text2 = patch_entrada_v29(text)
    if text2 != text:
        open(path, "w", encoding="utf-8").write(text2)

# ---- v37: coletiva serializada (frente B) ----
#!/usr/bin/env python3
"""WLF v37 frente B — coletiva de imprensa (PressRoom) serializada.

Sintoma (Patrick, iPhone 13 paisagem): a coletiva trava/fecha, como
tudo que e 3D. Base: main v36 (fix-v36/patch-ios-save.py aplicado aos
originais, 20.498.188 B); ancoras conferidas 1x nele.

Diagnostico (main v36; interior do chunk PressRoom nao e local nem
patchavel pelo deploy main+entrada+css):
  - Cena: chunk PressRoom-B-6p1vu9.js (PressPage) + PressRoom CSS.
    Nas deps do main so [59,1,2,60]: three/stage NAO vem do main —
    se a cena e 3D (relato do Patrick), three/stage/texturas/faces
    nascem de import dinamico DENTRO do chunk, junto do mount.
    Sala: hall small/medium/large = 5/16/29 jornalistas (VQ.seats),
    hands com nome/veiculo/band — faces/backdrop montam no mount.
    Workers conhecidos (crowd/ground/light/flagMotion) sao da
    partida/estadio; nenhum worker de coletiva e visivel do main.
  - Abertura hoje: um() sincronico -> D({kind:"PRESS"}) -> lazy wnr
    suspende no Suspense raiz fallback:null = tela em branco/congelada
    durante fetch+parse do chunk (o "trava"), sem evict, sem pausa,
    sem segurar o autosave de repouso (4 s mobile), sem timeout e
    SEM error boundary (throw no render derruba a raiz; partida e
    watch tem boundary tz, a coletiva nao).
  - Caminhos: pos-partida imediato (onClose do modal: bt&&Dy()&&um();
    PostMatchTalk onPress: Ie.current=match, um()) — heap/GPU da
    partida ainda residentes, teardown do modal recem-feito;
    convite na inbox (PRESS_INVITE/PRESS_QUESTION) e dashboard.
    Pre-jogo/convite pode ser a 1a vez que three/stage parseiam.
  - Junto: OfficePage (iDa) tem PressRoom nas deps de preload
    [..,59,60,61] — abrir o escritorio dispara parse da coletiva em
    rajada com OfficePage/KitPanel/rivalPicture/HealthReport/etc.
  - Saida hoje: _9() so troca a tela (digest/office/null). Sem evict
    pos-unmount: caches transitórios da cena ficam p/ o proximo pico.
    Key R.n=Date.now(): cada abertura remonta a cena inteira.
  - Pico provavel (jetsam, nao erro JS): residente carreira+mod
    (+partida, no pos-jogo) + parse PressRoom(+three/stage internos
    na 1a vez) + mount cena/faces/backdrop/GPU + autosave de repouso,
    tudo no mesmo instante, sem serializacao nenhuma.

Correcao (so mobile bT(); desktop = caminho original; qualidade
final mantida — adiar/ordenar sim, rebaixar nao; mod normal):
  1. Loader nomeado __wlfPressLoad; preload so do CSS ([60], padrao
     A3 da v36) e OfficePage sem pre-carregar o JS da coletiva (59).
  2. um() mobile: holdSaves -> __wlfMatchSeq (v36) [evict+pausa ->
     carregar a coletiva (timeout 20 s, abortOnError)] -> so entao
     monta (chunk ja resolvido: sem Suspense em branco). Cartao de
     etapas honesto pt-BR com escape "Abrir sem esperar" (escape/
     timeout = caminho antigo, Suspense sob demanda). Guarda de
     reentrada. Falha do chunk: NAO abre, fica onde esta, toast
     pt-BR, coletiva continua pendente (tentar de novo/pular) —
     fallback sem derrubar o jogo nem perder o estado da coletiva.
  3. Teardown _9(): destino original intacto (digest/office/null) +
     evict agressivo 400 ms apos o unmount (se estadio nao estiver
     vivo), p/ caches da cena nao somarem no proximo pico.
  4. Error boundary tz (o mesmo da partida) em volta do PressPage:
     throw da cena volta pelo _9() com aviso, sem derrubar a raiz.

Limites honestos: interior do chunk (ordem de import three/stage,
spawn de workers se houver, dispose de texturas/faces, DPR) nao e
patchavel pelo deploy; aqui serializa-se parse x mount x save x
teardown da partida. Se a aba "press" dentro do OfficePage importar
o PressRoom estaticamente, o grafo ainda o parseia ao abrir o
escritorio (remover do preload so acaba a rajada). Reversao: retirar
a soma COLETIVA_PATCHES.
"""

# ------------------------------------------------- P1 loader + sem rajada
_WNR_OLD = (
    'wnr=ut.lazy(()=>pe(()=>import("./PressRoom-B-6p1vu9.js"),'
    '__vite__mapDeps([59,1,2,60])).then(e=>({default:e.PressPage})))'
)
_WNR_NEW = (
    '/*v37-coletiva*/__wlfPressLoad=()=>pe('
    '()=>import("./PressRoom-B-6p1vu9.js"),__vite__mapDeps([60])),'
    'wnr=ut.lazy(()=>__wlfPressLoad().then(e=>({default:e.PressPage})))'
)

# --------------------------------------- P2 escritorio nao pre-carrega
_IDA_OLD = (
    'iDa=()=>pe(()=>import("./OfficePage-CDbKEN-N.js"),'
    '__vite__mapDeps([56,1,2,46,53,54,57,58,49,50,59,60,61]))'
)
_IDA_NEW = (
    '/*v37-coletiva*/iDa=()=>pe(()=>import("./OfficePage-CDbKEN-N.js"),'
    '__vite__mapDeps([56,1,2,46,53,54,57,58,49,50,60,61]))'
)

# ------------------------------------------------- P3 abertura serializada
UM_OLD = (
    'um=()=>{Ke(),nt.current=R?.kind==="OFFICE"?R:null,'
    'D({kind:"PRESS",n:Date.now()})}'
)
UM_NEW = (
    '/*v37-coletiva*/um=()=>{'
    'const prev=R?.kind==="OFFICE"?R:null,'
    'open=()=>{Ke(),nt.current=prev,D({kind:"PRESS",n:Date.now()})};'
    'if(!bT()||typeof __wlfMatchSeq!=="function")return open();'
    'if(globalThis.__wlfPressOpening)return;'
    'globalThis.__wlfPressOpening=!0;'
    'try{fe.holdSavesForMoment(!0)}catch{}'
    '__wlfMatchSeq(['
    '{label:"Liberando memória",run:async()=>{'
    'fe.evictTransientCaches(!0);await __wlfYield(250)},'
    'timeout:5e3,pause:150,continueOnTimeout:!0},'
    '{label:"Carregando a coletiva",run:()=>__wlfPressLoad(),'
    'timeout:2e4,pause:200,abortOnError:!0}'
    '],{title:"Preparando a coletiva",cap:35e3,'
    'escape:"Abrir sem esperar",hold:0}).then(res=>{'
    'globalThis.__wlfPressOpening=!1;'
    'if(res?.[1]?.status==="rejected"){'
    'try{ii("Não foi possível abrir a coletiva agora. '
    'Ela continua pendente — tente de novo.",!1)}catch{}return}'
    'open()},()=>{globalThis.__wlfPressOpening=!1;open()})}'
)

# ------------------------------------------------------- P4 teardown limpo
_9_OLD = (
    '_9=()=>{const ie=Ie.current;if(Ie.current=null,ie){'
    'nt.current=null,D(null),ka({stage:"digest",match:ie});return}'
    'const Pe=nt.current;nt.current=null,'
    'D(Pe?.kind==="OFFICE"?{...Pe,n:Pe.n+1}:null)}'
)
_9_NEW = (
    '/*v37-coletiva*/_9=()=>{const ie=Ie.current;'
    'if(bT())setTimeout(()=>{try{'
    '!globalThis.__wlfStadiumLive&&fe.evictTransientCaches(!0)'
    '}catch{}},400);'
    'if(Ie.current=null,ie){'
    'nt.current=null,D(null),ka({stage:"digest",match:ie});return}'
    'const Pe=nt.current;nt.current=null,'
    'D(Pe?.kind==="OFFICE"?{...Pe,n:Pe.n+1}:null)}'
)

# ------------------------------------------------- P5 boundary da cena
_RENDER_OLD = 'R?.kind==="PRESS"&&m.jsx(wnr,{state:r,wayOf:Mf,onBack:_9},R.n)'
_RENDER_NEW = (
    '/*v37-coletiva*/R?.kind==="PRESS"&&m.jsx(tz,{onRecover:()=>{'
    'try{ii(w("crash.title"),!1)}catch{}try{_9()}catch{}},'
    'children:m.jsx(wnr,{state:r,wayOf:Mf,onBack:_9})},R.n)'
)

COLETIVA_PATCHES = [
    [[_WNR_OLD], _WNR_NEW, 1],
    [[_IDA_OLD], _IDA_NEW, 1],
    [[UM_OLD], UM_NEW, 1],
    [[_9_OLD], _9_NEW, 1],
    [[_RENDER_OLD], _RENDER_NEW, 1],
]


def aplicar(text):
    """Aplica COLETIVA_PATCHES sobre o main v36 (idempotente)."""
    for olds, new, want in COLETIVA_PATCHES:
        if text.count(new) == want:
            continue
        found = [old for old in olds if text.count(old) == want]
        if len(found) != 1:
            raise SystemExit(
                f'ancora esperada {want}x, achou '
                f'{[text.count(o) for o in olds]}: {olds[0][:70]}...')
        text = text.replace(found[0], new)
    return text

# ---- v37: gerenciador unico de cenas (frente C) ----
#!/usr/bin/env python3
"""WLF v37 frente C — gerenciador unico de cenas pesadas.

Sintoma (Patrick, iPhone 13 paisagem): tudo que e 3D trava/fecha
(estadio, partida, coletiva). Inventario: frente-inventario/inventario.md
(uma so cena three.js via Stage; 5 portas sem mutex; parse que nunca
descarrega + spawn de workers ~5,7MB + build/GPU high + save/sim em
paralelo = jetsam). Base: main v36 + COLETIVA_PATCHES (frente B).

Correcao (so mobile bT(); desktop = caminho original; qualidade final
cheia, mod normal, save/autosave por dias intactos):
  1. __wlfSceneSeq/__wlfSceneLoad: mutex + fila unica de montagem de
     cena pesada (generaliza o __wlfMatchSeq da v36, que continua o
     executor de etapas com cartao honesto/timeout/escape). Uma cena
     monta por vez; quem espera ve cartao "aguardando" com escape
     "Abrir sem esperar" (escape = caminho antigo, por escolha dele);
     watchdog libera a fila se uma montagem passar do teto+15s (a
     montagem continua, so nao bloqueia as proximas para sempre).
     Antes de montar: holdSaves (45s, auto-libera) + evict + pausa,
     salvo estadio/snapshot: neles evict agressivo previo mataria o
     ground worker compartilhado/stash e esfriaria a abertura (licao
     v11) — la e mutex + hold + pausa, sem evict previo.
  2. Portas cobertas: partida OS/_0/Kd + cadeia de fundo (v36, agora
     na fila), coletiva um() (frente B, agora na fila) e o lazy dela,
     estadio A1e (1a carga; cache quente x9e passa direto), snapshot
     compacto nar (build inteiro na fila, sem cartao/evict/hold: e
     fundo), lazy OfficePage/TeamMeeting/StudioPage/SharedMatchPage/
     CampusCanvas (1a carga = parse; remount nao repete factory) e
     loaders PostMatchTalk/MatchdayDigest (pre-carga pos-jogo
     serializada, sem cartao/evict/hold p/ nao esfriar nem piscar).
  3. Evict ao sair: coletiva _9 (frente B), partida Ej e estadio
     (existentes) + __wlfSceneWrap em escritorio/vestiario/estudio/
     shared: unmount agenda evict 600ms depois, guardado (estadio nao
     vivo, fila ociosa, cena nao remontada).
  4. Gate global de spawn de workers pesados (ground/crowd/light/
     flagMotion; saveWorker/draco/blob passam nativos): serializa so
     o nascimento (slot ate 1a mensagem/erro ou 1,8s, +120ms entre
     spawns — numeros do E1/v10 e do inventario). Nao mata worker
     quente, nao forca rebuild frio, nao segura o trabalho: a resposta
     dos chunks so vem no fim, entao o slot libera pelo timeout e o
     trabalho segue em paralelo como no original. Correcoes sobre o
     E1: erro de postMessage enfileirado no flush vira evento error
     (v10 engolia e pendurava o build ate o timeout interno);
     addEventListener guarda options {once} e tipos fora de
     message/error/messageerror, anexados ao nascer.
  5. Fim da rajada de modulepreload restante: css_only_mapdeps()
     reescreve todo __vite__mapDeps([...]) do main p/ so os indices
     de CSS (padrao A3 da v36, agora geral); o grafo estatico de
     import puxa os JS em ordem. Idempotente.
  6. Guarda de canvas WebGL orfao: registra canvas que ja teve
     contexto webgl (wrap de getContext), observa remocoes do DOM e,
     se acumularem >4 orfaos fora do DOM por 3s, forca
     loseContext nos mais antigos (limite iOS ~8-16 contextos).
     Abaixo do limiar nao toca em nada (canvas de pool/reuso seguro).

Limites honestos: mutex cobre a janela de carga/montagem, nao a vida
inteira da cena (coletiva a partir do escritorio nao pode deadlockar);
build por dentro do chunk (roofs//ground, light//show//crowd, 2
painters, texturas/DPR) e modulo ES parseado residente nao sao
patchaveis pelo deploy main+entrada+css. Reversao: retirar a soma
GERENCIADOR_PATCHES e a chamada css_only_mapdeps no integrar.py.
"""

import json
import re

# ------------------------------------------------------------ G1 helper
MANAGER_JS = r'''
;/*v37-gerenciador*/(()=>{try{
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const queue=[];let active=0;const mounted={};
function waitingCard(title,onEscape){try{
if(typeof document==="undefined"||!document.body)return null;
document.getElementById("wlf-scenewait")?.remove();
const el=document.createElement("div");el.id="wlf-scenewait";
el.setAttribute("role","status");el.setAttribute("aria-live","polite");
el.style.cssText="position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:99980;background:rgba(8,14,24,.94);color:#fff;border:1px solid rgba(255,255,255,.18);border-radius:14px;padding:10px 14px;font:600 13px/1.4 system-ui,sans-serif;min-width:min(340px,88vw);max-width:88vw;box-shadow:0 10px 30px rgba(0,0,0,.45)";
const t=document.createElement("div");t.textContent=title;el.append(t);
const s=document.createElement("div");
s.style.cssText="opacity:.75;font-weight:500";
s.textContent="Aguardando a cena anterior terminar…";el.append(s);
const btn=document.createElement("button");btn.type="button";
btn.textContent="Abrir sem esperar";
btn.style.cssText="margin-top:8px;padding:7px 14px;border-radius:99px;cursor:pointer;border:1px solid rgba(255,255,255,.35);background:transparent;color:#e7f7fa;font:600 12px system-ui,sans-serif";
btn.addEventListener("click",onEscape);el.append(btn);
document.body.append(el);
return{remove(){try{el.remove()}catch{}}}}catch{return null}}
function pump(){while(active<1&&queue.length)queue.shift().start()}
function enqueue(name,title,opts,job){
if(!bT())return job();
return new Promise((resolve,reject)=>{
const entry={started:false,released:false,card:null,
start(){if(entry.started)return;entry.started=true;
entry.card?.remove();active++;
entry.watchdog=setTimeout(()=>entry.release(),
((opts&&opts.cap)||45000)+15000);
Promise.resolve().then(job).then(resolve,reject)
.finally(()=>entry.release())},
release(){if(entry.released)return;entry.released=true;
clearTimeout(entry.watchdog);active=Math.max(0,active-1);pump()}};
queue.push(entry);
if((active>0||queue.length>1)&&(!opts||opts.overlay!==false)&&!(opts&&opts.bg))
entry.card=waitingCard(title||"Preparando a cena",()=>{
const i=queue.indexOf(entry);if(i>=0)queue.splice(i,1);
entry.start()});
pump()})}
globalThis.__wlfSceneBusy=()=>active>0||queue.length>0;
globalThis.__wlfSceneSeq=(name,steps,opts={})=>
enqueue(name,opts.title,opts,async()=>{
if(name!=="partida-bg")try{fe.holdSavesForMoment(!0)}catch{}
return __wlfMatchSeq(steps,opts)});
globalThis.__wlfSceneLoad=(name,title,loadFn,opts={})=>{
if(!bT())return loadFn();
return enqueue(name,title,opts,async()=>{
if(opts.hold!==false)try{fe.holdSavesForMoment(!0)}catch{}
let loadP=null;
const startLoad=()=>loadP||(loadP=Promise.resolve().then(loadFn));
const steps=[];
if(opts.evict!==false)steps.push({label:"Liberando memória",
run:async()=>{try{fe.evictTransientCaches(!0)}catch{}
await sleep(200)},timeout:5e3,pause:150,continueOnTimeout:!0});
else steps.push({label:opts.preLabel||"Preparando",
run:()=>sleep(opts.prePause??120),timeout:5e3,pause:60,
continueOnTimeout:!0});
steps.push({label:opts.loadLabel||"Carregando a cena",
run:()=>startLoad(),timeout:opts.timeout||3e4,pause:200,
abortOnError:!0});
const res=await __wlfMatchSeq(steps,{title,cap:opts.cap||45e3,
escape:opts.escape||"Abrir sem esperar",overlay:opts.overlay,
bg:opts.bg,hold:0});
const last=res[res.length-1];
if(last&&last.status==="fulfilled")return last.value;
if(last&&last.status==="rejected")throw last.reason;
return startLoad()})};
globalThis.__wlfSceneEvict=name=>{if(!bT())return;
setTimeout(()=>{try{
if(active>0||queue.length||globalThis.__wlfStadiumLive)return;
if(mounted[name]>0)return;
fe.evictTransientCaches(!0)}catch{}},600)};
globalThis.__wlfSceneWrap=(name,Comp)=>{
const W=props=>{ut.useEffect(()=>{
mounted[name]=(mounted[name]||0)+1;
return()=>{mounted[name]--;globalThis.__wlfSceneEvict(name)}},[]);
return m.jsx(Comp,props)};
W.displayName="wlf-"+name;return W};
// gate de spawn de workers pesados (E1 v10 corrigido)
try{if(bT()&&typeof Worker!=="undefined"&&!globalThis.__wlfWorkerGate){
globalThis.__wlfWorkerGate=1;const Native=Worker;
const heavy=/\/(?:ground|crowd|light|flagMotion)Worker-[^/]+\.js/;
const wqueue=[];let wbusy=!1;
const wrelease=()=>{wbusy=!1;setTimeout(wpump,120)};
function wpump(){if(wbusy)return;const i=wqueue.findIndex(j=>!j._dead);
if(i<0)return;wbusy=!0;wqueue.splice(i,1)[0]._start()}
class Gated{
constructor(url,opts){this._url=url;this._opts=opts;
this._real=null;this._dead=!1;this._msgs=[];this._slot=!1;
this._timer=0;this._listeners={};this._on={};
if(!heavy.test(String(url?.href??url)))return new Native(url,opts);
wqueue.push(this);wpump()}
_start(){if(this._dead){wrelease();return}
this._slot=!0;this._timer=setTimeout(()=>this._done(),1800);
try{this._real=new Native(this._url,this._opts)}
catch(e){this._done();setTimeout(()=>this._emit("error",e),0);return}
const r=this._real;
for(const t of["message","error","messageerror"])
r.addEventListener(t,e=>{this._done();this._emit(t,e)});
for(const t in this._listeners)
if(!["message","error","messageerror"].includes(t))
for(const h of this._listeners[t])
try{r.addEventListener(t,h.f,h.o)}catch{}
for(const msg of this._msgs){
try{r.postMessage(msg[0],msg[1])}
catch(e){this._done();setTimeout(()=>this._emit("error",e),0);break}}
this._msgs=[]}
_done(){if(this._slot){this._slot=!1;clearTimeout(this._timer);wrelease()}}
_emit(t,e){const h=this._on[t];if(h)try{h.call(this,e)}catch{}
const list=this._listeners[t]||[];
for(const entry of[...list]){try{entry.f.call(this,e)}catch{}
if(entry.o&&entry.o.once)this.removeEventListener(t,entry.f)}}
postMessage(msg,tr){if(this._dead)return;
this._real?this._real.postMessage(msg,tr):this._msgs.push([msg,tr])}
addEventListener(t,f,o){if(typeof f!=="function")return;
(this._listeners[t]??=[]).push({f,o});
if(this._real&&!["message","error","messageerror"].includes(t))
try{this._real.addEventListener(t,f,o)}catch{}}
removeEventListener(t,f){const a=this._listeners[t];
if(a){const i=a.findIndex(h=>h.f===f);if(i>=0)a.splice(i,1)}
try{this._real?.removeEventListener(t,f)}catch{}}
terminate(){this._dead=!0;this._msgs=[];
const i=wqueue.indexOf(this);if(i>=0)wqueue.splice(i,1);
this._done();try{this._real?.terminate()}catch{}this._real=null}
dispatchEvent(e){return this._real?this._real.dispatchEvent(e):!0}}
for(const t of["message","error","messageerror"])
Object.defineProperty(Gated.prototype,"on"+t,
{get(){return this._on[t]??null},set(f){this._on[t]=f}});
globalThis.Worker=Gated}}catch{}
// guarda de canvas WebGL orfao (so acima de 4 acumulados)
try{if(bT()&&typeof document!=="undefined"&&
typeof MutationObserver!=="undefined"&&
typeof HTMLCanvasElement!=="undefined"){
const webgl=new WeakSet(),orphans=[];
const orig=HTMLCanvasElement.prototype.getContext;
if(orig&&!orig.__wlf37){
const wrapped=function(type,...rest){
const ctx=orig.call(this,type,...rest);
if(ctx&&(type==="webgl"||type==="webgl2"||
type==="experimental-webgl"))webgl.add(this);
return ctx};
wrapped.__wlf37=1;
HTMLCanvasElement.prototype.getContext=wrapped}
const check=c=>{setTimeout(()=>{try{
if(c.isConnected||!webgl.has(c))return;
if(!orphans.includes(c))orphans.push(c);
while(orphans.length>4){const old=orphans.shift();
if(old.isConnected)continue;
const ctx=old.getContext("webgl2")||old.getContext("webgl");
if(ctx&&!ctx.isContextLost())
ctx.getExtension("WEBGL_lose_context")?.loseContext();
old.width=0;old.height=0}}catch{}},3000)};
new MutationObserver(muts=>{for(const mu of muts)
for(const n of mu.removedNodes){if(n.nodeType!==1)continue;
if(n.tagName==="CANVAS")check(n);
n.querySelectorAll?.("canvas").forEach(check)}})
.observe(document.documentElement,{childList:!0,subtree:!0})}}catch{}
}catch{}})();
'''

_HELPER_OLD = "return results}})();"
_HELPER_NEW = _HELPER_OLD + MANAGER_JS

# ------------------------------------------- G2-G6 partida/coletiva na fila
_OS_OLD = "/*v36-partida*/OS=()=>bT()?__wlfMatchSeq(["
_OS_NEW = '/*v37-gerenciador*/OS=()=>bT()?__wlfSceneSeq("partida",['
_0_OLD = "const res=await __wlfMatchSeq(["
_0_NEW = 'const res=await __wlfSceneSeq("partida",['
_KD_OLD = ('};bT()?__wlfMatchSeq([{label:"Liberando memória",'
           'run:async()=>{fe.evictTransientCaches(!0);'
           'await __wlfYield(200)},timeout:5e3,pause:150,'
           'continueOnTimeout:!0},'
           '{label:"Carregando a tela da partida",run:()=>cWe(),'
           'timeout:2e4,pause:200}],{title:"Preparando a partida",'
           'cap:35e3,escape:"Abrir sem esperar",hold:0})'
           '.then(abrir,()=>abrir(null))')
_KD_NEW = ('};bT()?__wlfSceneSeq("partida",[{label:"Liberando memória",'
           'run:async()=>{fe.evictTransientCaches(!0);'
           'await __wlfYield(200)},timeout:5e3,pause:150,'
           'continueOnTimeout:!0},'
           '{label:"Carregando a tela da partida",run:()=>cWe(),'
           'timeout:2e4,pause:200}],{title:"Preparando a partida",'
           'cap:35e3,escape:"Abrir sem esperar",hold:0})'
           '.then(abrir,()=>abrir(null))')
_BG_OLD = ('__wlfMatchSeq([{label:"Carregando o 3D da partida",'
           'run:()=>rSe(),timeout:2e4,pause:200},'
           '{label:"Carregando os comentários",run:()=>Inr(),'
           'timeout:12e3,pause:0}],{title:"Partida aberta — '
           'terminando de preparar",cap:35e3,escape:"Fechar aviso",'
           'bg:!0,hold:600})')
_BG_NEW = ('__wlfSceneSeq("partida-bg",[{label:"Carregando o 3D da partida",'
           'run:()=>rSe(),timeout:2e4,pause:200},'
           '{label:"Carregando os comentários",run:()=>Inr(),'
           'timeout:12e3,pause:0}],{title:"Partida aberta — '
           'terminando de preparar",cap:35e3,escape:"Fechar aviso",'
           'bg:!0,hold:600})')
_PRESS_OLD = ('if(!bT()||typeof __wlfMatchSeq!=="function")return open();'
              'if(globalThis.__wlfPressOpening)return;'
              'globalThis.__wlfPressOpening=!0;'
              'try{fe.holdSavesForMoment(!0)}catch{}'
              '__wlfMatchSeq([')
_PRESS_NEW = ('if(!bT()||typeof __wlfSceneSeq!=="function")return open();'
              'if(globalThis.__wlfPressOpening)return;'
              'globalThis.__wlfPressOpening=!0;'
              'try{fe.holdSavesForMoment(!0)}catch{}'
              '__wlfSceneSeq("coletiva",[')

# ------------------------------------------------------ G7 estadio A1e
_A1E_OPEN_OLD = "function A1e(){return x9e||(x9e=(bT()?__wlfRace("
_A1E_OPEN_NEW = ('/*v37-gerenciador*/function A1e(){return x9e||(x9e=(bT()?'
                 '__wlfSceneLoad("estadio","Preparando o estádio",'
                 '()=>__wlfRace(')
_A1E_CLOSE_OLD = (',__vite__mapDeps([9,3]))])):Promise.all('
                  '[pe(()=>import("./stage')
_A1E_CLOSE_NEW = (',__vite__mapDeps([9,3]))])),{evict:!1,timeout:3e4,'
                  'cap:45e3,loadLabel:"Carregando o 3D do estádio"})'
                  ':Promise.all([pe(()=>import("./stage')

# ------------------------------------------------------ G8 snapshot nar
_NAR_OLD = "async function nar(e){"
_NAR_NEW = ('/*v37-gerenciador*/function nar(e){return bT()?'
            '__wlfSceneLoad("snapshot","Preparando a prévia do estádio",'
            '()=>narRaw37(e),{evict:!1,hold:!1,overlay:!1,timeout:6e4,'
            'cap:75e3,prePause:60}):narRaw37(e)}'
            'async function narRaw37(e){')

# --------------------------------- G9-G17 lazy pesados (carga + saida)
_OFFICE_LOAD_OLD = ('/*v37-coletiva*/iDa=()=>pe(()=>import('
                    '"./OfficePage-CDbKEN-N.js"),'
                    '__vite__mapDeps([56,1,2,46,53,54,57,58,49,50,60,61]))')
_OFFICE_LOAD_NEW = ('/*v37-gerenciador*/iDa=()=>__wlfSceneLoad("escritorio",'
                    '"Preparando o escritório",()=>pe(()=>import('
                    '"./OfficePage-CDbKEN-N.js"),'
                    '__vite__mapDeps([60,61])),{timeout:3e4,cap:45e3,'
                    'loadLabel:"Carregando o escritório"})')
_OFFICE_WRAP_OLD = "_nr=ut.lazy(()=>iDa().then(e=>({default:e.OfficePage})))"
_OFFICE_WRAP_NEW = ('_nr=__wlfSceneWrap("escritorio",'
                    'ut.lazy(()=>iDa().then(e=>({default:e.OfficePage}))))')
_PRESS_LAZY_OLD = ('wnr=ut.lazy(()=>__wlfPressLoad()'
                   '.then(e=>({default:e.PressPage})))')
_PRESS_LAZY_NEW = ('wnr=ut.lazy(()=>__wlfSceneLoad("coletiva",'
                   '"Preparando a coletiva",()=>__wlfPressLoad(),'
                   '{timeout:2e4,cap:35e3,'
                   'loadLabel:"Carregando a coletiva"})'
                   '.then(e=>({default:e.PressPage})))')
_TEAM_OLD = ('knr=ut.lazy(()=>pe(()=>import("./TeamMeeting-CrcsHhhi.js"),'
             '__vite__mapDeps([105,1,2,106]))'
             '.then(e=>({default:e.TeamMeeting})))')
_TEAM_NEW = ('knr=__wlfSceneWrap("vestiario",ut.lazy(()=>'
             '__wlfSceneLoad("vestiario","Preparando a conversa",'
             '()=>pe(()=>import("./TeamMeeting-CrcsHhhi.js"),'
             '__vite__mapDeps([106])),{timeout:25e3,cap:4e4,'
             'loadLabel:"Carregando a conversa"})'
             '.then(e=>({default:e.TeamMeeting}))))')
_STUDIO_OLD = ('inr=ut.lazy(()=>pe(()=>import("./StudioPage-1-43R7zm.js"),'
               '__vite__mapDeps([91,1,2,92,93]))'
               '.then(e=>({default:e.StudioPage})))')
_STUDIO_NEW = ('inr=__wlfSceneWrap("estudio",ut.lazy(()=>'
               '__wlfSceneLoad("estudio","Preparando o estúdio",'
               '()=>pe(()=>import("./StudioPage-1-43R7zm.js"),'
               '__vite__mapDeps([93])),{timeout:25e3,cap:4e4,'
               'loadLabel:"Carregando o estúdio"})'
               '.then(e=>({default:e.StudioPage}))))')
_SHARED_OLD = ('Enr=ut.lazy(()=>pe(()=>import('
               '"./SharedMatchPage-C7tnb74G.js"),'
               '__vite__mapDeps([124,122,28,11,16,8,7,1,2,9,3,67,45,68,'
               '114,6,12,19,18,87,92,123,36]))'
               '.then(e=>({default:e.SharedMatchPage})))')
_SHARED_NEW = ('Enr=__wlfSceneWrap("partida-compartilhada",ut.lazy(()=>'
               '__wlfSceneLoad("partida-compartilhada",'
               '"Preparando a partida",()=>pe(()=>import('
               '"./SharedMatchPage-C7tnb74G.js"),'
               '__vite__mapDeps([68,123])),{timeout:35e3,cap:55e3,'
               'loadLabel:"Carregando a tela da partida"})'
               '.then(e=>({default:e.SharedMatchPage}))))')
_CAMPUS_OLD = ('const per=J.lazy(()=>pe(()=>import('
               '"./CampusCanvas-Su7mpj69.js"),'
               '__vite__mapDeps([24,1,2,21,25]))'
               '.then(e=>({default:e.CampusCanvas})))')
_CAMPUS_NEW = ('const per=J.lazy(()=>__wlfSceneLoad("campus",'
               '"Preparando o campus",()=>pe(()=>import('
               '"./CampusCanvas-Su7mpj69.js"),'
               '__vite__mapDeps([25])),{evict:!1,timeout:2e4,cap:35e3,'
               'loadLabel:"Carregando o campus"})'
               '.then(e=>({default:e.CampusCanvas})))')
_POST_OLD = ('sDa=()=>pe(()=>import("./PostMatchTalk-DWn6X0BJ.js"),'
             '__vite__mapDeps([107,1,2,108]))')
_POST_NEW = ('sDa=()=>__wlfSceneLoad("pos-jogo","Preparando o pós-jogo",'
             '()=>pe(()=>import("./PostMatchTalk-DWn6X0BJ.js"),'
             '__vite__mapDeps([108])),{evict:!1,hold:!1,overlay:!1,'
             'timeout:25e3,cap:4e4})')
_DIGEST_OLD = ('lDa=()=>pe(()=>import("./MatchdayDigest-BaJqx7wE.js"),'
               '__vite__mapDeps([109,110,81,1,2,67,45,68,108]))')
_DIGEST_NEW = ('lDa=()=>__wlfSceneLoad("resumo","Preparando o resumo",'
               '()=>pe(()=>import("./MatchdayDigest-BaJqx7wE.js"),'
               '__vite__mapDeps([68,108])),{evict:!1,hold:!1,overlay:!1,'
               'timeout:25e3,cap:4e4})')

GERENCIADOR_PATCHES = [
    [[_HELPER_OLD], _HELPER_NEW, 1],
    [[_OS_OLD], _OS_NEW, 1],
    [[_0_OLD], _0_NEW, 1],
    [[_KD_OLD], _KD_NEW, 1],
    [[_BG_OLD], _BG_NEW, 2],
    [[_PRESS_OLD], _PRESS_NEW, 1],
    [[_A1E_OPEN_OLD], _A1E_OPEN_NEW, 1],
    [[_A1E_CLOSE_OLD], _A1E_CLOSE_NEW, 1],
    [[_NAR_OLD], _NAR_NEW, 1],
    [[_OFFICE_LOAD_OLD], _OFFICE_LOAD_NEW, 1],
    [[_OFFICE_WRAP_OLD], _OFFICE_WRAP_NEW, 1],
    [[_PRESS_LAZY_OLD], _PRESS_LAZY_NEW, 1],
    [[_TEAM_OLD], _TEAM_NEW, 1],
    [[_STUDIO_OLD], _STUDIO_NEW, 1],
    [[_SHARED_OLD], _SHARED_NEW, 1],
    [[_CAMPUS_OLD], _CAMPUS_NEW, 1],
    [[_POST_OLD], _POST_NEW, 1],
    [[_DIGEST_OLD], _DIGEST_NEW, 1],
]


def aplicar_gerenciador(text):
    """Aplica GERENCIADOR_PATCHES sobre o main v36+coletiva."""
    for olds, new, want in GERENCIADOR_PATCHES:
        if text.count(new) == want:
            continue
        found = [old for old in olds if text.count(old) == want]
        if len(found) != 1:
            raise SystemExit(
                f'ancora esperada {want}x, achou '
                f'{[text.count(o) for o in olds]}: {olds[0][:70]}...')
        text = text.replace(found[0], new)
    return text


def css_only_mapdeps(text):
    """Fim da rajada: __vite__mapDeps([...]) so com indices de CSS.

    Le a tabela m.f do proprio main; devolve (texto, n_reescritas).
    Idempotente: lista ja so-CSS nao muda.
    """
    m = re.search(r'm\.f=\[(.*?)\]\)', text, re.S)
    if not m:
        raise SystemExit('css_only_mapdeps: tabela m.f nao encontrada')
    assets = json.loads('[' + m.group(1) + ']')
    changed = 0

    def repl(match):
        nonlocal changed
        idx = [int(x) for x in match.group(1).split(',') if x != '']
        css = [i for i in idx if assets[i].endswith('.css')]
        if css == idx:
            return match.group(0)
        changed += 1
        return '__vite__mapDeps([' + ','.join(map(str, css)) + '])'

    text = re.sub(r'__vite__mapDeps\(\[([0-9,]*)\]\)', repl, text)
    return text, changed

MAIN_PATCHES = MAIN_PATCHES + COLETIVA_PATCHES + GERENCIADOR_PATCHES

_patch_main_v36 = patch_main
def patch_main(path):
    # Reaplicar sobre main ja v37: as camadas v37 editam dentro do
    # `new` de patches antigos (A1e, mapDeps), entao o aplicador nao
    # reconheceria os antigos como aplicados. Completo = pula.
    _atual = open(path, encoding='utf-8').read()
    if ('/*WLF_BUILD_v37*/' in _atual and '__wlfSceneSeq' in _atual
            and '/*v37-coletiva*/' in _atual):
        print(f'{path}: main ja v37, pulando')
        return
    _patch_main_v36(path)
    text = open(path, encoding='utf-8').read()
    text, n = css_only_mapdeps(text)
    if n:
        open(path, 'w', encoding='utf-8').write(text)
        print(f'{path}: rajada de modulepreload cortada em {n} listas')

if __name__ == "__main__":
    patch_main(sys.argv[1])
    patch_entrada(sys.argv[2])
    patch_mobile_css(sys.argv[2])
