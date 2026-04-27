"""
Script: Image Smart Resizes for social medias
Problem: Given an image, resize it to fit the requirements of various social media platforms while maintaining its aspect ratio and quality.
Solution: Use Python libraries such as Pillow to automate the resizing process, ensuring that the image meets the specific dimensions and quality standards for platforms like Instagram, Facebook, Twitter, etc.
Author: sonnm
"""
import pathlib
from pathlib import Path
from PIL import Image, ImageOps
from pillow_heif import register_heif_opener

TMP_DIR = Path("tmp")
TMP_DIR.mkdir(exist_ok=True)

def resize_image_with_pillow(image_path, output_path, target_size):
    register_heif_opener()
    img = Image.open(image_path)
    filename = pathlib.Path(image_path).stem
    img = ImageOps.exif_transpose(img)  # Handle EXIF orientation
    img.thumbnail(target_size, Image.Resampling.LANCZOS)
    img_resize_path = output_path / f"{filename}_resized.jpg"
    img.save(img_resize_path)

def process_image_with_pillow():
    # read image with Pillow
    example_img_path = Path(TMP_DIR / "Portrait_8.jpg")
    register_heif_opener()
    example_img = Image.open(example_img_path)
    example_img = ImageOps.exif_transpose(example_img)
    example_img.show()
    # create image with Pillow
    img = Image.new(mode="RGBA", size=[320, 320], color="#007BA7")
    img_path = TMP_DIR / "pillow_image.png"
    img.save(img_path)
    # img.show()
    print(f"format:{img.format}, size: {img.size}, mode: {img.mode}")
    print(dir(img))

def main():
    print("Image Smart Resizes for social medias")
    # process_image_with_pillow()
    resize_image_with_pillow(TMP_DIR / "iphone-horizontal.jpg", TMP_DIR, (640,640))


if __name__ == "__main__":
    main()
