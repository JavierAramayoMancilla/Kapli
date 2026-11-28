// mapa.js — Leaflet centrado en Tarija, marcadores de Mis lugares y redimensionamiento

const TARIJA_CENTRO = [-21.53392, -64.734262];
window.map = null;
window.capaPuntos = null;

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

function centrarEnPunto(lat, lng) {
  if (window.map && typeof lat === "number" && typeof lng === "number") {
    window.map.setView([lat, lng], 16);
  }
}

function actualizarMarcadoresMapa(puntos) {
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

    const icono = p.tipo === "hospedaje" ? "🏨" : p.tipo === "turistico" ? "🏞️" : "📌";
    const tipoTexto = typeof t === "function" ? t("form_tipo_" + (p.tipo || "otro")) : (p.tipo || "otro");
    const labelLlegar = typeof t === "function" ? t("llevarme_ahi") : "Llevarme ahí";
    const urlRuta = `https://www.google.com/maps/dir/?api=1&destination=${p.lat},${p.lng}&travelmode=walking`;

    const popupHtml = `
      <div class="popup-punto">
        <strong>${icono} ${escapeHtml(p.nombre || "")}</strong>
        <br><small class="popup-tipo">${tipoTexto}${p.precision ? ` · ±${p.precision}m` : ""}</small>
        ${p.nota ? `<p class="popup-nota">${escapeHtml(p.nota)}</p>` : ""}
        <a href="${urlRuta}" target="_blank" rel="noopener" class="popup-link">🚶 ${labelLlegar}</a>
      </div>
    `;

    L.marker([p.lat, p.lng])
      .addTo(window.capaPuntos)
      .bindPopup(popupHtml);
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

document.addEventListener("DOMContentLoaded", iniciarMapa);
