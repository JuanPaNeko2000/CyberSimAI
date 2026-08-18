"""Recursos estáticos del dashboard servidos bajo una CSP estricta."""

DASHBOARD_CSS = r"""
:root{color-scheme:dark;--bg:#071019;--raised:#122334;--line:#24394d;--text:#edf5fb;
--muted:#91a7ba;--cyan:#43dfc5;--cyan-dark:#062c29;--amber:#ffb454;--red:#ff6b6b;
--shadow:0 18px 45px rgba(0,0,0,.28)}*{box-sizing:border-box}body{margin:0;
background:radial-gradient(circle at 85% -10%,#17415c 0,transparent 34%),linear-gradient(180deg,#08131f,var(--bg));
color:var(--text);font:15px Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;min-height:100vh}
main{max-width:1180px;margin:auto;padding:38px 24px 60px}.hero{display:flex;align-items:center;justify-content:space-between;
gap:24px;margin-bottom:28px}.eyebrow{color:var(--cyan);font:12px ui-monospace,monospace;letter-spacing:.12em}
.hero h1{font-size:clamp(34px,5vw,58px);letter-spacing:-.045em;margin:5px 0 0}.subtitle{color:var(--muted);
font-size:17px;margin:4px 0}.engine-state{display:flex;align-items:center;gap:9px;color:var(--muted)}.pulse{width:9px;
height:9px;border-radius:50%;background:var(--cyan);box-shadow:0 0 18px var(--cyan)}h2{font-size:18px;margin:0 0 5px}
p{margin:0;color:var(--muted)}button,input{font:inherit}button{border:1px solid var(--line);border-radius:9px;
background:var(--raised);color:var(--text);padding:10px 15px;cursor:pointer}button:hover{border-color:var(--cyan)}
button:focus-visible,input:focus-visible{outline:3px solid #43dfc555;outline-offset:2px}button:disabled{cursor:not-allowed;
opacity:.42}.primary,#connect{background:var(--cyan);border-color:var(--cyan);color:var(--cyan-dark);font-weight:700}
.access-panel,.panel,.metrics article{background:linear-gradient(145deg,#112334ee,#0c1824ee);border:1px solid var(--line);
box-shadow:var(--shadow)}.access-panel{display:flex;align-items:center;justify-content:space-between;gap:20px;padding:18px 20px;
border-radius:14px}.access-form{display:flex;gap:9px;flex:1;max-width:570px}.access-form input{width:100%;min-width:190px;
background:#07121d;border:1px solid var(--line);border-radius:9px;color:var(--text);padding:11px 13px}.status{min-height:42px;
padding:12px 3px;color:var(--cyan)}.status.error{color:var(--red)}.workspace{transition:opacity .2s}.workspace.is-locked{
opacity:.46;pointer-events:none}.toolbar{display:flex;align-items:center;justify-content:space-between;gap:16px;margin:12px 0 18px}
.tabs{display:flex;gap:5px;padding:4px;border:1px solid var(--line);border-radius:11px;background:#07121d}.tab{border:0;
background:transparent;padding:8px 13px}.tab.is-active{background:var(--raised);color:var(--cyan)}.metrics{display:grid;
grid-template-columns:repeat(3,1fr);gap:14px;margin-bottom:16px}.metrics article{padding:18px;border-radius:13px}.metrics span{
display:block;color:var(--muted);font-size:13px}.metrics strong{display:block;font-size:32px;margin-top:5px;letter-spacing:-.04em}
.panel{border-radius:14px;padding:20px}.panel-heading{display:flex;align-items:center;justify-content:space-between;margin-bottom:15px}
.table-wrap{overflow-x:auto}table{width:100%;border-collapse:collapse;min-width:700px}th,td{text-align:left;padding:12px 10px;
border-bottom:1px solid var(--line)}th{color:var(--muted);font-size:11px;text-transform:uppercase;letter-spacing:.07em}td{font-size:14px}
.severity{display:inline-block;border-radius:999px;padding:4px 8px;font-size:11px;font-weight:700;text-transform:uppercase}
.severity-high{color:var(--amber);background:#ffb45416}.mono{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;
font-size:12px}.empty{text-align:center;color:var(--muted);padding:30px}.sr-only{position:absolute;width:1px;height:1px;padding:0;
margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
@media(max-width:760px){main{padding:25px 15px 45px}.hero,.access-panel,.toolbar{align-items:flex-start;flex-direction:column}
.access-form{width:100%;max-width:none}.metrics{grid-template-columns:1fr}.toolbar .primary{width:100%}}
@media(max-width:430px){.access-form{flex-direction:column}.access-form button{width:100%}.tabs{width:100%}.tab{flex:1;padding-inline:6px}}
"""

DASHBOARD_JS = r"""
(() => {'use strict';
const byId=id=>document.getElementById(id),status=byId('status'),simulate=byId('simulate'),workspace=byId('workspace');
let apiKey='';const authHeaders=()=>({Authorization:`Bearer ${apiKey}`});
const setStatus=(message,error=false)=>{status.textContent=message;status.classList.toggle('error',error)};
const requestJson=async(url,options={})=>{const response=await fetch(url,{...options,headers:{...authHeaders(),...(options.headers||{})}});
if(!response.ok)throw new Error(String(response.status));return response.json()};
const cell=(row,value,className='')=>{const element=document.createElement('td');element.textContent=value??'—';
if(className)element.className=className;row.appendChild(element);return element};
const emptyRow=(body,columns,message)=>{const row=document.createElement('tr'),element=cell(row,message,'empty');
element.colSpan=columns;body.replaceChildren(row)};const dateText=value=>new Date(value).toLocaleString('es-CO');
function renderAlerts(alerts){const body=byId('alert-rows');if(!alerts.length)return emptyRow(body,5,'Aún no existen alertas.');
body.replaceChildren(...alerts.slice(0,25).map(alert=>{const row=document.createElement('tr');cell(row,dateText(alert.created_at));
cell(row,alert.title);const severityCell=document.createElement('td'),badge=document.createElement('span');
badge.className=`severity severity-${alert.severity}`;badge.textContent=alert.severity;severityCell.appendChild(badge);row.appendChild(severityCell);
cell(row,`${alert.risk_score}/100`);cell(row,alert.detector_version,'mono');return row}))}
function renderEvents(events){const body=byId('event-rows');if(!events.length)return emptyRow(body,5,'Aún no existen eventos.');
body.replaceChildren(...events.slice(0,50).map(event=>{const row=document.createElement('tr');cell(row,dateText(event.occurred_at));
cell(row,event.source_ip,'mono');cell(row,event.target);cell(row,event.event_type);cell(row,event.attributes?.attempt||'—');return row}))}
function renderAudit(actions){const body=byId('audit-rows');if(!actions.length)return emptyRow(body,5,'Aún no existen acciones auditadas.');
body.replaceChildren(...actions.slice(0,50).map(action=>{const row=document.createElement('tr');cell(row,dateText(action.occurred_at));
cell(row,action.actor);cell(row,action.role);cell(row,action.action);cell(row,action.correlation_id,'mono');return row}))}
async function refresh(){const[summary,alerts,events,audit]=await Promise.all([requestJson('/api/summary'),requestJson('/api/alerts'),
requestJson('/api/events'),requestJson('/api/audit')]);byId('events').textContent=String(summary.events);byId('alerts').textContent=String(summary.alerts);
byId('latest-risk').textContent=alerts.length?`${alerts[0].risk_score}/100`:'—';renderAlerts(alerts);renderEvents(events);renderAudit(audit)}
byId('connect').addEventListener('click',async()=>{apiKey=byId('api-key').value.trim();try{await refresh();
workspace.classList.remove('is-locked');simulate.disabled=false;byId('api-key').value='';setStatus('Identidad validada. Consola actualizada.')}
catch{apiKey='';workspace.classList.add('is-locked');simulate.disabled=true;setStatus('Clave inválida o sin permisos.',true)}});
simulate.addEventListener('click',async()=>{simulate.disabled=true;setStatus('Generando y analizando eventos sintéticos…');try{
const result=await requestJson('/api/simulations',{method:'POST'});await refresh();setStatus(`Ejecución terminada: ${result.alerts_created} alerta(s).`)}
catch{setStatus('La simulación fue rechazada o no pudo completarse.',true)}finally{simulate.disabled=false}});
document.querySelectorAll('.tab').forEach(tab=>tab.addEventListener('click',()=>{document.querySelectorAll('.tab').forEach(item=>{
const active=item===tab;item.classList.toggle('is-active',active);item.setAttribute('aria-pressed',String(active))});
document.querySelectorAll('.view').forEach(panel=>{const active=panel.dataset.panel===tab.dataset.view;panel.hidden=!active;
panel.classList.toggle('is-active',active)})}))})();
"""
