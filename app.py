import pickle
from flask import request, Flask, render_template, redirect, url_for, flash
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/index")
def index():
    return render_template("index.html")
@app.route("/job")
def job():
    return render_template("job.html")
@app.route("/ana")
def ana():
    return render_template("ana.html")



if __name__ == "__main__":

    app.run(debug=True)