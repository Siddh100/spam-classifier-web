from flask import Flask, render_template, request
from model import predict_message

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = ""
    message = ""

    if request.method == "POST":
        message = request.form["message"]
        prediction = predict_message(message)

    return render_template("index.html", prediction=prediction, message=message)


if __name__ == "__main__":
    app.run(debug=True)
