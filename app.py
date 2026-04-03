from flask import Flask, render_template
from routes.generate import generate_bp
from routes.gesture import gesture_bp

print("APP FILE STARTED")

app = Flask(__name__)
app.register_blueprint(generate_bp)
app.register_blueprint(gesture_bp)

@app.route("/")
def home():
    return render_template("index.html", gesture_available=True)

if __name__ == "__main__":
    print("RUNNING FLASK")
    app.run(debug=False, use_reloader=False)