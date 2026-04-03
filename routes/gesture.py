from flask import Blueprint, render_template, Response

gesture_bp = Blueprint("gesture", __name__)

@gesture_bp.route("/gesture")
def gesture_home():
    return render_template("gesture.html")

@gesture_bp.route("/gesture_feed")
def gesture_feed():
    from services.gesture_service import generate_gesture_frames
    return Response(
        generate_gesture_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )