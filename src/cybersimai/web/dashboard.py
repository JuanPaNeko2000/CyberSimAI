"""Documento HTML del centro de operaciones defensivas."""

DASHBOARD_HTML = """<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Centro local de operaciones defensivas CyberSimAI">
  <title>CyberSimAI | Centro de operaciones</title>
  <link rel="stylesheet" href="/assets/dashboard.css">
</head>
<body>
  <div class="app-shell">
    <aside class="sidebar" aria-label="Navegación principal">
      <a class="brand" href="#overview" aria-label="CyberSimAI, inicio"><span class="brand-mark" aria-hidden="true">CS</span><span><strong>CyberSim</strong><em>AI</em></span></a>
      <nav><a class="nav-item active" href="#overview"><span aria-hidden="true">⌂</span>Resumen</a><a class="nav-item" href="#alerts-panel"><span aria-hidden="true">◇</span>Alertas</a><a class="nav-item" href="#events-panel"><span aria-hidden="true">≋</span>Eventos</a><a class="nav-item" href="#access-panel"><span aria-hidden="true">⌾</span>Acceso</a></nav>
      <div class="sidebar-foot"><span class="status-dot" aria-hidden="true"></span><div><strong>Motor defensivo</strong><small>Operativo · entorno local</small></div></div>
    </aside>
    <main>
      <header class="topbar"><div><p class="eyebrow">CENTRO DE OPERACIONES DE SEGURIDAD</p><h1>Panorama de amenazas</h1><p class="subtitle">Señales explicables, evidencia verificable y decisiones humanas.</p></div><button class="primary" id="simulate" type="button" disabled><span aria-hidden="true">▶</span> Ejecutar simulación</button></header>
      <section id="access-panel" class="access-card" aria-labelledby="access-title">
        <div><span class="access-icon" aria-hidden="true">⌁</span><div><h2 id="access-title">Conexión segura</h2><p>Use la clave temporal generada al iniciar el servidor.</p></div></div>
        <div class="access-form"><label class="sr-only" for="api-key">Clave de acceso temporal</label><input id="api-key" type="password" autocomplete="off" placeholder="Clave de acceso temporal"><button class="secondary" id="connect" type="button">Conectar</button></div>
        <p id="status" class="status-message" role="status">Esperando autenticación.</p>
      </section>
      <section id="overview" class="metrics" aria-label="Indicadores principales">
        <article class="metric-card accent-cyan"><span class="metric-icon" aria-hidden="true">≋</span><div><p>Eventos analizados</p><strong id="events">—</strong><small>Telemetría registrada</small></div></article>
        <article class="metric-card accent-amber"><span class="metric-icon" aria-hidden="true">◇</span><div><p>Alertas activas</p><strong id="alerts">—</strong><small id="high-count">— de alta prioridad</small></div></article>
        <article class="metric-card accent-violet"><span class="metric-icon" aria-hidden="true">◎</span><div><p>Riesgo promedio</p><strong id="average-risk">—</strong><small>Sobre 100 puntos</small></div></article>
        <article class="metric-card accent-green"><span class="metric-icon" aria-hidden="true">✓</span><div><p>Estado del motor</p><strong class="engine-state">Activo</strong><small>Reglas operativas</small></div></article>
      </section>
      <section class="analysis-grid">
        <article class="panel severity-panel"><div class="panel-heading"><div><p class="eyebrow">DISTRIBUCIÓN</p><h2>Alertas por severidad</h2></div></div><div class="severity-chart" id="severity-chart" aria-label="Distribución de alertas por severidad"><div class="empty-state">Conecte el panel para cargar los indicadores.</div></div></article>
        <article class="panel posture-panel"><div class="panel-heading"><div><p class="eyebrow">POSTURA ACTUAL</p><h2>Lectura del laboratorio</h2></div></div><div class="posture-score"><div class="score-ring"><strong id="posture-score">—</strong><span>/100</span></div><div><strong id="posture-label">Sin evaluar</strong><p id="posture-help">Ejecute una simulación para obtener una lectura.</p></div></div><div class="principle"><span aria-hidden="true">i</span><p>El riesgo es una señal para investigar; CyberSimAI no declara incidentes automáticamente.</p></div></article>
      </section>
      <section id="alerts-panel" class="panel table-panel">
        <div class="panel-heading responsive-heading"><div><p class="eyebrow">BANDEJA DE INVESTIGACIÓN</p><h2>Alertas recientes</h2></div><div class="filters"><label class="search-box"><span class="sr-only">Buscar alertas</span><span aria-hidden="true">⌕</span><input id="alert-search" type="search" placeholder="Buscar detección, IP…"></label><label><span class="sr-only">Filtrar por severidad</span><select id="severity-filter"><option value="all">Todas las severidades</option><option value="critical">Crítica</option><option value="high">Alta</option><option value="medium">Media</option><option value="low">Baja</option></select></label></div></div>
        <div class="table-wrap"><table><thead><tr><th>Detección</th><th>Severidad</th><th>Riesgo</th><th>Fecha</th><th><span class="sr-only">Acciones</span></th></tr></thead><tbody id="alert-rows"><tr><td colspan="5"><div class="empty-state">No hay datos cargados.</div></td></tr></tbody></table></div>
      </section>
      <section id="events-panel" class="panel table-panel"><div class="panel-heading"><div><p class="eyebrow">TRAZABILIDAD</p><h2>Eventos analizados</h2><p class="panel-description">Telemetría usada por los detectores como evidencia.</p></div></div><div class="table-wrap"><table><thead><tr><th>Fecha</th><th>Origen</th><th>Objetivo</th><th>Tipo de evento</th><th>Dato</th></tr></thead><tbody id="event-rows"><tr><td colspan="5"><div class="empty-state">No hay eventos cargados.</div></td></tr></tbody></table></div></section>
      <footer>CyberSimAI · Laboratorio defensivo local · Toda decisión requiere validación humana</footer>
    </main>
  </div>
  <div class="drawer-backdrop" id="drawer-backdrop" hidden></div><aside class="alert-drawer" id="alert-drawer" aria-labelledby="drawer-title" aria-hidden="true"><button class="drawer-close" id="drawer-close" type="button" aria-label="Cerrar detalle">×</button><p class="eyebrow">DETALLE EXPLICABLE</p><h2 id="drawer-title">Alerta</h2><div id="drawer-content"></div></aside>
  <script src="/assets/dashboard.js" defer></script>
</body>
</html>"""
