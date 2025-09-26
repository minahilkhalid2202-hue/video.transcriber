# Video Transcriber Configuration Example
# Copy this file to config.py and update with your settings

# Groq API Configuration
GROQ_API_KEY = "your_groq_api_key_here"

# File upload settings
MAX_CONTENT_LENGTH = 100 * 1024 * 1024  # 100MB

# FFmpeg settings (optional, will auto-detect)
FFMPEG_PATHS = [
    'C:/ffmpeg/bin/ffmpeg.exe',  # Windows custom path
    'ffmpeg',  # System PATH
    '/usr/bin/ffmpeg',  # Linux
    '/usr/local/bin/ffmpeg'  # macOS
]

# Transcription settings
DEFAULT_TRANSCRIPTION_MODEL = "whisper-large-v3-turbo"
DEFAULT_LANGUAGE = "en"
DEFAULT_TEMPERATURE = 0.0
DEFAULT_SAMPLE_RATE = 16000  # 16kHz for speech

# Question answering settings
GROQ_MODEL_FOR_QA = "llama3-8b-8192"
QA_TEMPERATURE = 0.1

