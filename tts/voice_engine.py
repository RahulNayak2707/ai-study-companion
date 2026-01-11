import edge_tts
import asyncio
import os

async def _generate(text, path):
    if not text or len(text.strip()) < 10:
        return False

    communicate = edge_tts.Communicate(
        text=text,
        voice="en-IN-NeerjaNeural",
        rate="+0%",
        volume="+0%"
    )

    await communicate.save(path)
    return True


def generate_audio(chunks):
    os.makedirs("storage/audio", exist_ok=True)
    audio_files = []

    for i, chunk in enumerate(chunks):
        path = f"storage/audio/part_{i}.wav"
        try:
            success = asyncio.run(_generate(chunk, path))
            if success:
                audio_files.append(path)
        except Exception as e:
            print(f"Skipped chunk {i}: {e}")

    return audio_files
