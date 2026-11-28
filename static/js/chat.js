// chat.js — Lógica de chat, reconocimiento de voz (STT), síntesis de voz (TTS) y animación de Kapli

// Precargar imágenes de Kapli para animación suave
const imgKapliCerrada = new Image();
imgKapliCerrada.src = "img/kapli_cerrada.png";
const imgKapliAbierta = new Image();
imgKapliAbierta.src = "img/kapli_abierta.png";

let activeRecognition = null;
let sttFallbackIntento = false;
let timerBoca = null;
let bocaAbierta = false;
let frasesEnCola = 0;

const PREGUNTAS_SUGERIDAS = [
  {
    key: "chip_presupuesto_2d",
    es: "💰 Presupuesto para 2 días",
    en: "💰 Budget for 2 days",
    prompt_es: "¿Cuánto presupuesto aproximado necesito para 2 días en Tarija en Bs. y USD?",
    prompt_en: "What approximate budget do I need for 2 days in Tarija in Bs. and USD?"
  },
  {
    key: "chip_presupuesto_dia",
    es: "💵 Costo diario aproximado",
    en: "💵 Approximate daily cost",
    prompt_es: "¿Cuál es el costo aproximado por día para visitar Tarija?",
    prompt_en: "What is the approximate daily cost to visit Tarija?"
  },
  {
    key: "chip_comer",
    es: "🍲 ¿Dónde comer algo típico?",
    en: "🍲 Where to eat typical food?",
    prompt_es: "¿Dónde puedo comer algo típico?",
    prompt_en: "Where can I eat typical food?"
  },
  {
    key: "chip_itinerario_1d",
    es: "📅 Itinerario de 1 día (con paradas y comida)",
    en: "📅 1-day itinerary (with stops and food)",
    prompt_es: "Recomiéndame un itinerario de 1 día organizado por horas con 3 a 5 paradas y al menos una comida típica",
    prompt_en: "Recommend a 1-day itinerary organized by hours with 3 to 5 stops and at least one typical food"
  },
  {
    key: "chip_itinerario_fin_semana",
    es: "🗓️ Itinerario fin de semana",
    en: "🗓️ Weekend itinerary",
    prompt_es: "Arma un itinerario de 2 días por horas con paradas y comidas recomendadas",
    prompt_en: "Plan a 2-day itinerary by hours with stops and recommended meals"
  },
  {
    key: "chip_emergencia",
    es: "🚨 Números de emergencia",
    en: "🚨 Emergency numbers",
    prompt_es: "¿Cuáles son los números de emergencia y auxilio en Tarija?",
    prompt_en: "What are the emergency numbers in Tarija?"
  },
  {
    key: "chip_emergencia_medica",
    es: "🏥 Auxilio médico / Ambulancia",
    en: "🏥 Medical help / Ambulance",
    prompt_es: "Necesito el número de ambulancia y auxilio médico en Tarija",
    prompt_en: "I need the ambulance and medical emergency number in Tarija"
  },
  {
    key: "chip_frases",
    es: "🗣️ Frases útiles para el viaje",
    en: "🗣️ Useful travel phrases",
    prompt_es: "¿Qué frases útiles o expresiones chapacas me recomiendas para moverme en Tarija?",
    prompt_en: "What useful phrases or local expressions do you recommend for traveling in Tarija?"
  },
  {
    key: "chip_frase_chura",
    es: "✨ ¿Qué significa «chura»?",
    en: "✨ What does «chura» mean?",
    prompt_es: "¿Qué significa la frase «¡Qué chura está Tarija!» y cómo se dice en inglés?",
    prompt_en: "What does the phrase «¡Qué chura está Tarija!» mean and how do you translate it?"
  },
  {
    key: "chip_eventos_mes",
    es: "🎉 Eventos de este mes",
    en: "🎉 Events this month",
    prompt_es: "¿Qué eventos o fiestas tradicionales hay este mes en Tarija?",
    prompt_en: "What festivals or events are happening this month in Tarija?"
  },
  {
    key: "chip_rutas_tarija",
    es: "🍇 Ruta del vino y rutas temáticas",
    en: "🍇 Wine and themed routes",
    prompt_es: "¿Cuáles son las rutas turísticas temáticas de Tarija y qué lugares abarcan?",
    prompt_en: "What themed tourist routes exist in Tarija and what places do they cover?"
  },
  {
    key: "chip_lugares",
    es: "🏛️ Lugares para visitar",
    en: "🏛️ Places to visit",
    prompt_es: "¿Qué lugares puedo visitar?",
    prompt_en: "What places can I visit?"
  },
  {
    key: "chip_hospedajes",
    es: "🏨 Hospedajes económicos",
    en: "🏨 Budget stays",
    prompt_es: "Hospedajes económicos",
    prompt_en: "Budget accommodations"
  }
];

function renderChipsSugeridos() {
  const contenedor = document.getElementById("chips");
  if (!contenedor) return;
  const lang = window.idioma || "es";
  contenedor.innerHTML = PREGUNTAS_SUGERIDAS.map((p) => {
    const texto = lang === "en" ? p.en : p.es;
    return `<button type="button" class="chip" data-key="${p.key}">${texto}</button>`;
  }).join("");

  contenedor.querySelectorAll(".chip").forEach((btn, index) => {
    btn.addEventListener("click", () => {
      const p = PREGUNTAS_SUGERIDAS[index];
      const lang = window.idioma || "es";
      const prompt = lang === "en" ? p.prompt_en : p.prompt_es;
      enviar(prompt);
    });
  });
}
window.renderChipsSugeridos = renderChipsSugeridos;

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

function animarBoca(on) {
  if (timerBoca) {
    clearInterval(timerBoca);
    timerBoca = null;
  }
  const imgAvatar = document.getElementById("kapli-avatar");
  if (!on) {
    document.body.classList.remove("talking");
    bocaAbierta = false;
    if (imgAvatar) imgAvatar.src = "img/kapli_cerrada.png";
    const btnDetener = document.getElementById("btnDetenerVoz");
    if (btnDetener) btnDetener.style.display = "none";
    return;
  }

  document.body.classList.add("talking");
  const btnDetener = document.getElementById("btnDetenerVoz");
  if (btnDetener) btnDetener.style.display = "inline-flex";

  timerBoca = setInterval(() => {
    bocaAbierta = !bocaAbierta;
    if (imgAvatar) {
      imgAvatar.src = bocaAbierta ? "img/kapli_abierta.png" : "img/kapli_cerrada.png";
    }
  }, 180);
}

function detenerVoz() {
  frasesEnCola = 0;
  if ("speechSynthesis" in window) {
    window.speechSynthesis.cancel();
  }
  animarBoca(false);
}

function hablar(texto) {
  if (!("speechSynthesis" in window) || !texto) return;

  detenerVoz();

  const textoLectura = extraerFrasesCortas(texto);
  const lang = window.idioma || "es";
  const voces = window.speechSynthesis.getVoices();
  const prefijo = lang === "en" ? "en" : "es";
  const voz = voces.find((v) => v.lang && v.lang.toLowerCase().startsWith(prefijo));

  const frases = (textoLectura.match(/[^.!?]+[.!?]+|\S[^.!?]*/g) || [textoLectura])
    .map((f) => f.trim())
    .filter(Boolean);

  frasesEnCola = frases.length;
  animarBoca(true);

  frases.forEach((frase) => {
    const utter = new SpeechSynthesisUtterance(frase);
    utter.lang = lang === "en" ? "en-US" : "es-BO";
    if (voz) utter.voice = voz;

    utter.onend = () => {
      frasesEnCola = Math.max(0, frasesEnCola - 1);
      if (frasesEnCola === 0 && !window.speechSynthesis.pending) {
        animarBoca(false);
      }
    };

    utter.onerror = () => {
      frasesEnCola = Math.max(0, frasesEnCola - 1);
      if (frasesEnCola === 0) {
        animarBoca(false);
      }
    };

    window.speechSynthesis.speak(utter);
  });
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

  const btnMicSm = document.getElementById("btnMicSm");
  if (btnMicSm) {
    btnMicSm.addEventListener("click", () => {
      escuchar();
    });
  }

  if (btnDetenerVoz) {
    btnDetenerVoz.addEventListener("click", () => {
      detenerVoz();
    });
  }

  renderChipsSugeridos();

  if ("speechSynthesis" in window) {
    window.speechSynthesis.onvoiceschanged = () => {
      window.speechSynthesis.getVoices();
    };
  }
}

document.addEventListener("DOMContentLoaded", iniciarChat);
