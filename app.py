from flask import Flask, render_template
import database as db

app = Flask(__name__)

@app.route("/")
def home():
    data = db.get_leaderboard()
    return render_template("index.html", data=data)

app.run(host="0.0.0.0", port=5000)