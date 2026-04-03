import os
import pyttsx3

def text_to_speech(text, output_path, voice_type="female"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    engine = pyttsx3.init()
    engine.setProperty("rate", 260)

    voices = engine.getProperty("voices")
    selected_voice = None

    if voice_type == "female":
        for voice in voices:
            name = voice.name.lower()
            if "female" in name or "zira" in name or "hazel" in name:
                selected_voice = voice.id
                break
    else:
        for voice in voices:
            name = voice.name.lower()
            if "male" in name or "david" in name or "mark" in name:
                selected_voice = voice.id
                break

    if selected_voice:
        engine.setProperty("voice", selected_voice)

    engine.save_to_file(text, output_path)
    engine.runAndWait()

    if not os.path.exists(output_path):
        raise Exception("Text-to-speech failed: audio file was not created.")