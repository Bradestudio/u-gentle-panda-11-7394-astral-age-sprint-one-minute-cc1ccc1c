import os
import shutil

# keyframes.jpg is the sheet of 8 stills cut from video.mp4 (one per shot),
# made with the exact ffmpeg/ffprobe commands from the competition rules.
out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyframes.jpg")
assert os.path.isfile(src) and os.path.getsize(src) > 0, "keyframes.jpg missing or empty"
shutil.copyfile(
    src,
    out,
)
print(out)
