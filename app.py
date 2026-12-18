from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>PYTHON-Flask</h1>
    <h2>CI/CD GitHub Actions - Render</h2>
    <h3>Trí đã có mặt tại đây (-.-)</h3>
    <p>Version 3.0</p>
    """

if __name__ == "__main__":
    app.run()