from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, Flask! App is running."

@app.route("/about")
def about():
    return "This is a basic Flask app."

if __name__ == "__main__":
    app.run(debug=True, port=5001)
