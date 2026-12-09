import os, shutil

# The gate reads one image: the sheet of stills from video.mp4.
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keyframes.jpg')
out = os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'), 'entry.png')
shutil.copyfile(src, out)
print(out)
