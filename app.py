from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RADIO-X</title>

<style>
body {
    margin: 0;
    font-family: Arial;
    background: #f3f7ff;
    color: #19365c;
}

header {
    background: white;
    padding: 25px;
    color: #1677ee;
    font-size: 27px;
    font-weight: bold;
    box-shadow: 0 2px 12px #ddd;
}

main {
    text-align: center;
    margin: 100px auto;
    padding: 20px;
}

h1 {
    font-size: 55px;
    color: #1677ee;
}

.player {
    background: white;
    padding: 35px;
    border-radius: 20px;
    max-width: 450px;
    margin: auto;
    box-shadow: 0 5px 25px #dce6f5;
}

button {
    background: #1677ee;
    color: white;
    border: none;
    padding: 15px 35px;
    border-radius: 12px;
    font-size: 17px;
}

footer {
    text-align: center;
    color: #888;
}
</style>
</head>

<body>

<header>RADIO-X</header>

<main>
    <h1>RADIO-X</h1>
    <p>Your Music. Your Radio.</p>

    <div class="player">
        <h2>RADIO-X LIVE</h2>
        <p>● RADIO READY</p>
        <audio controls></audio>
        <p>Enjoy the music.</p>
    </div>
</main>

<footer>RADIO-X © 2026</footer>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
