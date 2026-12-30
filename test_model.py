
from enhancement.enhancer import NightImageEnhancer
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

INPUT_IMAGE = BASE_DIR / "static" / "uploads" / "night.webp"
OUTPUT_IMAGE = BASE_DIR / "static" / "results" / "enhanced.jpg"

enhancer = NightImageEnhancer()

enhancer.enhance(INPUT_IMAGE, OUTPUT_IMAGE)

print("Image enhancement completed!")
print("Saved at:", OUTPUT_IMAGE)
