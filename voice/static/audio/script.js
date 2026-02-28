// Speech Recognition
const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
if (!SpeechRecognition) {
    alert("Speech recognition is not supported in this browser. Please use Chrome or Edge.");
}
const recognition = new SpeechRecognition();

recognition.lang = "en-US";
recognition.continuous = false;

const startBtn = document.getElementById("startBtn");
const inputText = document.getElementById("inputText");
const outputText = document.getElementById("outputText");
const translateBtn = document.getElementById("translateBtn");
const audio = document.getElementById("audio");


startBtn.onclick = () => {
    recognition.start();
};


recognition.onresult = (event) => {
    const speech = event.results[0][0].transcript;
    inputText.value = speech;
};


// Translate Button
translateBtn.onclick = async () => {

    const text = inputText.value;
    const language = document.getElementById("language").value;

    const res = await fetch("/translate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            text: text,
            language: language
        })
    });

    const data = await res.json();

    outputText.value = data.translated;
    audio.src = data.audio;
    audio.play();
};