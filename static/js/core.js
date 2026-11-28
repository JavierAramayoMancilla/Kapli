// core.js — Navegación entre las 2 vistas: chat y lugares, tema claro/oscuro y acciones rápidas

function mostrar(secId) {
  document.querySelectorAll("main > section").forEach((sec) => {
    sec.classList.toggle("active", sec.id === secId);
  });

  document.querySelectorAll("nav button, .tabs button").forEach((btn) => {
    const act = btn.dataset.sec === secId;
    btn.classList.toggle("active", act);
    btn.setAttribute("aria-selected", act ? "true" : "false");
  });

  if (secId === "lugares" && typeof refrescarMapa === "function") {
    refrescarMapa();
  }
}

function inicializarTema() {
  const btnTheme = document.getElementById("theme");
  const root = document.documentElement;
  
  let temaGuardado = null;
  try {
    temaGuardado = localStorage.getItem("kapli_tema");
  } catch (_) {}

  if (temaGuardado) {
    root.setAttribute("data-t", temaGuardado);
    if (btnTheme) btnTheme.textContent = temaGuardado === "dark" ? "☀️" : "🌙";
  } else {
    const prefiereDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
    if (btnTheme) btnTheme.textContent = prefiereDark ? "☀️" : "🌙";
  }

  if (btnTheme) {
    btnTheme.addEventListener("click", () => {
      const actual = root.getAttribute("data-t");
      const esDark = actual ? actual === "dark" : (window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches);
      const nuevo = esDark ? "light" : "dark";
      root.setAttribute("data-t", nuevo);
      try {
        localStorage.setItem("kapli_tema", nuevo);
      } catch (_) {}
      btnTheme.textContent = nuevo === "dark" ? "☀️" : "🌙";
    });
  }
}

function irAHospedaje() {
  let puntos = [];
  try {
    puntos = typeof getPuntos === "function" ? getPuntos() : JSON.parse(localStorage.getItem("puntos") || "[]");
  } catch (_) {}

  const hotel = puntos.filter((p) => p.tipo === "hospedaje").pop();
  if (!hotel) {
    const lang = window.idioma || "es";
    const msg = lang === "en" 
      ? "Save your hotel in “My places” first." 
      : "Primero guarda tu hospedaje en «Mis lugares».";
    alert(msg);
    mostrar("lugares");
    return;
  }

  const url = `https://www.google.com/maps/dir/?api=1&destination=${hotel.lat},${hotel.lng}&travelmode=walking`;
  window.open(url, "_blank", "noopener,noreferrer");
}

function iniciar() {
  document.querySelectorAll("nav button, .tabs button").forEach((btn) => {
    btn.addEventListener("click", () => {
      if (btn.dataset.sec) {
        mostrar(btn.dataset.sec);
      }
    });
  });

  inicializarTema();

  // Acciones rápidas
  const btnQuickHotel = document.getElementById("btnQuickHotel");
  if (btnQuickHotel) {
    btnQuickHotel.addEventListener("click", irAHospedaje);
  }

  const btnPlacesHotel = document.getElementById("btnPlacesHotel");
  if (btnPlacesHotel) {
    btnPlacesHotel.addEventListener("click", irAHospedaje);
  }

  const btnQuickMark = document.getElementById("btnQuickMark");
  if (btnQuickMark) {
    btnQuickMark.addEventListener("click", () => {
      mostrar("lugares");
      if (typeof solicitarUbicacion === "function") {
        solicitarUbicacion();
      }
    });
  }
}

document.addEventListener("DOMContentLoaded", iniciar);
