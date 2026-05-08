# ==========================================
# GUARDA ESTE ARCHIVO COMO: app.py
# ==========================================
#
# INSTALAR:
# pip install flask
#
# EJECUTAR:
# python app.py
#
# ABRIR:
# http://127.0.0.1:8000
#
# COMPARTIR:
# ngrok http 8000
#
# ==========================================

from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """

<!DOCTYPE html>
<html lang="es">

<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Rosalinda 💖</title>

<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600&display=swap" rel="stylesheet">

<style>

*{
    margin:0;
    padding:0;
    box-sizing:border-box;
}

body{
    overflow:hidden;
    font-family:'Poppins', sans-serif;
    height:100vh;
    background:
    radial-gradient(circle at top,#ff7ac8 0%,#ff1493 30%,#5b0060 100%);
    position:relative;
}

/* FONDO BRILLANTE */

.stars{
    position:absolute;
    width:100%;
    height:100%;
    overflow:hidden;
}

.star{
    position:absolute;
    width:4px;
    height:4px;
    background:white;
    border-radius:50%;
    animation: twinkle 3s infinite;
}

@keyframes twinkle{
    0%{opacity:0.2; transform:scale(1);}
    50%{opacity:1; transform:scale(1.8);}
    100%{opacity:0.2; transform:scale(1);}
}

/* CONTENIDO */

.container{
    position:relative;
    z-index:5;
    width:100%;
    height:100vh;
    display:flex;
    flex-direction:column;
    justify-content:center;
    align-items:center;
}

/* TITULO */

.title{
    font-family:'Great Vibes', cursive;
    font-size:120px;
    color:#fff;
    text-shadow:
    0 0 10px #fff,
    0 0 20px #ffb6e6,
    0 0 40px #ff4fc3,
    0 0 80px #ff1493;
    animation: pulse 3s infinite alternate;
}

@keyframes pulse{
    from{
        transform:scale(1);
    }
    to{
        transform:scale(1.05);
    }
}

/* TEXTO */

.subtitle{
    color:white;
    font-size:30px;
    margin-top:10px;
    text-shadow:0 0 10px #ff1493;
    animation: floatText 4s ease-in-out infinite;
}

@keyframes floatText{
    0%{transform:translateY(0px);}
    50%{transform:translateY(-10px);}
    100%{transform:translateY(0px);}
}

/* TULIPANES */

.garden{
    position:absolute;
    bottom:-30px;
    width:100%;
    display:flex;
    justify-content:center;
    align-items:flex-end;
    gap:40px;
}

/* FLOR */

.tulip{
    position:relative;
    width:80px;
    animation: sway 4s ease-in-out infinite;
}

@keyframes sway{
    0%{transform:rotate(-3deg);}
    50%{transform:rotate(3deg);}
    100%{transform:rotate(-3deg);}
}

.stem{
    width:8px;
    height:180px;
    background:#18b65b;
    margin:auto;
    border-radius:20px;
}

.flower{
    position:relative;
    width:80px;
    height:80px;
}

.petal{
    position:absolute;
    width:45px;
    height:60px;
    border-radius:50%;
}

.center{
    position:absolute;
    width:22px;
    height:22px;
    background:#fff4a3;
    border-radius:50%;
    top:30px;
    left:29px;
    z-index:5;
}

/* HOJAS */

.leaf{
    position:absolute;
    width:60px;
    height:25px;
    background:#2ce67d;
    border-radius:50px;
}

.leaf.left{
    top:110px;
    left:-40px;
    transform:rotate(-35deg);
}

.leaf.right{
    top:110px;
    right:-40px;
    transform:rotate(35deg);
}

/* MARIPOSAS */

.butterfly{
    position:absolute;
    font-size:35px;
    animation: fly 15s linear infinite;
    opacity:0.8;
}

@keyframes fly{
    0%{
        transform:translateX(-100px) translateY(0px);
    }
    50%{
        transform:translateX(50vw) translateY(-100px);
    }
    100%{
        transform:translateX(110vw) translateY(20px);
    }
}

/* CORAZONES */

.heart{
    position:absolute;
    color:#ffb6e6;
    animation: hearts 8s linear infinite;
    font-size:22px;
}

@keyframes hearts{
    0%{
        transform:translateY(100vh) scale(0.5);
        opacity:0;
    }
    50%{
        opacity:1;
    }
    100%{
        transform:translateY(-120vh) scale(1.5);
        opacity:0;
    }
}

/* TARJETA */

.card{
    position:absolute;
    left:40px;
    top:120px;
    width:260px;
    padding:25px;
    border-radius:25px;
    background:rgba(255,255,255,0.1);
    backdrop-filter:blur(10px);
    color:white;
    box-shadow:0 0 30px rgba(255,255,255,0.2);
    animation: floating 5s ease-in-out infinite;
}

@keyframes floating{
    0%{transform:translateY(0px);}
    50%{transform:translateY(-10px);}
    100%{transform:translateY(0px);}
}

.card h2{
    margin-bottom:15px;
    font-size:26px;
}

.card p{
    margin:12px 0;
    font-size:18px;
}

/* MENSAJE ABAJO */

.bottom{
    position:absolute;
    bottom:35px;
    color:white;
    background:rgba(0,0,0,0.25);
    padding:14px 30px;
    border-radius:20px;
    backdrop-filter:blur(10px);
    font-size:22px;
    box-shadow:0 0 20px rgba(255,255,255,0.2);
}

/* BOTON MUSICA */

.music{
    position:absolute;
    right:40px;
    top:120px;
    width:260px;
    padding:25px;
    border-radius:25px;
    background:rgba(255,255,255,0.1);
    backdrop-filter:blur(10px);
    color:white;
    box-shadow:0 0 30px rgba(255,255,255,0.2);
    animation:floating 5s ease-in-out infinite;
}

.music h2{
    margin-bottom:20px;
}

.play{
    width:80px;
    height:80px;
    border-radius:50%;
    border:none;
    background:#ff1493;
    color:white;
    font-size:30px;
    cursor:pointer;
    box-shadow:0 0 25px #ff1493;
    transition:0.3s;
}

.play:hover{
    transform:scale(1.1);
}

/* RESPONSIVE */

@media(max-width:900px){

.title{
    font-size:80px;
    text-align:center;
}

.subtitle{
    font-size:22px;
    text-align:center;
    padding:0 20px;
}

.card,
.music{
    display:none;
}

.garden{
    gap:10px;
}

.tulip{
    transform:scale(0.8);
}

.bottom{
    font-size:16px;
    width:90%;
    text-align:center;
}

}

</style>

</head>

<body>

<!-- ESTRELLAS -->

<div class="stars">

<div class="star" style="top:10%; left:20%;"></div>
<div class="star" style="top:30%; left:50%;"></div>
<div class="star" style="top:20%; left:70%;"></div>
<div class="star" style="top:70%; left:80%;"></div>
<div class="star" style="top:60%; left:10%;"></div>
<div class="star" style="top:40%; left:30%;"></div>
<div class="star" style="top:15%; left:90%;"></div>
<div class="star" style="top:80%; left:45%;"></div>

</div>

<!-- MARIPOSAS -->

<div class="butterfly" style="top:20%; animation-delay:0s;">🦋</div>
<div class="butterfly" style="top:40%; animation-delay:4s;">🦋</div>
<div class="butterfly" style="top:60%; animation-delay:8s;">🦋</div>

<!-- CORAZONES -->

<div class="heart" style="left:10%; animation-delay:0s;">💖</div>
<div class="heart" style="left:30%; animation-delay:2s;">💕</div>
<div class="heart" style="left:50%; animation-delay:4s;">💗</div>
<div class="heart" style="left:70%; animation-delay:6s;">💞</div>
<div class="heart" style="left:90%; animation-delay:8s;">💘</div>

<!-- CONTENIDO -->

<div class="container">

<div class="title">
Rosalinda
</div>

<div class="subtitle">
Eres mi lugar favorito 💖
</div>

<!-- TARJETA -->

<div class="card">

<h2>💌 Para ti</h2>

<p>Eres increíble ✨</p>
<p>Gracias por existir 🌷</p>
<p>Iluminas mi vida 💖</p>
<p>Te amo muchísimo 💕</p>

</div>

<!-- MUSICA -->

<div class="music">

<h2>🎵 Nuestra canción</h2>

<center>

<button class="play" onclick="playMusic()">
▶
</button>

</center>

</div>

<!-- FLORES -->

<div class="garden">

<!-- TULIPAN -->

<div class="tulip">

<div class="flower">
<div class="petal" style="background:#ff1493; left:18px;"></div>
<div class="petal" style="background:#ff69b4; left:0px; top:10px;"></div>
<div class="petal" style="background:#ff69b4; left:35px; top:10px;"></div>
<div class="center"></div>
</div>

<div class="stem"></div>

<div class="leaf left"></div>
<div class="leaf right"></div>

</div>

<!-- TULIPAN -->

<div class="tulip" style="animation-delay:1s;">

<div class="flower">
<div class="petal" style="background:#ff4fc3; left:18px;"></div>
<div class="petal" style="background:#ff8ad8; left:0px; top:10px;"></div>
<div class="petal" style="background:#ff8ad8; left:35px; top:10px;"></div>
<div class="center"></div>
</div>

<div class="stem"></div>

<div class="leaf left"></div>
<div class="leaf right"></div>

</div>

<!-- TULIPAN -->

<div class="tulip" style="animation-delay:2s;">

<div class="flower">
<div class="petal" style="background:#ff1493; left:18px;"></div>
<div class="petal" style="background:#ff69b4; left:0px; top:10px;"></div>
<div class="petal" style="background:#ff69b4; left:35px; top:10px;"></div>
<div class="center"></div>
</div>

<div class="stem"></div>

<div class="leaf left"></div>
<div class="leaf right"></div>

</div>

<!-- TULIPAN -->

<div class="tulip" style="animation-delay:3s;">

<div class="flower">
<div class="petal" style="background:#ff00cc; left:18px;"></div>
<div class="petal" style="background:#ff99dd; left:0px; top:10px;"></div>
<div class="petal" style="background:#ff99dd; left:35px; top:10px;"></div>
<div class="center"></div>
</div>

<div class="stem"></div>

<div class="leaf left"></div>
<div class="leaf right"></div>

</div>

<!-- TULIPAN -->

<div class="tulip" style="animation-delay:4s;">

<div class="flower">
<div class="petal" style="background:#ff1493; left:18px;"></div>
<div class="petal" style="background:#ff69b4; left:0px; top:10px;"></div>
<div class="petal" style="background:#ff69b4; left:35px; top:10px;"></div>
<div class="center"></div>
</div>

<div class="stem"></div>

<div class="leaf left"></div>
<div class="leaf right"></div>

</div>

</div>

<div class="bottom">
Gracias por llenar mi vida de colores 🌈💖
</div>

</div>

<audio id="song" loop>
<source src="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3" type="audio/mp3">
</audio>

<script>

function playMusic(){

const audio = document.getElementById("song");

audio.play();

}

</script>

</body>
</html>

"""

if __name__ == "__main__":
    app.run()