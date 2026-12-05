from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
tasks = [{"text": "Deploy Flask app on Render", "done": True}]

@app.route("/")
def index():
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    text = request.form.get("text", "").strip()
    if text:
        tasks.append({"text": text, "done": False})
    return redirect(url_for("index"))

@app.route("/toggle/<int:i>")
def toggle(i):
    if 0 <= i < len(tasks):
        tasks[i]["done"] = not tasks[i]["done"]
    return redirect(url_for("index"))

@app.route("/healthz")
def health():
    return {"status": "ok"}, 200
