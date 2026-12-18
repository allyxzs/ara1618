"""Trilingual page for ARA 1618 (EN default, PT, ES)."""
PAGE = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1618 — Heat Transfer Notebook</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 500px at 12% -10%,#fb923c33,transparent),radial-gradient(800px 500px at 110% 110%,#f43f5e2b,transparent),#070d16;color:#eef6ff}
.wrap{max-width:1180px;margin:auto;padding:22px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#dbeafe;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#fb923c,#f43f5e);color:#0b1220}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#a9c3d9;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:minmax(300px,460px) 1fr;gap:18px;margin-top:22px}
@media(max-width:860px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:18px;padding:22px;backdrop-filter:blur(14px);box-shadow:0 24px 60px rgba(0,0,0,.35);min-width:0}
.motif{width:100%;height:auto;display:block}
.wall{position:relative;display:flex;height:230px;border-radius:20px;overflow:hidden;border:1px solid rgba(255,255,255,.25)}
.wall .band{flex:1}.wall .hot{background:linear-gradient(180deg,#ef4444,#fb923c)}
.wall .slab{background:repeating-linear-gradient(45deg,#334155 0 14px,#1e293b 14px 28px)}
.wall .cold{background:linear-gradient(180deg,#38bdf8,#1d4ed8)}
.wall .arrows{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:54px;letter-spacing:38px;color:#fff;text-shadow:0 0 18px #000}
.cellblob{position:relative;height:300px;border-radius:46% 54% 58% 42%/52% 44% 56% 48%;background:radial-gradient(circle at 35% 30%,#fb923c55,rgba(255,255,255,.06) 65%);border:3px solid #fb923c;overflow:hidden}
.cellblob .org{position:absolute;border-radius:50%;opacity:.92}
.cellblob .nucleus{left:40%;top:36%;width:74px;height:74px;background:#fb923c;box-shadow:inset 0 0 0 14px rgba(0,0,0,.25)}
.helix{max-height:320px}
.big{font-size:clamp(44px,7vw,68px);font-weight:800;line-height:1.05;overflow-wrap:anywhere}
.unit{color:#fb923c;font-size:24px;font-weight:700}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:16px;min-width:0}
.kpi b{font-size:clamp(24px,4vw,34px);display:block;overflow-wrap:anywhere}
.kpi span{color:#a9c3d9;font-size:13px;text-transform:uppercase;letter-spacing:.06em}
.row{display:flex;flex-wrap:wrap;gap:8px 14px;justify-content:space-between;padding:12px 16px;border-radius:16px;background:rgba(255,255,255,.06);margin-top:10px;border-left:6px solid #fb923c}
.row .note{color:#a9c3d9;flex-basis:100%}
textarea{width:100%;min-height:120px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#050b13;color:#eef6ff;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#fb923c,#f43f5e);color:#0b1220;cursor:pointer;margin-top:12px}
.note{color:#93aec4;font-size:14px;line-height:1.55;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1618</strong></div>
<nav class="pill" aria-label="Language"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="hero"></h2><div class="motif wall"><div class="band hot"></div><div class="band slab"></div><div class="band cold"></div><div class="arrows">&#8594;&#8594;&#8594;</div></div>
<p class="note" data-i18n="headline"></p>
<div class="big"><span id="headline">–</span> <span class="unit" id="headline-unit"></span></div></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis" id="kpis"></div>
<h2 data-i18n="details"></h2><div id="rows"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button>
<p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p>
</div>
<script>
const I18N={"en": {"title": "Heat Transfer Notebook", "subtitle": "Conduction, convection and radiation side by side — see which path carries your heat.", "hero": "Thermal gradient wall", "headline": "Total heat flow", "indicators": "Indicators", "details": "Details", "try": "Try your own input", "tryhint": "Paste JSON with area_m2, delta_t_k, thickness_m, conductivity_w_mk, h_w_m2k, emissivity (0-1), hot_k, cold_k and analyze locally.", "analyze": "Analyze", "limits": "Honest limits: Steady-state, one-dimensional estimates with constant properties. Real walls have thermal bridges, moisture, wind and transients; this is a study notebook, not a building-energy certification or an HVAC design tool.", "ok": "Analysis updated.", "err": "Invalid JSON or input values.", "m1": "Conduction", "m2": "Convection", "m3": "Radiation", "m4": "Total", "r1": "Conduction share", "r2": "Convection share", "r3": "Radiation share", "r4": "Dominant path", "r5": "Heat flux", "conduction": "conduction", "convection": "convection", "radiation": "radiation"}, "pt": {"title": "Caderno de Transferência de Calor", "subtitle": "Condução, convecção e radiação lado a lado — veja qual caminho carrega o seu calor.", "hero": "Parede de gradiente térmico", "headline": "Fluxo total de calor", "indicators": "Indicadores", "details": "Detalhes", "try": "Teste sua própria entrada", "tryhint": "Cole JSON com area_m2, delta_t_k, thickness_m, conductivity_w_mk, h_w_m2k, emissivity (0-1), hot_k, cold_k e analise localmente.", "analyze": "Analisar", "limits": "Limites honestos: Estimativas em regime permanente e unidimensionais, com propriedades constantes. Paredes reais têm pontes térmicas, umidade, vento e transientes; isto é um caderno de estudo, não certificação energética nem projeto de climatização.", "ok": "Análise atualizada.", "err": "JSON ou valores de entrada inválidos.", "m1": "Condução", "m2": "Convecção", "m3": "Radiação", "m4": "Total", "r1": "Fatia da condução", "r2": "Fatia da convecção", "r3": "Fatia da radiação", "r4": "Caminho dominante", "r5": "Fluxo de calor", "conduction": "condução", "convection": "convecção", "radiation": "radiação"}, "es": {"title": "Cuaderno de Transferencia de Calor", "subtitle": "Conducción, convección y radiación lado a lado: mira qué camino lleva tu calor.", "hero": "Pared de gradiente térmico", "headline": "Flujo total de calor", "indicators": "Indicadores", "details": "Detalles", "try": "Prueba tu propia entrada", "tryhint": "Pega JSON con area_m2, delta_t_k, thickness_m, conductivity_w_mk, h_w_m2k, emissivity (0-1), hot_k, cold_k y analiza localmente.", "analyze": "Analizar", "limits": "Límites honestos: Estimaciones en régimen permanente y unidimensionales, con propiedades constantes. Las paredes reales tienen puentes térmicos, humedad, viento y transitorios; esto es un cuaderno de estudio, no una certificación energética ni un diseño de climatización.", "ok": "Análisis actualizado.", "err": "JSON o valores de entrada no válidos.", "m1": "Conducción", "m2": "Convección", "m3": "Radiación", "m4": "Total", "r1": "Parte de conducción", "r2": "Parte de convección", "r3": "Parte de radiación", "r4": "Camino dominante", "r5": "Flujo de calor", "conduction": "conducción", "convection": "convección", "radiation": "radiación"}};
let lang=localStorage.getItem("ara1618-lang")||"en"; if(!I18N[lang])lang="en";
let data=null;
function fmt(v){if(typeof v!=="number")return String(v);
 return v.toLocaleString(lang==="pt"?"pt-BR":lang,{maximumFractionDigits:2});}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]||e.dataset.i18n);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const t=I18N[lang];
 document.getElementById("headline").textContent=fmt(data.headline);
 document.getElementById("headline-unit").textContent=data.headline_unit||"";
 document.getElementById("kpis").innerHTML=data.metrics.map(m=>
  '<div class="kpi"><span>'+(t[m.id]||m.id)+'</span><b>'+fmt(m.value)+' <small>'+(m.unit||"")+'</small></b></div>').join("");
 document.getElementById("rows").innerHTML=data.rows.map(r=>
  '<div class="row"><strong>'+(t[r.id]||r.id)+'</strong><span>'+(r.value_key?(t[r.value_key]||r.value):fmt(r.value))+' '+(r.unit||"")+'</span>'+
  (r.note_id?'<span class="note">'+(t[r.note_id]||"")+'</span>':"")+'</div>').join("");}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1618-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/analyze",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({"area_m2": 12, "delta_t_k": 18, "thickness_m": 0.15, "conductivity_w_mk": 0.72, "h_w_m2k": 8.5, "emissivity": 0.9, "hot_k": 293.15, "cold_k": 275.15},null,2);
apply();
</script></body></html>'''
