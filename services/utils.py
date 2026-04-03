import base64

def save_base64_image(data, path):
    header, encoded = data.split(",", 1)
    with open(path, "wb") as f:
        f.write(base64.b64decode(encoded))