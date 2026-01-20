#!/usr/bin/env python3
"""
Launch script for the RAG Interview Coach web interface
"""

import subprocess
import sys
import os

def main():
    """Launch the Streamlit web interface"""
    print("🚀 Launching RAG Interview Coach...")
    print("📱 Web interface will be available at: http://localhost:8501")
    print("❌ Press Ctrl+C to stop the server")
    print("-" * 50)

    try:
        # Launch Streamlit
        cmd = [sys.executable, "-m", "streamlit", "run", "app.py"]
        subprocess.run(cmd, cwd=os.getcwd())
    except KeyboardInterrupt:
        print("\n👋 Shutting down RAG Interview Coach...")
    except Exception as e:
        print(f"❌ Error launching application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()