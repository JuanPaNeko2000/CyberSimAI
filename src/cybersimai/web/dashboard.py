"""Documento base del dashboard; estilos y lógica se sirven por separado."""

DASHBOARD_HTML = """<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<title>CyberSimAI | Centro de detección</title>
<link rel="stylesheet" href="/assets/dashboard.css">
<script src="/assets/dashboard.js" defer></script></head>
<body><main>
  <header class="hero"><div><div class="eyebrow">LABORATORIO DEFENSIVO · ACCESO CONTROLADO</div>
    <h1>CyberSimAI</h1><p class="subtitle">Entiende la señal. Conserva la evidencia. Mejora el control.</p></div>
    <div class="engine-state"><span class="pulse" aria-hidden="true"></span>Motor disponible</div></header>
  <section class="access-panel" aria-labelledby="access-title"><div><h2 id="access-title">Acceso al laboratorio</h2>
    <p>La clave permanece solo en memoria y desaparece al recargar.</p></div>
    <div class="access-form"><label class="sr-only" for="api-key">Clave de acceso temporal</label>
      <input id="api-key" type="password" autocomplete="off" placeholder="Clave temporal mostrada en la terminal">
      <button id="connect" type="button">Conectar</button></div></section>
  <div id="status" class="status" role="status" aria-live="polite">Ingrese la clave temporal para consultar el laboratorio.</div>
  <section id="workspace" class="workspace is-locked" aria-label="Consola de seguridad">
    <div class="toolbar"><nav class="tabs" aria-label="Vistas de la consola">
      <button class="tab is-active" type="button" data-view="alerts" aria-pressed="true">Alertas</button>
      <button class="tab" type="button" data-view="events" aria-pressed="false">Eventos</button>
      <button class="tab" type="button" data-view="audit" aria-pressed="false">Auditoría</button></nav>
      <button id="simulate" class="primary" type="button" disabled>Ejecutar simulación segura</button></div>
    <section class="metrics" aria-label="Resumen">
      <article><span>Eventos almacenados</span><strong id="events">—</strong></article>
      <article><span>Alertas generadas</span><strong id="alerts">—</strong></article>
      <article><span>Último riesgo</span><strong id="latest-risk">—</strong></article></section>
    <section class="panel view is-active" data-panel="alerts"><div class="panel-heading"><div><h2>Alertas recientes</h2>
      <p>Conclusiones explicables producidas por el motor.</p></div></div><div class="table-wrap"><table>
      <thead><tr><th>Fecha</th><th>Detección</th><th>Severidad</th><th>Riesgo</th><th>Detector</th></tr></thead>
      <tbody id="alert-rows"></tbody></table></div></section>
    <section class="panel view" data-panel="events" hidden><div class="panel-heading"><div><h2>Eventos analizados</h2>
      <p>Hechos sin interpretar que forman la evidencia.</p></div></div><div class="table-wrap"><table>
      <thead><tr><th>Fecha</th><th>Origen</th><th>Objetivo</th><th>Tipo</th><th>Intento</th></tr></thead>
      <tbody id="event-rows"></tbody></table></div></section>
    <section class="panel view" data-panel="audit" hidden><div class="panel-heading"><div><h2>Rastro de auditoría</h2>
      <p>Quién ejecutó cada acción sensible y con qué correlación.</p></div></div><div class="table-wrap"><table>
      <thead><tr><th>Fecha</th><th>Actor</th><th>Rol</th><th>Acción</th><th>Correlación</th></tr></thead>
      <tbody id="audit-rows"></tbody></table></div></section>
  </section>
</main></body></html>"""
