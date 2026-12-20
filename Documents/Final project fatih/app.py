from flask import Flask, render_template
import sqlite3 

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/materi")
def materi():
    return render_template("materi.html")

if __name__ == "__main__":
    app.run(debug=True)

