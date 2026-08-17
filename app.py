from flask import (
    Flask, render_template, redirect, request,
    flash, url_for, session, send_from_directory
)

app = Flask(__name__)

@app.route("/")
def root():
    return redirect(url_for("home"))

@app.route("/home")
def home():
    return render_template("index.html")

@app.route("/applecake")
def applecake():
    return render_template("applecake.html")

@app.route("/Dried_scallops")
def Dried_scallops():
    return render_template("Dried_scallops.html")

if __name__ == "__main__":
    app.run()