import subprocess
import sys

subprocess.check_call([sys.executable, "-m", "pip", "install", "easyocr"])

IMAGE_PATH = "100+ Best Anime 5K Mobile Wallpapers (Ultra HD Download Collection).png"

def run_easyocr(image_path):
    import easyocr

    reader = easyocr.Reader(['en'], gpu=False)
    results = reader.readtext(image_path)

    for (bbox, text, prob) in results:
        print(f"{text!r:30} prob={prob:.3f} bbox={bbox}")

if __name__ == "__main__":
    run_easyocr(IMAGE_PATH)        