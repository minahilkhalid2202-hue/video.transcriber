import os
import tempfile
import json
from groq import Groq

def transcribe_audio(audio_file_path):
    """
    Transcribe audio file using Groq API
    """
    try:
        # Initialize the Groq client
        groq = Groq(api_key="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")
        
        # Transcribe the audio file
        with open(audio_file_path, "rb") as audio_file:
            transcription = groq.audio.transcriptions.create(
                file=audio_file,
                model="whisper-large-v3-turbo",
                response_format="verbose_json",
                timestamp_granularities=["word", "segment"],
                language="en",
                temperature=0.0
            )
        
        return transcription
        
    except Exception as e:
        raise Exception(f"Error transcribing audio: {str(e)}")

if __name__ == "__main__":
    # For testing
    if os.path.exists("audio.mp3"):
        result = transcribe_audio("audio.mp3")
        print(json.dumps(result, indent=2))