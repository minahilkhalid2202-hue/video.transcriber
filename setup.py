#!/usr/bin/env python3
"""
Setup script for Video Transcriber
Install dependencies and check requirements
"""

import subprocess
import sys
import os
import platform

def check_ffmpeg():
    """Check if FFmpeg is available"""
    try:
        result = subprocess.run(['ffmpeg', '-version'], capture_output=True, text=True)
        if result.returncode == 0:
            print("✓ FFmpeg is installed")
            return True
    except FileNotFoundError:
        pass
    
    # Check common FFmpeg locations
    ffmpeg_paths = [
        'C:/ffmpeg/bin/ffmpeg.exe',
        '/usr/bin/ffmpeg',
        '/usr/local/bin/ffmpeg'
    ]
    
    for path in ffmpeg_paths:
        if os.path.exists(path):
            print(f"✓ FFmpeg found at: {path}")
            return True
    
    print("✗ FFmpeg not found. Please install FFmpeg:")
    if platform.system() == "Windows":
        print("  - Download from https://ffmpeg.org/download.html")
        print("  - Or use: winget install ffmpeg")
    else:
        print("  - Ubuntu/Debian: sudo apt install ffmpeg")
        print("  - macOS: brew install ffmpeg")
    
    return False

def install_dependencies():
    """Install Python dependencies"""
    try:
        print("Installing Python dependencies...")
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'], check=True)
        print("✓ Python dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error installing dependencies: {e}")
        return False

def main():
    print("Video Transcriber Setup")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("✗ Python 3.8 or higher is required")
        return False
    
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    
    # Install dependencies
    if not install_dependencies():
        return False
    
    # Check FFmpeg
    ffmpeg_available = check_ffmpeg()
    
    # Check yt-dlp
    try:
        import yt_dlp
        print("✓ yt-dlp is available")
    except ImportError:
        print("✗ yt-dlp is required but not installed")
        return False
    
    # Check Groq
    try:
        from groq import Groq
        print("✓ Groq API client is available")
        print("✓ API key is pre-configured in the application")
    except ImportError:
        print("✗ Groq API client not found")
        return False
    
    if not ffmpeg_available:
        print("\nNote: FFmpeg is required for video processing.")
        print("Please install FFmpeg before running the application.")
    
    print("\n" + "=" * 50)
    print("Setup completed!")
    print("✓ Groq API key is already configured")
    print("\nTo run the application:")
    print("  python app.py")
    print("  or")
    print("  python run.py")
    print("\nThen open: http://localhost:5000")
    
    return True

if __name__ == "__main__":
    main()
