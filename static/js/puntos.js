// puntos.js — Gestión de Mis lugares: GPS, almacenamiento local, listado, borrado y rutas

const CLAVE_PUNTOS = "puntos";
let posicionPendiente = null;

function getPuntos() {
  try {
    return JSON.parse(localStorage.getItem(CLAVE_PUNTOS) || "[]");
  } catch (err) {
    console.error("Error al leer puntos:", err);
    return [];
  }
}

function setPuntos(puntos) {
  try {
    localStorage.setItem(CLAVE_PUNTOS, JSON.stringify(puntos));
  } catch (err) {
    console.error("Error al guardar puntos:", err);
  }
}

function solicitarUbicacion() {
  if (!navigator.geolocation) {
    alert(typeof t === "function" ? t("error_gps_soporte") : "Tu navegador no soporta GPS.");
    return;
  }

  const btn = document.getElementById("btnGuardarLugar");
  const textoOriginal = btn ? btn.textContent : "";
  if (btn) {
    btn.disabled = true;
    btn.textContent = typeof t === "function" ? t("gps_obteniendo") : "Obteniendo ubicación GPS…";
  }

  function restaurarBoton() {
    if (btn) {
      btn.disabled = false;
      btn.textContent = typeof t === "function" ? t("btn_guardar_lugar") : textoOriginal;
    }
  }

  navigator.geolocation.getCurrentPosition(
    (pos) => {
      restaurarBoton();
      const coords = pos.coords;
      const precision = Math.round(coords.accuracy);

      if (precision > 30) {
        const plantilla = typeof t === "function"
          ? t("confirm_precision_baja")
          : "Precisión baja (±{acc} m). Te aconsejamos guardar en la puerta o al aire libre. ¿Deseas guardar de todos modos?";
        const msg = plantilla.replace("{acc}", precision);
        if (!confirm(msg)) {
          return;
        }
      }

      posicionPendiente = {
        lat: coords.latitude,
        lng: coords.longitude,
        precision: precision
      };

      mostrarFormularioPunto(posicionPendiente);
    },
    (err) => {
      restaurarBoton();
      let msg = typeof t === "function" ? t("error_gps_posicion") : "No se pudo obtener la señal de GPS.";
      if (err.code === 1) { // PERMISSION_DENIED
        msg = typeof t === "function" ? t("error_gps_permiso") : "No pudimos acceder a tu ubicación. Revisa los permisos.";
      }
      alert(msg);
    },
    {
      enableHighAccuracy: true,
      timeout: 12000,
      maximumAge: 0
    }
  );
}

function mostrarFormularioPunto(pos) {
  const form = document.getElementById("formPunto");
  const info = document.getElementById("precisionInfo");
  const inputNombre = document.getElementById("puntoNombre");
  const inputNota = document.getElementById("puntoNota");
  const selectTipo = document.getElementById("puntoTipo");

  if (!form) return;

  if (info) {
    info.textContent = `±${pos.precision} m`;
  }
  if (inputNombre) {
    inputNombre.value = "";
  }
  if (inputNota) {
    inputNota.value = "";
  }
  if (selectTipo) {
    selectTipo.value = "hospedaje";
  }

  form.style.display = "flex";
  if (inputNombre) {
    inputNombre.focus();
  }
  form.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

function ocultarFormularioPunto() {
  const form = document.getElementById("formPunto");
  if (form) {
    form.style.display = "none";
  }
  posicionPendiente = null;
}

function guardarPuntoDesdeFormulario(e) {
  e.preventDefault();
  if (!posicionPendiente) {
    return;
  }

  const inputNombre = document.getElementById("puntoNombre");
  const selectTipo = document.getElementById("puntoTipo");
  const inputNota = document.getElementById("puntoNota");

  const fallbackNombre = typeof t === "function" ? t("mi_lugar_defecto") : "Mi lugar";
  const nombre = (inputNombre && inputNombre.value ? inputNombre.value.trim() : "") || fallbackNombre;
  const tipo = (selectTipo && selectTipo.value) || "otro";
  const nota = inputNota && inputNota.value ? inputNota.value.trim() : "";

  const nuevo = {
    id: "pt_" + Date.now(),
    nombre: nombre,
    tipo: tipo,
    nota: nota,
    lat: posicionPendiente.lat,
    lng: posicionPendiente.lng,
    precision: posicionPendiente.precision,
    fecha: new Date().toISOString()
  };

  const puntos = getPuntos();
  puntos.unshift(nuevo);
  setPuntos(puntos);

  ocultarFormularioPunto();
  renderPuntos();

  if (typeof actualizarMarcadoresMapa === "function") {
    actualizarMarcadoresMapa(puntos);
  }
  if (typeof centrarEnPunto === "function") {
    centrarEnPunto(nuevo.lat, nuevo.lng);
  }
}

function borrarPunto(id) {
  const msg = typeof t === "function" ? t("confirm_borrar_punto") : "¿Deseas eliminar este lugar?";
  if (!confirm(msg)) {
    return;
  }

  const puntos = getPuntos().filter((p) => p.id !== id);
  setPuntos(puntos);
  renderPuntos();

  if (typeof actualizarMarcadoresMapa === "function") {
    actualizarMarcadoresMapa(puntos);
  }
}

function renderPuntos() {
  const contenedor = document.getElementById("listaPuntos");
  if (!contenedor) return;

  const puntos = getPuntos();
  if (!puntos.length) {
    const textoVacio = typeof t === "function"
      ? t("puntos_vacio")
      : "Aún no guardaste lugares. ¡Toca «Guardar este lugar» para registrar tu hospedaje o sitios favoritos!";
    contenedor.innerHTML = `<p class="puntos-vacio" data-i18n="puntos_vacio">${textoVacio}</p>`;
    return;
  }

  const labelLlegar = typeof t === "function" ? t("llevarme_ahi") : "Llevarme ahí";
  const labelBorrar = typeof t === "function" ? t("btn_borrar") : "Borrar";

  contenedor.innerHTML = puntos.map((p) => {
    const icono = p.tipo === "hospedaje" ? "🏨" : p.tipo === "turistico" ? "🏞️" : "📌";
    const tipoTexto = typeof t === "function" ? t("form_tipo_" + (p.tipo || "otro")) : (p.tipo || "otro");
    const rutaUrl = `https://www.google.com/maps/dir/?api=1&destination=${p.lat},${p.lng}&travelmode=walking`;

    return `
      <article class="card punto-card" data-id="${p.id}">
        <div class="punto-header">
          <h3 class="punto-titulo">${icono} ${escapeHtml(p.nombre || "")}</h3>
          <span class="punto-precision">±${p.precision || 0} m</span>
        </div>
        <div class="punto-tipo-label">${tipoTexto}</div>
        ${p.nota ? `<p class="card-desc">${escapeHtml(p.nota)}</p>` : ""}
        <div class="card-footer">
          <a class="btn-llegar" href="${rutaUrl}" target="_blank" rel="noopener">
            🚶 ${labelLlegar}
          </a>
          <button type="button" class="btn-borrar-punto" data-id="${p.id}">
            🗑️ ${labelBorrar}
          </button>
        </div>
      </article>
    `;
  }).join("");
}

function iniciarPuntos() {
  const btnGuardar = document.getElementById("btnGuardarLugar");
  if (btnGuardar) {
    btnGuardar.addEventListener("click", solicitarUbicacion);
  }

  const form = document.getElementById("formPunto");
  if (form) {
    form.addEventListener("submit", guardarPuntoDesdeFormulario);
  }

  const btnCancelar = document.getElementById("btnCancelarPunto");
  if (btnCancelar) {
    btnCancelar.addEventListener("click", ocultarFormularioPunto);
  }

  const lista = document.getElementById("listaPuntos");
  if (lista) {
    lista.addEventListener("click", (e) => {
      const btnBorrar = e.target.closest(".btn-borrar-punto");
      if (btnBorrar && btnBorrar.dataset.id) {
        borrarPunto(btnBorrar.dataset.id);
      }
    });
  }

  renderPuntos();
  if (typeof actualizarMarcadoresMapa === "function") {
    actualizarMarcadoresMapa(getPuntos());
  }
}

document.addEventListener("DOMContentLoaded", iniciarPuntos);
