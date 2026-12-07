import os
import uuid
from flask import Flask, render_template, request, redirect, send_from_directory, abort, url_for
import meme
import time

RESULT_FOLDER = "results"
TIME = 10*60

app = Flask(__name__)

os.makedirs(RESULT_FOLDER, exist_ok=True)

def clean_files():
    now = time.time()
    for name in os.listdir(RESULT_FOLDER):
        path = os.path.join(RESULT_FOLDER, name)
        if os.path.isfile(path) and now - os.path.getmtime(path) > TIME:
            try:
                os.remove(path)
            except OSError:
                pass

@app.route('/', methods=['GET', 'POST'])
def index():
    error = None
    if request.method == 'POST':
        clean_files()
        file = request.files.get('file')
        zgoraj = request.form['zgoraj']
        spodaj = request.form['spodaj']
        if file and file.filename:
            output = f"{uuid.uuid4()}.png"
            try:
                meme.generate_meme(file.stream, zgoraj, spodaj, os.path.join(RESULT_FOLDER, output))
                return redirect(url_for("show_meme", name=output))
            except OSError:
                error = "Datoteke ni mogoče odpreti kot sliko."
    return render_template('index.html', output=None, error=error)

@app.route("/meme/<name>")
def show_meme(name):
    if not os.path.isfile(os.path.join(RESULT_FOLDER, name)):
        abort(404)
    return render_template("index.html", output=name, error=None)

@app.route("/results/<name>")
def result(name):
    return send_from_directory(RESULT_FOLDER, name)

if __name__ == "__main__":
    port = int(os.environ.get("PORT"))
    app.run(debug=True, host='0.0.0.0', port=port)