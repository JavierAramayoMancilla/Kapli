const speakBtn = document.getElementById("speakBtn");
const textBox = document.getElementById("text");
const message = document.getElementById("message");
const statusBubble = document.getElementById("status");

let currentAudio = null;

function setTalking(on) {
  document.body.classList.toggle("talking", on);
}

speakBtn.addEventListener("click", async () => {
  const text = textBox.value.trim();

  if (!text) {
    message.textContent = "Escribí una frase primero, pues.";
    textBox.focus();
    return;
  }

  speakBtn.disabled = true;
  message.textContent = "Generando voz...";
  statusBubble.textContent = "Ya voy, che...";

  setTalking(false);

  if (currentAudio) {
    currentAudio.pause();
    currentAudio = null;
  }

  try {
    const response = await fetch("/api/speak", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ text }),
    });

    if (!response.ok) {
      const err = await response.json().catch(() => ({}));
      throw new Error(err.error || "Error al generar la voz.");
    }

    const blob = await response.blob();
    const audioUrl = URL.createObjectURL(blob);

    currentAudio = new Audio(audioUrl);

    currentAudio.onplay = () => {
      setTalking(true);
      statusBubble.textContent = "¡Hablando pues!";
      message.textContent = "Reproduciendo audio...";
    };

    currentAudio.onended = () => {
      setTalking(false);
      statusBubble.textContent = "¡Listo pues, che!";
      message.textContent = "Terminó de hablar.";
      speakBtn.disabled = false;
      URL.revokeObjectURL(audioUrl);
    };

    currentAudio.onerror = () => {
      setTalking(false);
      message.textContent = "Error al reproducir el audio.";
      speakBtn.disabled = false;
      URL.revokeObjectURL(audioUrl);
    };

    await currentAudio.play();
  } catch (err) {
    console.error(err);

    message.textContent = err.message;
    statusBubble.textContent = "¡Ups, una macana!";

    setTalking(false);
    speakBtn.disabled = false;
  }
});

textBox.value =
  "¡Buenas, pues! ¿Cómo andás, che? Aquí estoy, tranquilo nomás, tomando un matecito. Si necesitás algo, decime nomás, ahijau.";
