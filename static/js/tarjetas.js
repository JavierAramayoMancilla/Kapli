// tarjetas.js — Generador de tarjeta reutilizable

function tarjeta(it, extra = "") {
  if (!it) return "";

  const lang = window.idioma || "es";
  const nombre = (lang === "en" && it.nombre_en) ? it.nombre_en : (it.nombre || "");

  let desc = "";
  if (typeof it.descripcion === "object" && it.descripcion !== null) {
    desc = it.descripcion[lang] || it.descripcion.es || it.descripcion.en || "";
  } else if (typeof it.descripcion === "string") {
    desc = it.descripcion;
  }

  let precio = null;
  if (it.precio_desde_bs !== undefined) {
    precio = it.precio_desde_bs;
  } else if (it.precio_entrada_bs !== undefined) {
    precio = it.precio_entrada_bs;
  } else if (it.precio_aprox_bs !== undefined) {
    precio = it.precio_aprox_bs;
  } else if (it.precio !== undefined) {
    precio = it.precio;
  }

  let textoPrecio = "";
  if (precio === null || precio === undefined) {
    textoPrecio = lang === "en" ? "price to be confirmed" : "precio por confirmar";
  } else {
    textoPrecio = lang === "en" ? `from Bs. ${precio}` : `desde Bs. ${precio}`;
  }

  let notaAprox = "";
  if (it.ubicacion_exacta === false) {
    const textoAprox = lang === "en" ? "approximate location" : "ubicación aproximada";
    notaAprox = `<span class="card-aprox">📍 ${textoAprox}</span>`;
  }

  const textoLlegar = lang === "en" ? "Directions" : "Cómo llegar";
  const enlaceMaps = `https://www.google.com/maps/dir/?api=1&destination=${it.lat},${it.lng}&travelmode=walking`;

  return `
    <article class="card" data-id="${it.id || ''}">
      <h3>${nombre}</h3>
      ${desc ? `<p class="card-desc">${desc}</p>` : ''}
      <div class="card-footer">
        <div class="card-meta">
          <span class="card-precio">${textoPrecio}</span>
          ${notaAprox}
          ${extra ? `<span class="card-extra">${extra}</span>` : ''}
        </div>
        <a class="btn-llegar" href="${enlaceMaps}" target="_blank" rel="noopener noreferrer">🧭 ${textoLlegar}</a>
      </div>
    </article>
  `.trim();
}
