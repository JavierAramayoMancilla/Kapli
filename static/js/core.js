// Navegación entre las 2 vistas: chat y lugares
function mostrar(secId) {
  document.querySelectorAll("main > section").forEach((sec) => {
    sec.classList.toggle("active", sec.id === secId);
  });
  document.querySelectorAll("nav button").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.sec === secId);
  });
  if (secId === "lugares" && typeof refrescarMapa === "function") {
    refrescarMapa();
  }
}

function iniciar() {
  document.querySelectorAll("nav button").forEach((btn) => {
    btn.addEventListener("click", () => {
      mostrar(btn.dataset.sec);
    });
  });
}

document.addEventListener("DOMContentLoaded", iniciar);
