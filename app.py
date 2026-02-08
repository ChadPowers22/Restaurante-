from flask import Flask, render_template
from data.data import menu_data

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", menu=menu_data)

if __name__ == "__main__":
    app.run(debug=True)
