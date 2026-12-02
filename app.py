from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head><title>YAGIZGIL</title></head>
    <body style="background:#080d19;color:white;text-align:center;padding:80px">
        <h1>YAGIZGIL</h1>
        <h2>Resmi İnternet Sitesi</h2>
        <p>YAGIZGIL ailesine hoş geldiniz.</p>
    </body>
    </html>
    """
