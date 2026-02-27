from flask import Flask, request, send_file
import qrcode

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2>QR Code Generator</h2>
    <form action="/generate">
        <input name="url" placeholder="Enter URL">
        <button type="submit">Generate QR</button>
    </form>
    """

@app.route("/generate")
def generate():
    url = request.args.get("url")

    img = qrcode.make(url)
    file_path = "qr.png"
    img.save(file_path)

    return send_file(file_path, mimetype="image/png")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
