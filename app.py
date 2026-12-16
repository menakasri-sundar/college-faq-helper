from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>College FAQ Helper</h1><p>It works.</p>"

@app.route("/about")
def about():
    return "<h1>About Me</h1><p>Built by Menaka Sri.</p>"

if __name__ == "__main__":
    app.run(debug=True)