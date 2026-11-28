// mapa.js — Leaflet centrado en Tarija, marcadores de Mis lugares y redimensionamiento

const TARIJA_CENTRO = [-21.53392, -64.734262];
window.map = null;
window.capaPuntos = null;
window.capaGps = null;
let marcadorGps = null;
let circuloGps = null;

function iniciarMapa() {
  const mapEl = document.getElementById("map");
  if (!mapEl || typeof L === "undefined") {
    return;
  }
  if (window.map) {
    return;
  }

  window.map = L.map("map", {
    center: TARIJA_CENTRO,
    zoom: 14,
    zoomControl: true
  });

  L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 19,
    attribution: "© OpenStreetMap"
  }).addTo(window.map);

  window.capaPuntos = L.layerGroup().addTo(window.map);
  window.capaGps = L.layerGroup().addTo(window.map);

  if (typeof getPuntos === "function") {
    actualizarMarcadoresMapa(getPuntos());
  }
}

function refrescarMapa() {
  if (window.map) {
    setTimeout(() => {
      window.map.invalidateSize();
    }, 150);
  }
}

function volarAPosicion(lat, lng, zoom = 18) {
  if (window.map && typeof lat === "number" && typeof lng === "number") {
    window.map.invalidateSize();
    window.map.flyTo([lat, lng], zoom, { animate: true, duration: 1.2 });
  }
}

function centrarEnPunto(lat, lng) {
  volarAPosicion(lat, lng, 18);
}

function actualizarGpsEnMapa(lat, lng, precision) {
  if (!window.map) return;
  if (!window.capaGps) {
    window.capaGps = L.layerGroup().addTo(window.map);
  }

  const gpsIcon = L.divIcon({
    className: "gps-div-icon",
    html: `
      <div class="gps-dot-container" aria-label="Ubicación GPS">
        <div class="gps-dot-pulse"></div>
        <div class="gps-dot-core"></div>
      </div>
    `,
    iconSize: [24, 24],
    iconAnchor: [12, 12]
  });

  if (!marcadorGps) {
    marcadorGps = L.marker([lat, lng], {
      icon: gpsIcon,
      zIndexOffset: 1000
    }).addTo(window.capaGps);
  } else {
    marcadorGps.setLatLng([lat, lng]);
  }

  const colorGps = getComputedStyle(document.documentElement).getPropertyValue("--gps-blue").trim() || "#1a73e8";

  if (!circuloGps) {
    circuloGps = L.circle([lat, lng], {
      radius: precision || 10,
      color: colorGps,
      weight: 1.5,
      fillColor: colorGps,
      fillOpacity: 0.15
    }).addTo(window.capaGps);
  } else {
    circuloGps.setLatLng([lat, lng]);
    circuloGps.setRadius(precision || 10);
  }
}

function limpiarGpsMapa() {
  if (window.capaGps) {
    window.capaGps.clearLayers();
  }
  marcadorGps = null;
  circuloGps = null;
}

function actualizarMarcadoresMapa(puntos, idNuevo = null) {
  if (!window.map || !window.capaPuntos) {
    return;
  }

  window.capaPuntos.clearLayers();
  if (!Array.isArray(puntos) || puntos.length === 0) {
    return;
  }

  puntos.forEach((p) => {
    if (typeof p.lat !== "number" || typeof p.lng !== "number") {
      return;
    }

    const tipo = p.tipo || "otro";
    const icono = tipo === "hospedaje" ? "🏨" : tipo === "turistico" ? "🏞️" : "📌";
    const esNuevo = p.id === idNuevo;

    const tipoTexto = typeof t === "function" ? t("form_tipo_" + tipo) : tipo;
    const labelLlegar = typeof t === "function" ? t("llevarme_ahi") : "Llevarme ahí";
    const urlRuta = `https://www.google.com/maps/dir/?api=1&destination=${p.lat},${p.lng}&travelmode=walking`;

    const htmlIcono = `
      <div class="marcador-div ${esNuevo ? "marcador-nuevo" : ""}">
        ${esNuevo ? '<div class="marcador-ping-ring"></div>' : ""}
        <div class="marcador-pin tipo-${tipo}">
          <span class="marcador-icono">${icono}</span>
        </div>
      </div>
    `;

    const customIcon = L.divIcon({
      className: "marcador-leaflet-custom",
      html: htmlIcono,
      iconSize: [36, 42],
      iconAnchor: [18, 40],
      popupAnchor: [0, -38]
    });

    const popupHtml = `
      <div class="popup-punto">
        <strong>${icono} ${escapeHtml(p.nombre || "")}</strong>
        <br><small class="popup-tipo">${tipoTexto}${p.precision ? ` · ±${p.precision}m` : ""}</small>
        ${p.nota ? `<p class="popup-nota">${escapeHtml(p.nota)}</p>` : ""}
        <a href="${urlRuta}" target="_blank" rel="noopener" class="popup-link">🚶 ${labelLlegar}</a>
      </div>
    `;

    const marcador = L.marker([p.lat, p.lng], {
      icon: customIcon,
      zIndexOffset: esNuevo ? 500 : 0
    })
      .addTo(window.capaPuntos)
      .bindPopup(popupHtml);

    if (esNuevo) {
      setTimeout(() => {
        const el = marcador.getElement();
        if (el) {
          const ring = el.querySelector(".marcador-ping-ring");
          if (ring) ring.remove();
          const wrapper = el.querySelector(".marcador-div");
          if (wrapper) wrapper.classList.remove("marcador-nuevo");
        }
      }, 2000);
    }
  });
}

function escapeHtml(texto) {
  if (!texto) return "";
  return String(texto)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

window.volarAPosicion = volarAPosicion;
window.centrarEnPunto = centrarEnPunto;
window.actualizarGpsEnMapa = actualizarGpsEnMapa;
window.limpiarGpsMapa = limpiarGpsMapa;
window.actualizarMarcadoresMapa = actualizarMarcadoresMapa;
window.refrescarMapa = refrescarMapa;

document.addEventListener("DOMContentLoaded", iniciarMapa);
