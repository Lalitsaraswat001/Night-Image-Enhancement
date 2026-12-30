from flask import Flask, request, jsonify, url_for, render_template
from pathlib import Path
from werkzeug.utils import secure_filename
from enhancement.enhancer import NightImageEnhancer
import uuid

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent

UPLOAD_FOLDER = BASE_DIR / "static" / "uploads"
RESULT_FOLDER = BASE_DIR / "static" / "results"

UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)
RESULT_FOLDER.mkdir(parents=True, exist_ok=True)

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}

# Load the AI model only once
enhancer = NightImageEnhancer()


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/enhance", methods=["POST"])
def enhance_image():

    if "image" not in request.files:
        return jsonify({
            "success": False,
            "message": "No image uploaded"
        }), 400

    file = request.files["image"]

    if file.filename == "":
        return jsonify({
            "success": False,
            "message": "Please select an image"
        }), 400

    if not allowed_file(file.filename):
        return jsonify({
            "success": False,
            "message": "Unsupported image format"
        }), 400

    try:
        original_name = secure_filename(file.filename)
        extension = original_name.rsplit(".", 1)[1].lower()

        unique_id = uuid.uuid4().hex

        input_filename = f"{unique_id}.{extension}"
        output_filename = f"{unique_id}_enhanced.jpg"

        input_path = UPLOAD_FOLDER / input_filename
        output_path = RESULT_FOLDER / output_filename

        file.save(input_path)

        enhancer.enhance(
            input_path,
            output_path
        )

        return jsonify({
            "success": True,
            "message": "Image enhanced successfully",
            "original_image": url_for(
                "static",
                filename=f"uploads/{input_filename}"
            ),
            "enhanced_image": url_for(
                "static",
                filename=f"results/{output_filename}"
            )
        })

    except Exception as e:
        app.logger.exception("Image enhancement failed")

        return jsonify({
            "success": False,
            "message": "Image enhancement failed"
        }), 500


@app.errorhandler(413)
def file_too_large(error):
    return jsonify({
        "success": False,
        "message": "Image size must be below 10 MB"
    }), 413


if __name__ == "__main__":
    print("RUNNING UPDATED APP - LUMINA AI")
    app.run(
        debug=True,
        use_reloader=False
    )
