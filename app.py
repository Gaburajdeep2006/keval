from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    student = None
    if request.method == "POST":
        student = {
            "name": request.form.get("name", "").strip(),
            "roll": request.form.get("roll", "").strip(),
            "course": request.form.get("course", "").strip(),
            "age": request.form.get("age", "").strip(),
            "email": request.form.get("email", "").strip(),
        }
    return render_template("index.html", student=student)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
