import whisper
model = whisper.load_model("large-v2")
result = model.transcribe("test.wav")

print(result["text"])
print(result["language"])