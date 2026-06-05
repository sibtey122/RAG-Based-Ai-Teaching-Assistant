import whisper
import json
import os

model = whisper.load_model("large-v2")
audios = os.listdir("audios")
"""for audio in audios:
    print(audio)
    number = audio.split("_")[0]

    title = os.path.splitext("_".join(audio.split("_")[1:]))[0]
   # title = audio.split("_")[1][:-4]  # Remove .mp3 extension
    print(number, title)



result = model.transcribe(audio= f"audios/{audio}",
                         task="translate",
                          word_timestamps=False)

chunks = []
for segment in result["segments"]:
    chunks.append({ "number": number, "title": title, "start" : segment["start"], "end": segment["end"], "text": segment["text"]})
    chunks_with_metadata = { "chunks": chunks, "text": result["text"] }
    print(chunks)
    with open(f"jsons/{audio}.json" , "w") as f:
        json.dump(chunks_with_metadata, f)"""
for audio in audios:
    if not audio.endswith(".mp3"):
        continue

    number = audio.split("_")[0]
    title = os.path.splitext("_".join(audio.split("_")[1:]))[0]

    result = model.transcribe(
        audio=f"audios/{audio}",
        language="hi",
        task="translate"
    )

    chunks = []
    for segment in result["segments"]:
        chunks.append({
            "number": number,
            "title": title,
            "start": segment["start"],
            "end": segment["end"],
            "text": segment["text"]
        })

    with open(f"jsons/{os.path.splitext(audio)[0]}.json", "w", encoding="utf-8") as f:
        json.dump({"chunks": chunks, "text": result["text"]}, f, ensure_ascii=False, indent=4)
