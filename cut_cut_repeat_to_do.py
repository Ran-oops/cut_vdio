from moviepy.editor import VideoFileClip
import os
import wave
from vosk import Model, KaldiRecognizer
import json

# Step 1: Extract audio from video
video_path = "final_Can_with_subs.mp4"
audio_path = "audio.wav"

video = VideoFileClip(video_path)
video.audio.write_audiofile(audio_path)

# Step 2: Transcribe audio to text using Vosk
model = Model(r"C:\Users\sunya\Downloads\vosk-model-small-en-us-0.15\vosk-model-small-en-us-0.15")
wf = wave.open(audio_path, "rb")
recognizer = KaldiRecognizer(model, wf.getframerate())

timestamps = []
text = ""

while True:
    data = wf.readframes(2000)  # Reduced chunk size for better detection
    if len(data) == 0:
        break
    if recognizer.AcceptWaveform(data):
        result = recognizer.Result()
        result_dict = json.loads(result)
        for word in result_dict.get("result", []):
            print(word)  # Print each word to see what's being detected
            if word["word"].lower() == "can":
                start_time = word["start"]
                end_time = word["end"]
                timestamps.append((start_time, end_time))
            text += word["word"] + " "

print(timestamps)

# Clean up audio file
# os.remove(audio_path)
