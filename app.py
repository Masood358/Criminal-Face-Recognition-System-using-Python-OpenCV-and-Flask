import os
from flask import Flask, render_template, request
from face_recognition_module import recognize_face


app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["file"]

    if file.filename == "":
        return "No file selected"

    save_path = os.path.join("static", file.filename)
    file.save(save_path)

    result = recognize_face(save_path)

    return render_template(
        "result.html",
        image_path=save_path,
        result=result
    )

if __name__ == "__main__":
    app.run(debug=True)
