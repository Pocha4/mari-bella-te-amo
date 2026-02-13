from flask import Flask, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Para Ti 🌷</title>

<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;500;700&display=swap');

body {
    margin: 0;
    font-family: 'Poppins', sans-serif;
    background: linear-gradient(to bottom, #ffd6e8, #fff);
    text-align: center;
    overflow-x: hidden;
}

h1 {
    color: #d6336c;
    margin-top: 20px;
}

.subtitle {
    color: #555;
    font-size: 18px;
}

.garden {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    margin: 30px 10px;
}

.tulip {
    font-size: 55px;
    margin: 15px;
    cursor: pointer;
    animation: float 3s ease-in-out infinite;
    transition: transform 0.3s;
}

.tulip:hover {
    transform: scale(1.3);
}

@keyframes float {
    0% { transform: translateY(0px); }
    50% { transform: translateY(-8px); }
    100% { transform: translateY(0px); }
}

#message {
    margin: 25px 15px;
    font-size: 20px;
    color: #c9184a;
    min-height: 70px;
    animation: fade 0.6s;
}

@keyframes fade {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

.final {
    margin: 20px 15px;
    font-size: 22px;
    color: #9d0208;
    display: none;
    font-weight: bold;
}

.footer {
    margin: 25px 0;
    font-size: 14px;
    color: #888;
}

button {
    background: #ff4d6d;
    border: none;
    padding: 10px 20px;
    border-radius: 25px;
    color: white;
    font-size: 16px;
    cursor: pointer;
    margin-top: 10px;
}

button:hover {
    background: #e5383b;
}

/* 🌸 PÉTALOS SUAVES */
.petal {
    position: fixed;
    top: -10px;
    font-size: 18px;
    animation: fall linear infinite;
    opacity: 0.8;
    pointer-events: none;
}

@keyframes fall {
    0% {
        transform: translateY(-10px) rotate(0deg);
    }
    100% {
        transform: translateY(110vh) rotate(360deg);
    }
}
</style>
</head>

<body>

<h1>🌷 Feliz San Valentín, amor 🌷</h1>
<div class="subtitle">Cada tulipán guarda un pedacito de lo que siento por ti</div>

<div class="garden">
    <div class="tulip" onclick="showMessage(0)">🌷</div>
    <div class="tulip" onclick="showMessage(1)">🌷</div>
    <div class="tulip" onclick="showMessage(2)">🌷</div>
    <div class="tulip" onclick="showMessage(3)">🌷</div>
    <div class="tulip" onclick="showMessage(4)">🌷</div>
    <div class="tulip" onclick="showMessage(5)">🌷</div>
</div>

<div id="message"></div>

<div class="final" id="finalMessage">
    Y aunque hoy estemos lejos, mi amor por ti no conoce distancia.  
    Si pudiera regalarte flores reales ahora, llenaría un campo entero solo para ti.  
    Te amo más de lo que las palabras alcanzan ❤️
</div>

<div>
    <button onclick="playMusic()">🎵 Música para nosotros</button>
</div>

<audio id="music" loop>
    <source src="/static/music/accidentally.mp3" type="audio/mpeg">
</audio>


<div class="footer">
    Hecho con amor solo para ti 🌷
</div>

<script>
let messages = [
    "Tu sonrisa es mi lugar favorito en el mundo.",
    "Contigo todo se siente hogar.",
    "Incluso en la distancia, te siento cerquita.",
    "Eres mi casualidad más bonita.",
    "Gracias por existir en mi vida.",
    "Te elegiría en todas mis vidas."
];

let shown = [];

function showMessage(index) {
    document.getElementById("message").innerText = messages[index];
    if (!shown.includes(index)) {
        shown.push(index);
    }
    if (shown.length === messages.length) {
        document.getElementById("finalMessage").style.display = "block";
    }
}

function playMusic() {
    document.getElementById("music").play();
}

/* 🌸 Generador de pétalos liviano */
function createPetal() {
    const petal = document.createElement("div");
    petal.classList.add("petal");
    petal.innerText = "🌸";
    petal.style.left = Math.random() * 100 + "vw";
    petal.style.animationDuration = (6 + Math.random() * 6) + "s";
    document.body.appendChild(petal);

    setTimeout(() => {
        petal.remove();
    }, 12000);
}

setInterval(createPetal, 600);
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
