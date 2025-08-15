#!/usr/bin/env python3
"""
Deployment script for the AI Question Classifier Streamlit app
"""

import os
import sys
import subprocess
import argparse
from pathlib import Path

def check_requirements():
    """Check if required dependencies are installed."""
    print("🔍 Checking requirements...")
    
    try:
        import streamlit
        import plotly
        import pandas
        print("✅ All required packages are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing package: {e}")
        print("Installing requirements...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        return True

def setup_environment():
    """Setup environment variables."""
    print("🔧 Setting up environment...")
    
    env_file = Path(".env")
    if not env_file.exists():
        print("Creating .env file from template...")
        subprocess.run(["cp", ".env.example", ".env"])
        print("⚠️  Please edit .env file with your API keys")
        return False
    
    print("✅ Environment file exists")
    return True

def run_local():
    """Run the app locally."""
    print("🚀 Starting Streamlit app locally...")
    
    if not check_requirements():
        return False
    
    if not setup_environment():
        print("Please configure your .env file and run again")
        return False
    
    # Run streamlit
    subprocess.run([
        "streamlit", "run", "streamlit_app.py",
        "--server.port", "8501",
        "--server.address", "localhost"
    ])
    
    return True

def run_docker():
    """Run the app using Docker."""
    print("🐳 Starting with Docker...")
    
    if not Path("Dockerfile").exists():
        print("❌ Dockerfile not found")
        return False
    
    # Build and run with docker-compose
    subprocess.run(["docker-compose", "up", "--build"])
    return True

def deploy_streamlit_cloud():
    """Instructions for Streamlit Cloud deployment."""
    print("☁️  Streamlit Cloud Deployment Instructions:")
    print("""
    1. Push your code to GitHub
    2. Go to https://share.streamlit.io
    3. Connect your GitHub repository
    4. Add secrets in the Streamlit Cloud dashboard:
       - MISTRAL_API_KEY: your_mistral_key
       - OPENAI_API_KEY: your_openai_key
    5. Deploy!
    
    Your app will be available at: https://your-app-name.streamlit.app
    """)

def deploy_heroku():
    """Instructions for Heroku deployment."""
    print("🚀 Heroku Deployment Instructions:")
    print("""
    1. Install Heroku CLI
    2. Create Procfile:
       echo "web: streamlit run streamlit_app.py --server.port=$PORT --server.address=0.0.0.0" > Procfile
    3. Create heroku app:
       heroku create your-app-name
    4. Set environment variables:
       heroku config:set MISTRAL_API_KEY=your_key
       heroku config:set OPENAI_API_KEY=your_key
    5. Deploy:
       git push heroku main
    """)

def main():
    parser = argparse.ArgumentParser(description="Deploy AI Question Classifier")
    parser.add_argument(
        "mode",
        choices=["local", "docker", "streamlit-cloud", "heroku"],
        help="Deployment mode"
    )
    
    args = parser.parse_args()
    
    print("🤖 AI Question Classifier Deployment")
    print("=" * 40)
    
    if args.mode == "local":
        run_local()
    elif args.mode == "docker":
        run_docker()
    elif args.mode == "streamlit-cloud":
        deploy_streamlit_cloud()
    elif args.mode == "heroku":
        deploy_heroku()

if __name__ == "__main__":
    main()