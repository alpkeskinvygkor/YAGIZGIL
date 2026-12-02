
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    kadro = [
        ("ALP", "Geçici Leader"),
        ("TURKSAD", "Acting Boss"),
        ("EMIR", "YG Capo"),
        ("DAMON", "Capo")
    ]

    html = """
    <html>
    <head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>YAGIZGIL</title>
    <style>
    body {
        background: #080d19;
        color: white;
        font-family: Arial;
        text-align: center;
        padding: 25px;
    }
    h1 { color: #d8b66c; }
    .uye {
        background: #151e30;
        border: 1px solid #8c713e;
        padding: 18px;
        margin: 15px auto;
        border-radius: 12px;
        max-width: 400px;
    }
    .rutbe { color: #d8b66c; }
    </style>
    </head>
    <body>
    <h1>YAGIZGIL</h1>
    <h2>RESMİ KADRO</h2>
    """

    for isim, rutbe in kadro:
        html += f'''
        <div class="uye">
        <h2>{isim}</h2>
        <p class="rutbe">{rutbe}</p>
        </div>
        '''

    html += "</body></html>"
    return html