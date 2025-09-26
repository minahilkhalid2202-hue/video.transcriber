#!/usr/bin/env python3
"""
Run script for Video Transcriber
This script starts the Flask application with proper error handling
"""

import sys
import os
import subprocess
import platform

def check_dependencies():
    """Check if all required dependencies are installed"""
    print("Checking dependencies...")
    
    required_modules = ['flask', 'groq', 'yt_dlp']
    missing_modules = []
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"✓ {module}")
        except ImportError:
            print(f"✗ {module} - Not found")
            missing_modules.append(module)
    
    if missing_modules:
        print("\nMissing dependencies found. Please run:")
        print("pip install -r requirements.txt")
        return False
    
    return True

def check_ffmpeg():
    """Quick FFmpeg check"""
    try:
        result = subprocess.run(['ffmpeg', '-version'], capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            print("✓ FFmpeg is available")
            return True
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass
    
    print("⚠ FFmpeg not found in PATH")
    print("The application will try to find FFmpeg in common locations.")
    return True

def main():
    """Start the application"""
    print("=" * 50)
    print("Video Transcriber")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Check FFmpeg
    check_ffmpeg()
    
    print("\nStarting application...")
    print("Open your browser and go to: http://localhost:5000")
    print("\nPress Ctrl+C to stop the server")
    
    try:
        # Import and run the Flask app
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except ImportError as e:
        print(f"Error: {e}")
        print("Make sure app.py exists in the current directory")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nShutting down server...")
        sys.exit(0)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

