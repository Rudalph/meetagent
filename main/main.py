# from lipsync import LipSync

# lip = LipSync(
#     model='wav2lip',
#     checkpoint_path='weights/wav2lip.pth',
#     nosmooth=True,
#     device='cpu',
#     cache_dir='cache',
#     img_size=96,
#     save_cache=True,
# )

# lip.sync(
#     'source/person.mp4',
#     'source/audio.wav',
#     'result.mp4',
# )



# import os
# from lipsync import LipSync

# # Ensure cache directory exists
# os.makedirs("cache", exist_ok=True)

# lip = LipSync(
#     model='wav2lip',
#     checkpoint_path='weights/wav2lip.pth',
#     nosmooth=True,
#     device='cpu',   # change to 'cpu' if you don’t have a GPU
#     cache_dir='cache',
#     img_size=96,
#     save_cache=True,
# )

# lip.sync(
#     r"C:\Users\hp\Documents\MeetAgent\main\source\person.mp4",
#     r"C:\Users\hp\Documents\MeetAgent\main\source\audio.wav",
#     r"C:\Users\hp\Documents\MeetAgent\main\result.mp4",
# )



from lipsync import LipSync
import os

os.makedirs("cache", exist_ok=True)
os.environ["PATH"] += os.pathsep + r"C:\ffmpeg\bin"  # Add FFmpeg to PATH

lip = LipSync(
    model='wav2lip',
    checkpoint_path=r'weights/wav2lip_gan.pth',
    nosmooth=True,
    device='cpu',   
    cache_dir='cache',
    img_size=96,
    save_cache=True,
)

lip.sync(
    r"C:\Users\hp\Documents\MeetAgent\main\source\person.jpg",
    r"C:\Users\hp\Documents\MeetAgent\main\source\audio.wav",
    r"C:\Users\hp\Documents\MeetAgent\main\result.mp4",
)
