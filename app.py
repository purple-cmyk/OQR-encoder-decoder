import os
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
)
from werkzeug.utils import secure_filename

from config import Config
from encoder import encode
from decoder import decode

app = Flask(__name__)
app.config.from_object(Config)

# folders
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
os.makedirs("static/generated", exist_ok=True)


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in app.config["ALLOWED_EXTENSIONS"]
    )


@app.route("/")
def home():
    return redirect(url_for("encoder_page"))


# ===================== ENCODER =====================
@app.route("/encoder", methods=["GET", "POST"])
def encoder_page():
    image_url = None

    if request.method == "POST":
        name = request.form.get("name")
        qr_type = request.form.get("type")

        if not name or not qr_type:
            flash("Name and type are required")
            return redirect(request.url)

        # -------- TYPE 2 --------
        if qr_type == "2":
            data2 = request.form.get("data2")
            data3 = request.form.get("data3")

            if not data2 or not data3:
                flash("data2 and data3 are required for type 2")
                return redirect(request.url)

            image_path = encode(name, "2", data3, data2)

        # -------- TYPE 3 --------
        elif qr_type == "3":
            data1 = request.form.get("data1")
            data2 = request.form.get("data2")
            data3 = request.form.get("data3")

            if not data1 or not data2 or not data3:
                flash("data1, data2, data3 are required for type 3")
                return redirect(request.url)

            image_path = encode(name, "3", data3, data2, data1)

        else:
            flash("Invalid OQR type")
            return redirect(request.url)

        if not image_path:
            flash("QR generation failed")
            return redirect(request.url)

        # ---- MOVE IMAGE INTO STATIC ----
        filename = os.path.basename(image_path)
        static_path = os.path.join("static/generated", filename)

        os.replace(image_path, static_path)

        image_url = url_for("static", filename=f"generated/{filename}")

    return render_template("encoder.html", image_url=image_url)


# ===================== DECODER =====================
@app.route("/decoder", methods=["GET", "POST"])
def decoder_page():
    v1 = v2 = v3 = None

    if request.method == "POST":
        file = request.files.get("file")

        if not file or not file.filename or file.filename == "":
            flash("No file selected")
            return redirect(request.url)

        if not allowed_file(file.filename):
            flash("File type not allowed")
            return redirect(request.url)

        filename = secure_filename(file.filename)
        path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(path)

        with open(path, "rb") as f:
            encoded_data = f.read().decode(errors="ignore")

        v1, v2, v3 = decode(encoded_data)

    return render_template("decoder.html", v1=v1, v2=v2, v3=v3)


if __name__ == "__main__":
    app.run(debug=True)
