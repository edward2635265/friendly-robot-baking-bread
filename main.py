import glob
import os

from PIL import Image


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = []
    for folder in (here, os.getcwd()):
        for pattern in ("*.webp", "*.png", "*.jpg", "*.jpeg"):
            candidates.extend(sorted(glob.glob(os.path.join(folder, pattern))))
    if not candidates:
        raise FileNotFoundError("entry image not found in repository")
    image = Image.open(candidates[0]).convert("RGB")
    side = min(image.size)
    left = (image.width - side) // 2
    top = (image.height - side) // 2
    image = image.crop((left, top, left + side, top + side))
    image = image.resize((1024, 1024), Image.LANCZOS)
    os.makedirs("/output", exist_ok=True)
    for colors in (256, 192, 128, 96, 64):
        quantized = image.quantize(colors=colors, method=Image.MEDIANCUT)
        quantized.save("/output/entry.png", format="PNG", optimize=True)
        if os.path.getsize("/output/entry.png") <= 1024 * 1024:
            break


if __name__ == "__main__":
    main()
