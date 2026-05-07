from moviepy.editor import AudioFileClip, ImageSequenceClip
from PIL import Image
import numpy as np
import subprocess
import json
import os
import glob

FRAMES_DIR = './materials/frames'
TRANSLATED_DIR = './materials/translated_frames'
AUDIO_PATH = './materials/audio/audio.mp3'
OUTPUT_PATH = './materials/output.mp4'
ORIGINAL_VIDEO = './tmp/video1.mp4'


def get_fps_and_size():
    result = subprocess.run(
        ['ffprobe', '-v', 'quiet', '-print_format', 'json',
         '-select_streams', 'v:0', '-show_streams', ORIGINAL_VIDEO],
        capture_output=True, text=True
    )
    stream = json.loads(result.stdout)['streams'][0]
    num, den = map(int, stream['avg_frame_rate'].split('/'))
    fps = num / den
    w, h = stream['width'], stream['height']
    print(
        f'avg_frame_rate: {stream["avg_frame_rate"]} = {fps:.4f} fps, size: {w}x{h}')
    return fps, (w, h)


def build_frame_index(directory: str) -> dict[int, str]:
    index = {}
    for p in glob.glob(os.path.join(directory, '*.png')):
        try:
            n = int(os.path.splitext(os.path.basename(p))[0])
            index[n] = p
        except ValueError:
            pass
    return index


def main():
    original_index = build_frame_index(FRAMES_DIR)
    translated_index = build_frame_index(TRANSLATED_DIR)

    if not original_index:
        print(f'No PNG frames found in {FRAMES_DIR}')
        return

    fps, (w, h) = get_fps_and_size()

    frame_numbers = sorted(original_index.keys())
    frame_paths = []
    missing = 0
    for n in frame_numbers:
        if n in translated_index:
            frame_paths.append(translated_index[n])
        else:
            frame_paths.append(original_index[n])
            missing += 1

    print(
        f'Found {len(frame_paths)} frames ({len(translated_index)} translated, {missing} using original)')

    frames = []
    for path in frame_paths:
        img = Image.open(path).convert('RGB')
        if img.size != (w, h):
            img = img.resize((w, h), Image.LANCZOS)
        frames.append(np.array(img))

    video = ImageSequenceClip(frames, fps=fps)

    if os.path.exists(AUDIO_PATH):
        audio = AudioFileClip(AUDIO_PATH)
        video = video.set_audio(audio)
        print(f'Audio attached from {AUDIO_PATH}')

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    video.write_videofile(OUTPUT_PATH, codec='libx264', audio_codec='aac')
    print(f'Saved: {OUTPUT_PATH}')


if __name__ == '__main__':
    main()
