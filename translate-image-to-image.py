from dotenv import load_dotenv
from google import genai
from google.genai import types
from scenedetect import open_video, SceneManager
from scenedetect.detectors import ContentDetector
from PIL import Image
import shutil
import io
import os
import glob

load_dotenv()

FRAMES_DIR = './materials/frames'
OUTPUT_DIR = './materials/translated_frames'
ORIGINAL_VIDEO = './tmp/video1.mp4'
MODEL = 'gemini-3.1-flash-image-preview'

PROMPT = (
    "This image contains text in Vietnamese. "
    "Translate all Vietnamese text to English and redraw the image with the translated text "
    "in place of the original Vietnamese text. "
    "Keep the visual layout, style, fonts, colors, and all other visual elements exactly the same. "
    "Only replace the text content."
)

client = genai.Client()


def detect_scenes() -> list[tuple[int, int]]:
    """Return list of (start_frame, end_frame) for each scene."""
    video = open_video(ORIGINAL_VIDEO)
    scene_manager = SceneManager()
    scene_manager.add_detector(ContentDetector())
    scene_manager.detect_scenes(video)
    scene_list = scene_manager.get_scene_list()
    return [(s.get_frames(), e.get_frames()) for s, e in scene_list]


def translate_image(image_path: str, output_path: str, original_size: tuple):
    image = Image.open(image_path)
    response = client.models.generate_content(
        model=MODEL,
        contents=[PROMPT, image],
        config=types.GenerateContentConfig(
            response_modalities=['TEXT', 'IMAGE'],
        ),
    )
    for part in response.candidates[0].content.parts:
        if part.text is not None:
            print(f'  [{os.path.basename(image_path)}] {part.text}')
        elif (img := part.inline_data) is not None:
            output_image = Image.open(io.BytesIO(img.data)).convert('RGB')
            if output_image.size != original_size:
                print(f'  Resizing {output_image.size} -> {original_size}')
                output_image = output_image.resize(
                    original_size, Image.LANCZOS)
            output_image.save(output_path)
            print(f'  Saved: {output_path}')
            return output_path
    return None


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Build index of available original frames: frame_number -> path
    frame_index = {}
    for p in glob.glob(os.path.join(FRAMES_DIR, '*.png')):
        try:
            n = int(os.path.splitext(os.path.basename(p))[0])
            frame_index[n] = p
        except ValueError:
            pass

    if not frame_index:
        print(f'No PNG frames found in {FRAMES_DIR}')
        return

    original_size = Image.open(next(iter(frame_index.values()))).size

    print('Detecting scenes...')
    scenes = detect_scenes()
    print(f'Found {len(scenes)} scenes')

    translated_count = 0
    reused_count = 0

    for scene_idx, (start, end) in enumerate(scenes):
        print(f'Scene {scene_idx + 1}: frames {start}-{end - 1}')

        # Find the first available frame in this scene to translate
        representative = None
        for f in range(start, end):
            if f in frame_index:
                representative = f
                break

        if representative is None:
            print(f'  No frames found for scene {scene_idx + 1}, skipping')
            continue

        rep_output = os.path.join(OUTPUT_DIR, f'{representative}.png')

        if not os.path.exists(rep_output):
            print(
                f'  Translating representative frame {representative}.png...')
            try:
                translate_image(
                    frame_index[representative], rep_output, original_size)
                translated_count += 1
            except Exception as e:
                print(f'  Error: {e}')
                continue
        else:
            print(
                f'  Representative frame {representative}.png already translated')
            translated_count += 1

        # Copy the translated frame to all other frames in this scene
        for f in range(start, end):
            if f == representative:
                continue
            if f not in frame_index:
                continue
            out = os.path.join(OUTPUT_DIR, f'{f}.png')
            if not os.path.exists(out):
                shutil.copy2(rep_output, out)
                reused_count += 1

    print(
        f'Done. Scenes translated: {translated_count}, Frames copied: {reused_count}')


if __name__ == '__main__':
    main()


if __name__ == '__main__':
    main()
