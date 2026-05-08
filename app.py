# Guarda este archivo como app.py
# Luego ejecútalo con:
# python app.py
#
# Después abre:
# http://127.0.0.1:8000
#
# Para que ella lo vea por link:
# usa ngrok o despliega en Render/Vercel/Replit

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

<title>Rosalinda 🌷</title>

<style>

body{
    margin:0;
    height:100vh;
    overflow:hidden;
    display:flex;
    justify-content:center;
    align-items:center;
    background:linear-gradient(180deg,#ffb6d9,#ff69b4,#ff1493);
    font-family:Arial, Helvetica, sans-serif;
}

.container{
    position:relative;
    width:100%;
    height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    flex-direction:column;
}

.name{
    position:absolute;
    top:70px;
    font-size:70px;
    font-weight:bold;
    color:white;
    text-shadow:
        0 0 10px #fff,
        0 0 20px #ff8ad8,
        0 0 40px #ff00aa,
        0 0 60px #ff00aa;
    animation: glow 2s infinite alternate;
    z-index:10;
}

@keyframes glow{
    from{
        transform:scale(1);
    }
    to{
        transform:scale(1.05);
    }
}

.garden{
    position:relative;
    width:900px;
    height:700px;
}

.tulip{
    position:absolute;
}

.stem{
    width:8px;
    height:140px;
    background:#1f9d55;
    margin:auto;
    border-radius:10px;
}

.flower{
    position:relative;
    width:70px;
    height:70px;
    margin:auto;
}

.petal{
    position:absolute;
    width:40px;
    height:55px;
    border-radius:50%;
}

.center{
    position:absolute;
    width:22px;
    height:22px;
    background:#fff3a3;
    border-radius:50%;
    top:24px;
    left:24px;
}

.leaf{
    position:absolute;
    width:50px;
    height:20px;
    background:#34d399;
    border-radius:50px;
    top:100px;
}

.leaf.left{
    left:-35px;
    transform:rotate(-35deg);
}

.leaf.right{
    right:-35px;
    transform:rotate(35deg);
}

.message{
    position:absolute;
    bottom:40px;
    font-size:30px;
    color:white;
    text-shadow:0 0 10px #ff1493;
}

</style>
</head>

<body>

<div class="container">

<div class="name">Rosalinda 🌷</div>

<div class="garden">

    <!-- FILA 1 -->

    <div class="tulip" style="left:80px; top:180px;">
        <div class="flower">
            <div class="petal" style="background:#ff1493; left:15px;"></div>
            <div class="petal" style="background:#ff69b4; left:0px; top:10px;"></div>
            <div class="petal" style="background:#ff69b4; left:30px; top:10px;"></div>
            <div class="center"></div>
        </div>
        <div class="stem"></div>
        <div class="leaf left"></div>
        <div class="leaf right"></div>
    </div>

    <div class="tulip" style="left:250px; top:120px;">
        <div class="flower">
            <div class="petal" style="background:#ff00aa; left:15px;"></div>
            <div class="petal" style="background:#ff8ad8; left:0px; top:10px;"></div>
            <div class="petal" style="background:#ff8ad8; left:30px; top:10px;"></div>
            <div class="center"></div>
        </div>
        <div class="stem"></div>
        <div class="leaf left"></div>
        <div class="leaf right"></div>
    </div>

    <div class="tulip" style="left:430px; top:200px;">
        <div class="flower">
            <div class="petal" style="background:#ff1493; left:15px;"></div>
            <div class="petal" style="background:#ff69b4; left:0px; top:10px;"></div>
            <div class="petal" style="background:#ff69b4; left:30px; top:10px;"></div>
            <div class="center"></div>
        </div>
        <div class="stem"></div>
        <div class="leaf left"></div>
        <div class="leaf right"></div>
    </div>

    <div class="tulip" style="left:620px; top:130px;">
        <div class="flower">
            <div class="petal" style="background:#ff00cc; left:15px;"></div>
            <div class="petal" style="background:#ff99dd; left:0px; top:10px;"></div>
            <div class="petal" style="background:#ff99dd; left:30px; top:10px;"></div>
            <div class="center"></div>
        </div>
        <div class="stem"></div>
        <div class="leaf left"></div>
        <div class="leaf right"></div>
    </div>

    <!-- FILA 2 -->

    <div class="tulip" style="left:170px; top:350px;">
        <div class="flower">
            <div class="petal" style="background:#ff1493; left:15px;"></div>
            <div class="petal" style="background:#ff69b4; left:0px; top:10px;"></div>
            <div class="petal" style="background:#ff69b4; left:30px; top:10px;"></div>
            <div class="center"></div>
        </div>
        <div class="stem"></div>
        <div class="leaf left"></div>
        <div class="leaf right"></div>
    </div>

    <div class="tulip" style="left:360px; top:300px;">
        <div class="flower">
            <div class="petal" style="background:#ff00aa; left:15px;"></div>
            <div class="petal" style="background:#ff8ad8; left:0px; top:10px;"></div>
            <div class="petal" style="background:#ff8ad8; left:30px; top:10px;"></div>
            <div class="center"></div>
        </div>
        <div class="stem"></div>
        <div class="leaf left"></div>
        <div class="leaf right"></div>
    </div>

    <div class="tulip" style="left:560px; top:360px;">
        <div class="flower">
            <div class="petal" style="background:#ff1493; left:15px;"></div>
            <div class="petal" style="background:#ff69b4; left:0px; top:10px;"></div>
            <div class="petal" style="background:#ff69b4; left:30px; top:10px;"></div>
            <div class="center"></div>
        </div>
        <div class="stem"></div>
        <div class="leaf left"></div>
        <div class="leaf right"></div>
    </div>

</div>

<div class="message">
    Para la niña más hermosa del mundo 💖
</div>

</div>

</body>
</html>
"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)