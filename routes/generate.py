from flask import Blueprint, request, jsonify
from services.video_generator import generate_video
from services.tts_engine import text_to_speech
import os
import uuid
import traceback

generate_bp = Blueprint("generate", __name__)

@generate_bp.route("/generate", methods=["POST"])
def generate():
    text = request.form.get("text")
    voice_type = request.form.get("voice_type", "female")
    quality = request.form.get("quality", "fast")
    image = request.files.get("image")

    if not text or not image:
        return jsonify({
            "status": "error",
            "message": "Missing input"
        }), 400

    os.makedirs("static/uploads", exist_ok=True)
    os.makedirs("static/outputs", exist_ok=True)

    uid = str(uuid.uuid4())[:8]

    image_path = f"static/uploads/{uid}.png"
    audio_path = f"static/uploads/{uid}.wav"
    output_path = f"static/outputs/{uid}"

    image.save(image_path)

    try:
        print("STEP 1: Request received", flush=True)
        print("STEP 2: Image saved ->", image_path, flush=True)

        text_to_speech(text, audio_path, voice_type=voice_type)
        print("STEP 3: Audio created ->", audio_path, flush=True)

        video_file = generate_video(
            image_path=image_path,
            audio_path=audio_path,
            output_dir=output_path,
            quality=quality
        )
        print("STEP 4: Video generated ->", video_file, flush=True)

        return jsonify({
            "status": "success",
            "message": "Video generated successfully",
            "video_url": video_file
        })

    except Exception as e:
        print("ERROR:", str(e), flush=True)
        print(traceback.format_exc(), flush=True)
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500