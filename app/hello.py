import os
from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello():
    version = os.getenv("APP_VERSION", "dev")
    color = os.getenv("APP_COLOR", "none")
    return f"Hello, World! color={color} version={version}\n"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8050)