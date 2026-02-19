from flask import Flask, render_template, request
import random
import string

app = Flask(__name__)

def generate_password(length, use_upper, use_digits, use_symbols):
    characters = string.ascii_lowercase

    if use_upper:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    return ''.join(random.choice(characters) for _ in range(length))

@app.route("/", methods=["GET", "POST"])
def index():
    password = ""

    if request.method == "POST":
        length = int(request.form.get("length", 8))
        use_upper = request.form.get("uppercase")
        use_digits = request.form.get("digits")
        use_symbols = request.form.get("symbols")

        password = generate_password(length, use_upper, use_digits, use_symbols)

    return render_template("index.html", password=password)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

