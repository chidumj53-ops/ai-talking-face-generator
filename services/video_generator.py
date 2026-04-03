import subprocess
import os
import sys
import shutil

def generate_video(image_path, audio_path, output_dir, quality="fast"):
    os.makedirs(output_dir, exist_ok=True)

    project_root = os.path.abspath(os.getcwd())
    sadtalker_dir = os.path.join(project_root, "SadTalker")
    sadtalker_path = os.path.join(sadtalker_dir, "inference.py")

    image_path = os.path.abspath(image_path)
    audio_path = os.path.abspath(audio_path)
    output_dir = os.path.abspath(output_dir)

    if quality == "hq":
        command = [
            sys.executable,
            sadtalker_path,
            "--driven_audio", audio_path,
            "--source_image", image_path,
            "--result_dir", output_dir,
            "--still",
            "--preprocess", "crop",
            "--size", "512",
            "--enhancer", "gfpgan"
        ]
    else:
        command = [
            sys.executable,
            sadtalker_path,
            "--driven_audio", audio_path,
            "--source_image", image_path,
            "--result_dir", output_dir,
            "--still",
            "--preprocess", "resize",
            "--size", "256"
        ]

    print("STEP 4: Starting SadTalker...", flush=True)
    print("COMMAND:", " ".join(command), flush=True)

    result = subprocess.run(command, cwd=sadtalker_dir)

    print("STEP 5: SadTalker finished with code:", result.returncode, flush=True)

    if result.returncode != 0:
        raise Exception("SadTalker failed.")

    latest_mp4 = None

    for root, _, files in os.walk(output_dir):
        for file in files:
            if file.lower().endswith(".mp4"):
                full_path = os.path.join(root, file)
                if latest_mp4 is None or os.path.getmtime(full_path) > os.path.getmtime(latest_mp4):
                    latest_mp4 = full_path

    if not latest_mp4:
        raise Exception("Video generation finished, but no MP4 file was found.")

    final_video_path = os.path.join(output_dir, "final.mp4")
    shutil.copy2(latest_mp4, final_video_path)

    relative_path = os.path.relpath(final_video_path, project_root).replace("\\", "/")
    return f"/{relative_path}"