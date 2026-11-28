// i18n.js — Textos de interfaz ES/EN y soporte bilingüe con persistencia

const TR = {
  es: {
    badge_turismo: "🍇 Guía turística · Tarija, Bolivia",
    status_listo: "¡Listo pues, che!",
    status_escuchando: "Escuchando…",
    status_pensando: "Pensando…",
    chip_comer: "🍲 ¿Dónde puedo comer algo típico?",
    chip_plan: "📅 Plan de 1 día",
    chip_lugares: "🏛️ ¿Qué lugares puedo visitar?",
    chip_hospedajes: "🏨 Hospedajes económicos",
    prompt_chip_comer: "¿Dónde puedo comer algo típico?",
    prompt_chip_plan: "Plan de 1 día",
    prompt_chip_lugares: "¿Qué lugares puedo visitar?",
    prompt_chip_hospedajes: "Hospedajes económicos",
    placeholder_chat: "Pregúntale a Kapli...",
    btn_enviar: "Enviar",
    btn_detener_voz: "⏹️ Detener voz",
    btn_guardar_lugar: "📍 Guardar este lugar",
    nav_chat: "Chat",
    nav_lugares: "Mis lugares",
    footer: "Hecho con cariño chapaco · Kapli tu guía en Tarija",
    escribiendo: "Kapli está escribiendo…",
    error_conexion: "Hubo un problema al conectar con Kapli. ¡Intenta de nuevo en un ratito, che!",
    error_mic_soporte: "Usa Chrome o Edge para la voz.",
    error_mic_permiso: "No pudimos acceder al micrófono. Por favor revisa los permisos.",
    precio_desde: "desde Bs.",
    precio_por_confirmar: "precio por confirmar",
    ubicacion_aprox: "ubicación aproximada",
    como_llegar: "Cómo llegar"
  },
  en: {
    badge_turismo: "🍇 Tourist guide · Tarija, Bolivia",
    status_listo: "Ready to help, friend!",
    status_escuchando: "Listening…",
    status_pensando: "Thinking…",
    chip_comer: "🍲 Where can I eat typical food?",
    chip_plan: "📅 1-day plan",
    chip_lugares: "🏛️ What places can I visit?",
    chip_hospedajes: "🏨 Budget accommodations",
    prompt_chip_comer: "Where can I eat typical food?",
    prompt_chip_plan: "1-day plan",
    prompt_chip_lugares: "What places can I visit?",
    prompt_chip_hospedajes: "Budget accommodations",
    placeholder_chat: "Ask Kapli...",
    btn_enviar: "Send",
    btn_detener_voz: "⏹️ Stop voice",
    btn_guardar_lugar: "📍 Save this place",
    nav_chat: "Chat",
    nav_lugares: "My places",
    footer: "Made with Chapaco warmth · Kapli your guide in Tarija",
    escribiendo: "Kapli is typing…",
    error_conexion: "There was an issue connecting to Kapli. Please try again in a moment!",
    error_mic_soporte: "Use Chrome or Edge for voice.",
    error_mic_permiso: "Could not access the microphone. Please check permissions.",
    precio_desde: "from Bs.",
    precio_por_confirmar: "price to be confirmed",
    ubicacion_aprox: "approximate location",
    como_llegar: "Directions"
  }
};

window.idioma = localStorage.getItem("idioma") || "es";

function t(clave) {
  const lang = window.idioma || "es";
  return (TR[lang] && TR[lang][clave]) || (TR.es && TR.es[clave]) || clave;
}

function aplicarIdioma() {
  const lang = window.idioma;
  document.documentElement.lang = lang;

  const btnIdioma = document.getElementById("btnIdioma");
  if (btnIdioma) {
    btnIdioma.textContent = lang.toUpperCase();
    btnIdioma.setAttribute("aria-label", lang === "es" ? "Cambiar a inglés" : "Switch to Spanish");
  }

  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.getAttribute("data-i18n");
    if (TR[lang] && TR[lang][key]) {
      el.textContent = TR[lang][key];
    }
  });

  document.querySelectorAll("[data-i18n-ph]").forEach((el) => {
    const key = el.getAttribute("data-i18n-ph");
    if (TR[lang] && TR[lang][key]) {
      el.placeholder = TR[lang][key];
    }
  });
}

function setIdioma(nuevo) {
  window.idioma = nuevo;
  localStorage.setItem("idioma", nuevo);
  if (typeof detenerVoz === "function") {
    detenerVoz();
  }
  aplicarIdioma();
}

function iniciarI18n() {
  const btnIdioma = document.getElementById("btnIdioma");
  if (btnIdioma) {
    btnIdioma.addEventListener("click", () => {
      setIdioma(window.idioma === "es" ? "en" : "es");
    });
  }
  aplicarIdioma();
}

document.addEventListener("DOMContentLoaded", iniciarI18n);
