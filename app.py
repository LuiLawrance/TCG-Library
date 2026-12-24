from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


if __name__ == "__main__":
    # macOS often uses Flask's default port, 5000, for AirPlay.
    app.run(debug=True, port=5001)
