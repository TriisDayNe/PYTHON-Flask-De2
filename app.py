from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>PYTHON-Flask</h1>
    <h2>CI/CD GitHub Actions - Render</h2>
    <p>Version 2.0</p>
    """

if __name__ == "__main__":
    app.run()