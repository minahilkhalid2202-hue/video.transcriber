from flask import Flask, render_template, request, jsonify
import os
import subprocess
import tempfile
import urllib.parse
from werkzeug.utils import secure_filename
import json
from script import transcribe_audio
import threading
import time
from groq import Groq

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max file size

# Initialize Groq client for Q&A
groq = Groq(api_key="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")

# Store transcription results and allow Q&A
transcription_results = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process_video', methods=['POST'])
def process_video():
    try:
        data = request.get_json()
        video_url = data.get('video_url')
        
        if not video_url:
            return jsonify({'error': 'No video URL provided'}), 400
        
        # Validate YouTube URL
        if 'youtube.com' not in video_url and 'youtu.be' not in video_url:
            return jsonify({'error': 'Please provide a valid YouTube URL'}), 400
        
        # Create temporary directory for processing
        with tempfile.TemporaryDirectory() as temp_dir:
            # Download video using yt-dlp
            video_path = os.path.join(temp_dir, 'video.%(ext)s')
            yt_dlp_cmd = [
                'yt-dlp',
                '-o', video_path,
                '--format', 'best[height<=720]',  # Limit to 720p to reduce file size
                '--extract-flat', 'false',
                video_url
            ]
            
            try:
                result = subprocess.run(yt_dlp_cmd, capture_output=True, text=True, cwd=temp_dir)
                if result.returncode != 0:
                    return jsonify({'error': f'Error downloading video: {result.stderr}'}), 400
                
                # Find the downloaded file
                downloaded_files = [f for f in os.listdir(temp_dir) if f.startswith('video.')]
                if not downloaded_files:
                    return jsonify({'error': 'No video file downloaded'}), 400
                
                video_file = os.path.join(temp_dir, downloaded_files[0])
                
                # Convert to audio using FFmpeg
                audio_path = os.path.join(temp_dir, 'audio.mp3')
                
                # Try different FFmpeg locations
                ffmpeg_paths = [
                    'C:/ffmpeg/bin/ffmpeg.exe',  # Custom FFmpeg installation
                    'ffmpeg',  # If ffmpeg is in PATH
                    '/usr/bin/ffmpeg',  # Linux path
                    '/usr/local/bin/ffmpeg'  # macOS path
                ]
                
                ffmpeg_cmd = None
                for path in ffmpeg_paths:
                    # Test if the command actually works
                    try:
                        test_result = subprocess.run([path, '-version'], capture_output=True, text=True, timeout=5)
                        if test_result.returncode == 0:
                            ffmpeg_cmd = path
                            break
                    except (subprocess.TimeoutExpired, FileNotFoundError):
                        continue
                
                if not ffmpeg_cmd:
                    return jsonify({'error': 'FFmpeg not found. Please install FFmpeg and ensure it is accessible. You can download it from https://ffmpeg.org/download.html'}), 400
                
                ffmpeg_cmd = [
                    ffmpeg_cmd,
                    '-i', video_file,
                    '-acodec', 'mp3',
                    '-ab', '128k',
                    '-ar', '16000',  # 16kHz sample rate recommended for speech
                    '-y',  # Overwrite output file
                    audio_path
                ]
                
                ffmpeg_result = subprocess.run(ffmpeg_cmd, capture_output=True, text=True)
                if ffmpeg_result.returncode != 0:
                    return jsonify({'error': f'Error converting to audio: {ffmpeg_result.stderr}'}), 400
                
                # Transcribe the audio
                transcription = transcribe_audio(audio_path)
                
                # Generate a unique ID for this transcription session
                session_id = str(int(time.time()))
                
                # Store transcription result for Q&A
                transcription_results[session_id] = {
                    'transcription_text': transcription.text if hasattr(transcription, 'text') else str(transcription),
                    'full_transcription': transcription,
                    'timestamp': time.time()
                }
                
                return jsonify({
                    'success': True,
                    'transcription': transcription.text if hasattr(transcription, 'text') else str(transcription),
                    'session_id': session_id,
                    'full_transcription': str(transcription) if hasattr(transcription, 'text') else str(transcription)
                })
                
            except subprocess.CalledProcessError as e:
                return jsonify({'error': f'Subprocess error: {str(e)}'}), 400
            except Exception as e:
                return jsonify({'error': f'Processing error: {str(e)}'}), 400
                
    except Exception as e:
        return jsonify({'error': f'Unexpected error: {str(e)}'}), 500

@app.route('/ask_question', methods=['POST'])
def ask_question():
    try:
        data = request.get_json()
        question = data.get('question')
        session_id = data.get('session_id')
        
        if not question or not session_id:
            return jsonify({'error': 'Question and session ID required'}), 400
        
        if session_id not in transcription_results:
            return jsonify({'error': 'Invalid session ID'}), 400
        
        transcription_text = transcription_results[session_id]['transcription_text']
        
        # Create prompt for Groq API
        prompt = f"""Based on the following transcription text, please answer the question: "{question}"

Transcription text:
{transcription_text}

Please provide a helpful and accurate answer based on the transcription content."""
        
        # Get response from Groq
        response = groq.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are a helpful assistant that answers questions based on provided transcription text."},
                {"role": "user", "content": prompt}
            ],
            model="llama3-8b-8192",
            temperature=0.1
        )
        
        answer = response.choices[0].message.content
        
        return jsonify({
            'success': True,
            'answer': answer,
            'question': question
        })
        
    except Exception as e:
        return jsonify({'error': f'Error processing question: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
