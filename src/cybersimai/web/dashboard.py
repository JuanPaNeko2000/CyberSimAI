"""Dashboard autocontenido, sin dependencias de frontend."""

DASHBOARD_HTML = """<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>CyberSimAI | Centro de detección</title>
  <style>
    :root { color-scheme: dark; --bg:#07111f; --card:#101e31; --line:#243750;
      --text:#e8f0fb; --muted:#91a5bd; --cyan:#31d6c4; --orange:#ffad42; }
    * { box-sizing:border-box } body { margin:0; font:15px system-ui,sans-serif;
      background:radial-gradient(circle at 80% 0,#123552 0,transparent 38%),var(--bg);
      color:var(--text) } main { max-width:1100px; margin:auto; padding:36px 22px }
    header { display:flex; justify-content:space-between; gap:20px; align-items:center }
    h1 { margin:0; letter-spacing:-1px } .tag { color:var(--cyan); font:12px monospace }
    button { border:0; border-radius:8px; padding:12px 18px; background:var(--cyan);
      color:#031513; font-weight:700; cursor:pointer } button:disabled { opacity:.55 }
    .grid { display:grid; grid-template-columns:repeat(3,1fr); gap:16px; margin:30px 0 }
    .card { background:linear-gradient(145deg,#14253a,#0d192a); border:1px solid var(--line);
      border-radius:12px; padding:20px; box-shadow:0 18px 40px #0004 }
    .metric { font-size:32px; font-weight:750; margin-top:8px } .muted { color:var(--muted) }
    table { width:100%; border-collapse:collapse } th,td { text-align:left;
      padding:13px 10px; border-bottom:1px solid var(--line) } th { color:var(--muted);
      font-size:12px; text-transform:uppercase } .high { color:var(--orange); font-weight:700 }
    #status { min-height:22px; margin-top:10px; color:var(--cyan) }
    @media(max-width:700px){ header{align-items:flex-start;flex-direction:column}
      .grid{grid-template-columns:1fr} .hide-mobile{display:none} }
  </style>
</head>
<body><main>
  <header><div><div class="tag">LABORATORIO DEFENSIVO // ACCESO CONTROLADO</div>
    <h1>CyberSimAI</h1><p class="muted">Detección explicable y evidencia auditable</p></div>
    <button id="simulate">Ejecutar simulación segura</button></header>
  <div class="card" style="margin:20px 0">
    <label for="api-key" class="muted">Clave de acceso temporal</label>
    <div style="display:flex;gap:10px;margin-top:8px">
      <input id="api-key" type="password" autocomplete="off" style="flex:1;padding:11px"
        placeholder="Copie la clave mostrada en la terminal">
      <button id="connect" type="button">Conectar</button>
    </div>
  </div>
  <div id="status"></div>
  <section class="grid">
    <div class="card"><span class="muted">Eventos almacenados</span><div class="metric" id="events">—</div></div>
    <div class="card"><span class="muted">Alertas generadas</span><div class="metric" id="alerts">—</div></div>
    <div class="card"><span class="muted">Estado del motor</span><div class="metric" style="color:var(--cyan)">Activo</div></div>
  </section>
  <section class="card"><h2>Alertas recientes</h2><div style="overflow:auto"><table>
    <thead><tr><th>Fecha UTC</th><th>Detección</th><th>Severidad</th>
      <th>Riesgo</th><th class="hide-mobile">Detector</th></tr></thead>
    <tbody id="rows"></tbody></table></div></section>
  <section class="card" style="margin-top:16px"><h2>Eventos analizados</h2>
    <p class="muted">Estos son los datos que recibe el detector. La aplicación agrupa por IP y objetivo,
      y después cuenta los fallos ocurridos dentro de la ventana temporal.</p>
    <div style="overflow:auto"><table><thead><tr><th>Fecha UTC</th><th>Origen</th>
      <th>Objetivo</th><th>Evento</th><th>Intento</th></tr></thead>
      <tbody id="event-rows"></tbody></table></div></section>
</main><script>
const button=document.querySelector('#simulate'), status=document.querySelector('#status');
let apiKey='';
const headers=()=>({'Authorization':`Bearer ${apiKey}`});
async function refresh(){
  const [summary,alerts,events]=await Promise.all([
    fetch('/api/summary',{headers:headers()}).then(r=>{if(!r.ok)throw Error();return r.json()}),
    fetch('/api/alerts',{headers:headers()}).then(r=>r.json()),
    fetch('/api/events',{headers:headers()}).then(r=>r.json())]);
  document.querySelector('#events').textContent=summary.events;
  document.querySelector('#alerts').textContent=summary.alerts;
  document.querySelector('#rows').innerHTML=alerts.length?alerts.map(a=>`<tr>
    <td>${new Date(a.created_at).toLocaleString()}</td><td>${a.title}</td>
    <td class="${a.severity}">${a.severity.toUpperCase()}</td><td>${a.risk_score}/100</td>
    <td class="hide-mobile">${a.detector_version}</td></tr>`).join(''):
    '<tr><td colspan="5" class="muted">Ejecute la primera simulación.</td></tr>';
  document.querySelector('#event-rows').innerHTML=events.length?events.slice(0,12).map(e=>`<tr>
    <td>${new Date(e.occurred_at).toLocaleString()}</td><td>${e.source_ip}</td>
    <td>${e.target}</td><td>${e.event_type}</td><td>${e.attributes.attempt||'—'}</td>
    </tr>`).join(''):'<tr><td colspan="5" class="muted">Sin eventos.</td></tr>';
}
button.onclick=async()=>{button.disabled=true;status.textContent='Generando y analizando eventos…';
  try { const r=await fetch('/api/simulations',{method:'POST',headers:headers()}); if(!r.ok)throw Error();
    const data=await r.json();status.textContent=`Ejecución terminada: ${data.alerts_created} alerta(s).`;
    await refresh(); } catch {status.textContent='No fue posible ejecutar la simulación.'}
  finally {button.disabled=false}};
document.querySelector('#connect').onclick=()=>{
  apiKey=document.querySelector('#api-key').value;
  refresh().then(()=>status.textContent='Identidad validada.')
    .catch(()=>status.textContent='Clave inválida o sin permisos.');
};
status.textContent='Ingrese la clave temporal mostrada en la terminal.';
</script></body></html>"""
