// chat.js — Lógica de chat, reconocimiento de voz (STT), síntesis de voz (TTS) y animación de Kapli

let activeRecognition = null;
let sttFallbackIntento = false;

function setStatus(estado) {
  const statusEl = document.getElementById("status");
  if (!statusEl) return;
  if (estado === "escuchando") {
    statusEl.textContent = t("status_escuchando");
  } else if (estado === "pensando") {
    statusEl.textContent = t("status_pensando");
  } else {
    statusEl.textContent = t("status_listo");
  }
}

function agregarBurbuja(tipo, texto) {
  const contenedor = document.getElementById("mensajes");
  if (!contenedor) return null;

  const div = document.createElement("div");
  div.className = `mensaje ${tipo}`;
  div.textContent = texto;
  contenedor.appendChild(div);
  div.scrollIntoView({ behavior: "smooth", block: "end" });
  return div;
}

function mostrarEscribiendo() {
  const contenedor = document.getElementById("mensajes");
  if (!contenedor) return null;

  const div = document.createElement("div");
  div.id = "indicadorEscribiendo";
  div.className = "mensaje escribiendo";
  div.textContent = t("escribiendo");
  contenedor.appendChild(div);
  div.scrollIntoView({ behavior: "smooth", block: "end" });
  return div;
}

function ocultarEscribiendo() {
  const div = document.getElementById("indicadorEscribiendo");
  if (div) div.remove();
}

function renderTarjetas(items) {
  if (!items || !items.length) return;
  const contenedor = document.getElementById("mensajes");
  if (!contenedor) return;

  const grupo = document.createElement("div");
  grupo.className = "grupo-tarjetas";
  grupo.innerHTML = items.map((it) => tarjeta(it)).join("");
  contenedor.appendChild(grupo);
  grupo.scrollIntoView({ behavior: "smooth", block: "end" });
}

function extraerFrasesCortas(texto) {
  if (!texto) return "";
  const oraciones = texto.match(/[^.!?]+[.!?]+/g);
  if (oraciones && oraciones.length > 2) {
    return oraciones.slice(0, 2).join(" ").trim();
  }
  if (texto.length > 180) {
    const punto = texto.indexOf(".", 100);
    if (punto !== -1) return texto.slice(0, punto + 1).trim();
  }
  return texto;
}

function detenerVoz() {
  if ("speechSynthesis" in window) {
    window.speechSynthesis.cancel();
  }
  document.body.classList.remove("talking");
  const btnDetener = document.getElementById("btnDetenerVoz");
  if (btnDetener) btnDetener.style.display = "none";
}

function hablar(texto) {
  if (!("speechSynthesis" in window) || !texto) return;

  detenerVoz();

  const textoLectura = extraerFrasesCortas(texto);
  const utter = new SpeechSynthesisUtterance(textoLectura);
  const lang = window.idioma || "es";
  utter.lang = lang === "en" ? "en-US" : "es-BO";

  const voces = window.speechSynthesis.getVoices();
  const prefijo = lang === "en" ? "en" : "es";
  const voz = voces.find((v) => v.lang && v.lang.toLowerCase().startsWith(prefijo));
  if (voz) utter.voice = voz;

  utter.onstart = () => {
    document.body.classList.add("talking");
    const btnDetener = document.getElementById("btnDetenerVoz");
    if (btnDetener) btnDetener.style.display = "inline-flex";
  };

  utter.onend = () => {
    document.body.classList.remove("talking");
    const btnDetener = document.getElementById("btnDetenerVoz");
    if (btnDetener) btnDetener.style.display = "none";
  };

  utter.onerror = () => {
    document.body.classList.remove("talking");
    const btnDetener = document.getElementById("btnDetenerVoz");
    if (btnDetener) btnDetener.style.display = "none";
  };

  window.speechSynthesis.speak(utter);
}

async function enviar(texto) {
  const msg = (texto || "").trim();
  if (!msg) return;

  agregarBurbuja("user", msg);
  setStatus("pensando");
  mostrarEscribiendo();

  const inputChat = document.getElementById("inputChat");
  if (inputChat) inputChat.value = "";

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        texto: msg,
        idioma: window.idioma || "es"
      })
    });

    ocultarEscribiendo();

    if (!res.ok) {
      throw new Error(`HTTP ${res.status}`);
    }

    const data = await res.json();
    agregarBurbuja("kapli", data.texto || "");
    if (data.items && data.items.length) {
      renderTarjetas(data.items);
    }
    hablar(data.texto || "");
    setStatus("listo");
  } catch (err) {
    ocultarEscribiendo();
    console.error("Error en enviar:", err);
    agregarBurbuja("kapli", t("error_conexion"));
    setStatus("listo");
  }
}

function escuchar() {
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SpeechRecognition) {
    alert(t("error_mic_soporte"));
    return;
  }

  if (activeRecognition) {
    try {
      activeRecognition.stop();
    } catch (_) {}
    activeRecognition = null;
    document.body.classList.remove("listening");
    setStatus("listo");
    return;
  }

  detenerVoz();

  const lang = window.idioma || "es";
  const rec = new SpeechRecognition();
  rec.continuous = false;
  rec.interimResults = false;
  rec.maxAlternatives = 1;

  rec.lang = lang === "en" ? "en-US" : (sttFallbackIntento ? "es-419" : "es-BO");

  rec.onstart = () => {
    document.body.classList.add("listening");
    setStatus("escuchando");
  };

  rec.onresult = (e) => {
    const transcript = e.results && e.results[0] && e.results[0][0] && e.results[0][0].transcript;
    if (transcript) {
      const inputChat = document.getElementById("inputChat");
      if (inputChat) inputChat.value = transcript;
      enviar(transcript);
    }
  };

  rec.onerror = (e) => {
    console.warn("SpeechRecognition error:", e.error);
    if (!sttFallbackIntento && lang === "es" && (e.error === "language-not-supported" || e.error === "no-speech")) {
      sttFallbackIntento = true;
      activeRecognition = null;
      document.body.classList.remove("listening");
      setTimeout(() => escuchar(), 200);
      return;
    }
    sttFallbackIntento = false;
    document.body.classList.remove("listening");
    setStatus("listo");
  };

  rec.onend = () => {
    activeRecognition = null;
    sttFallbackIntento = false;
    document.body.classList.remove("listening");
    const statusEl = document.getElementById("status");
    if (statusEl && statusEl.textContent === t("status_escuchando")) {
      setStatus("listo");
    }
  };

  activeRecognition = rec;
  try {
    rec.start();
  } catch (err) {
    console.error("Error al iniciar reconocimiento:", err);
    document.body.classList.remove("listening");
    setStatus("listo");
    activeRecognition = null;
  }
}

function iniciarChat() {
  const formChat = document.getElementById("formChat");
  const inputChat = document.getElementById("inputChat");
  const btnMic = document.getElementById("btnMic");
  const btnDetenerVoz = document.getElementById("btnDetenerVoz");

  if (formChat) {
    formChat.addEventListener("submit", (e) => {
      e.preventDefault();
      if (inputChat) enviar(inputChat.value);
    });
  }

  if (btnMic) {
    btnMic.addEventListener("click", () => {
      escuchar();
    });
  }

  if (btnDetenerVoz) {
    btnDetenerVoz.addEventListener("click", () => {
      detenerVoz();
    });
  }

  document.querySelectorAll(".spots .chip").forEach((chip) => {
    chip.addEventListener("click", () => {
      const i18nKey = chip.getAttribute("data-i18n");
      const promptKey = "prompt_" + i18nKey;
      const texto = t(promptKey) || chip.textContent.replace(/^[^\w¿?]+/, "").trim();
      enviar(texto);
    });
  });

  if ("speechSynthesis" in window) {
    window.speechSynthesis.onvoiceschanged = () => {
      window.speechSynthesis.getVoices();
    };
  }
}

document.addEventListener("DOMContentLoaded", iniciarChat);
