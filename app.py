import json
import uuid
from flask import Flask, render_template, request, redirect

app = Flask(__name__)
FILE = "data.json"

def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        title = request.form["title"]
        code = request.form["code"]
        language = request.form["language"]

        data = load_data()

        snippet = {
            "id": str(uuid.uuid4()),
            "title": title,
            "code": code,
            "language": language
        }

        data.append(snippet)
        save_data(data)

        return redirect("/view")

    return render_template("index.html")

@app.route("/view")
def view():
    data = load_data()
    return render_template("view.html", snippets=data)

@app.route("/delete/<id>")
def delete(id):
    data = load_data()
    data = [s for s in data if s["id"] != id]
    save_data(data)
    return redirect("/view")

if __name__ == "__main__":
    app.run(debug=True)