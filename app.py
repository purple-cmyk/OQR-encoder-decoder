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
def validate_input_lengths(data_list):
    """Validate that input strings have similar lengths (within 10 char difference)."""
    if not data_list or all(not d for d in data_list):
        return True
    
    non_empty = [d for d in data_list if d]
    if len(non_empty) < 2:
        return True
    
    min_len = min(len(d) for d in non_empty)
    max_len = max(len(d) for d in non_empty)
    
    # Allow max 10 character difference to keep QR versions compatible
    return (max_len - min_len) <= 10


@app.route("/encoder", methods=["GET", "POST"])
def encoder_page():
    image_url = None

    if request.method == "POST":
        name = request.form.get("name")  # Get name from form
        qr_type = request.form.get("type")

        if not qr_type:
            flash("Type is required")
            return redirect(request.url)

        # -------- TYPE 2 --------
        if qr_type == "2":
            data2 = request.form.get("data2")
            data3 = request.form.get("data3")

            if not data2 or not data3:
                flash("Data 2 and Data 3 are required for Type 2")
                return redirect(request.url)

            # Validate input lengths are similar
            if not validate_input_lengths([data2, data3]):
                flash("Input length difference too large. Keep strings within 10 characters of each other.")
                return redirect(request.url)

            # Type 2 doesn't use data1, pass None
            image_path = encode(name, "2", data3, data2, data1=None)

        # -------- TYPE 3 --------
        elif qr_type == "3":
            data1 = request.form.get("data1")
            data2 = request.form.get("data2")
            data3 = request.form.get("data3")

            if not data1 or not data2 or not data3:
                flash("Data 1, Data 2, and Data 3 are required for Type 3")
                return redirect(request.url)

            # Validate input lengths are similar
            if not validate_input_lengths([data1, data2, data3]):
                flash("Input length difference too large. Keep strings within 10 characters of each other.")
                return redirect(request.url)

            image_path = encode(name, "3", data3, data2, data1)

        else:
            flash("Invalid OQR type")
            return redirect(request.url)

        if not image_path:
            flash("QR generation failed")
            return redirect(request.url)

        # Get just the filename for URL generation
        filename = os.path.basename(image_path)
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

        # Pass the file path to decode function
        v1, v2, v3 = decode(path)

    return render_template("decoder.html", v1=v1, v2=v2, v3=v3)


if __name__ == "__main__":
    app.run(debug=True)