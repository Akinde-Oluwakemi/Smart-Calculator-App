from flask import Flask, render_template, request
import math
import os

app = Flask(__name__)

# Allowed math functions for safety
allowed_names = {
    "sqrt": math.sqrt,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "log": math.log10,
    "pi": math.pi,
    "e": math.e
}

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    if request.method == "POST":
        expression = request.form["expression"]
        try:
            expression = expression.replace("^", "**")
            result = eval(expression, {"__builtins__": None}, allowed_names)
        except:
            result = "Invalid Expression"
    return render_template("index.html", result=result)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
