"""
Script: Image Smart Resizes for social medias
Problem: Given an image, resize it to fit the requirements of various social media platforms while maintaining its aspect ratio and quality.
Solution: Use Python libraries such as Pillow to automate the resizing process, ensuring that the image meets the specific dimensions and quality standards for platforms like Instagram, Facebook, Twitter, etc.
Author: sonnm
"""

from pathlib import Path
from PIL import Image

TMP_DIR = Path("tmp")
TMP_DIR.mkdir(exist_ok=True)

def process_image_with_pillow():
    # create image with Pillow
    img = Image.new(mode="RGBA", size=[640, 640], color="#007BA7")
    img_path = TMP_DIR / "pillow_image.png"
    img.save(img_path)
    img.show()

def main():
    print("Image Smart Resizes for social medias")
    process_image_with_pillow()


if __name__ == "__main__":
    main()
