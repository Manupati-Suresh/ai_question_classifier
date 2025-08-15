#!/usr/bin/env python3
"""
Simple launcher for the Streamlit app
"""

import subprocess
import sys
import os

def main():
    """Launch the Streamlit app."""
    print("🚀 Starting AI Question Classifier Web App")
    print("=" * 45)
    
    # Check if streamlit is installed
    try:
        import streamlit
        print("✅ Streamlit is installed")
    except ImportError:
        print("❌ Streamlit not found. Installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "streamlit"])
    
    # Check for .env file
    if os.path.exists('.env'):
        print("✅ Environment file found")
    else:
        print("⚠️  No .env file found. Using rule-based classification.")
    
    print("\n🌐 Starting web server...")
    print("📱 The app will open in your browser automatically")
    print("🔗 Manual URL: http://localhost:8501")
    print("\n💡 Tip: Press Ctrl+C to stop the server")
    print("-" * 45)
    
    # Launch Streamlit
    subprocess.run([
        "streamlit", "run", "streamlit_app.py",
        "--server.port", "8501",
        "--server.address", "localhost"
    ])

if __name__ == "__main__":
    main()