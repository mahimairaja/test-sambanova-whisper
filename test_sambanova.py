import os

from dotenv import load_dotenv
from sambanova import SambaNova

load_dotenv()

client = SambaNova(
    base_url="https://api.sambanova.ai/v1",
    api_key=os.getenv("SAMBANOVA_API_KEY"),
)

audio_path = "sample.wav"
with open(audio_path, "rb") as audio_file:
    bin_audio = audio_file.read()

response = client.audio.transcriptions.create(
    model="Whisper-Large-v3",
    file=(audio_path, bin_audio),
)
print(str(response))
