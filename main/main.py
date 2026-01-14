# # from lipsync import LipSync

# # lip = LipSync(
# #     model='wav2lip',
# #     checkpoint_path='weights/wav2lip.pth',
# #     nosmooth=True,
# #     device='cpu',
# #     cache_dir='cache',
# #     img_size=96,
# #     save_cache=True,
# # )

# # lip.sync(
# #     'source/person.mp4',
# #     'source/audio.wav',
# #     'result.mp4',
# # )



# # import os
# # from lipsync import LipSync

# # # Ensure cache directory exists
# # os.makedirs("cache", exist_ok=True)

# # lip = LipSync(
# #     model='wav2lip',
# #     checkpoint_path='weights/wav2lip.pth',
# #     nosmooth=True,
# #     device='cpu',   # change to 'cpu' if you don’t have a GPU
# #     cache_dir='cache',
# #     img_size=96,
# #     save_cache=True,
# # )

# # lip.sync(
# #     r"C:\Users\hp\Documents\MeetAgent\main\source\person.mp4",
# #     r"C:\Users\hp\Documents\MeetAgent\main\source\audio.wav",
# #     r"C:\Users\hp\Documents\MeetAgent\main\result.mp4",
# # )



# from lipsync import LipSync
# import os

# os.makedirs("cache", exist_ok=True)
# os.environ["PATH"] += os.pathsep + r"C:\ffmpeg\bin"  # Add FFmpeg to PATH

# lip = LipSync(
#     model='wav2lip',
#     checkpoint_path=r'weights/wav2lip_gan.pth',
#     nosmooth=True,
#     device='cpu',   
#     cache_dir='cache',
#     img_size=96,
#     save_cache=True,
# )

# lip.sync(
#     r"C:\Users\hp\Documents\MeetAgent\main\source\person.jpg",
#     r"C:\Users\hp\Documents\MeetAgent\main\source\audio.wav",
#     r"C:\Users\hp\Documents\MeetAgent\main\result.mp4",
# )









# backend/app.py
# main.py
from fastapi import FastAPI, Query
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from lipsync import LipSync
from gtts import gTTS
import os

app = FastAPI()

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# FFmpeg & cache
os.makedirs("cache", exist_ok=True)
os.environ["PATH"] += os.pathsep + r"C:\ffmpeg\bin"

lip = LipSync(
    model='wav2lip',
    checkpoint_path=r'weights/wav2lip_gan.pth',
    nosmooth=True,
    device='cpu',
    cache_dir='cache',
    img_size=96,
    save_cache=True,
)

AVATAR_IMAGE = r'C:\Users\hp\Documents\MeetAgent\main\source\person.jpg'
OUTPUT_VIDEO = r'C:\Users\hp\Documents\MeetAgent\main\result.mp4'
AUDIO_FILE = r'C:\Users\hp\Documents\MeetAgent\main\source\audio.wav'


@app.post("/speak/")
async def speak(text: str = Query(...)):
    # Generate TTS
    tts = gTTS(text=text, lang='en')
    tts.save(AUDIO_FILE)

    # Lip-sync avatar
    lip.sync(AVATAR_IMAGE, AUDIO_FILE, OUTPUT_VIDEO)

    return FileResponse(OUTPUT_VIDEO, media_type="video/mp4")
