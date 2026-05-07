from moviepy.editor import VideoFileClip
import os


def extract_frames(movie, times, imgdir):
    if not os.path.exists(imgdir):
        os.makedirs(imgdir)

    clip = VideoFileClip(movie)
    try:
        for t in times:
            imgpath = os.path.join(imgdir, '{}.png'.format(int(t * clip.fps)))
            clip.save_frame(imgpath, t)
    finally:
        clip.close()


def extract_audio(movie, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    clip = VideoFileClip(movie)
    try:
        clip.audio.write_audiofile(output_path)
    finally:
        clip.close()


movie = './tmp/video1.mp4'
imgdir = './materials/frames'
clip = VideoFileClip(movie)
try:
    times = [i/clip.fps for i in range(int(clip.fps * clip.duration))]
    print(f'Number of frames: {len(times)}')
    print(f'Video length: {clip.duration:.2f}s')
    print(f'Audio length: {clip.audio.duration:.2f}s')
finally:
    clip.close()
extract_frames(movie, times, imgdir)
extract_audio(movie, './materials/audio/audio.mp3')
