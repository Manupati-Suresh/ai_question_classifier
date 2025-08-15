# 🚀 GitHub Setup Guide

Complete guide for pushing your AI Question Classifier to GitHub and setting up the repository.

## 📋 Pre-Push Checklist

Before pushing to GitHub, ensure you have:

- ✅ All code files are complete and tested
- ✅ Environment variables are properly configured
- ✅ Documentation is up to date
- ✅ .gitignore file excludes sensitive data
- ✅ License file is included
- ✅ README.md is comprehensive

## 🔧 Step-by-Step GitHub Setup

### 1. Initialize Git Repository (if not already done)
```bash
# Navigate to your project directory
cd question-classifier

# Initialize git repository
git init

# Add all files to staging
git add .

# Create initial commit
git commit -m "Initial commit: AI Question Classifier with Streamlit web app"
```

### 2. Create GitHub Repository
1. Go to [GitHub.com](https://github.com)
2. Click the "+" icon in the top right
3. Select "New repository"
4. Fill in repository details:
   - **Repository name**: `question-classifier` or `ai-question-classifier`
   - **Description**: "Intelligent question classification system with AI-powered responses and web interface"
   - **Visibility**: Public (recommended) or Private
   - **Initialize**: Don't initialize with README (you already have one)

### 3. Connect Local Repository to GitHub
```bash
# Add GitHub remote (replace with your username and repo name)
git remote add origin https://github.com/YOUR_USERNAME/question-classifier.git

# Verify remote was added
git remote -v

# Push to GitHub
git branch -M main
git push -u origin main
```

### 4. Set Up Repository Settings

#### Enable GitHub Pages (for documentation)
1. Go to repository Settings
2. Scroll to "Pages" section
3. Select source: "Deploy from a branch"
4. Choose branch: `main` and folder: `/docs` (if you have docs)

#### Add Repository Topics
Add these topics to help others find your project:
- `ai`
- `machine-learning`
- `question-classification`
- `streamlit`
- `mistral-ai`
- `openai`
- `nlp`
- `python`
- `web-app`

#### Configure Branch Protection (Optional)
1. Go to Settings > Branches
2. Add rule for `main` branch
3. Enable "Require pull request reviews"
4. Enable "Require status checks"

## 🔒 Security Setup

### 1. Add Secrets for GitHub Actions
If you plan to use CI/CD:
1. Go to Settings > Secrets and variables > Actions
2. Add repository secrets:
   - `MISTRAL_API_KEY`: Your Mistral API key
   - `OPENAI_API_KEY`: Your OpenAI API key

### 2. Review .gitignore
Ensure your `.gitignore` includes:
```gitignore
# Environment variables
.env
.env.local
.env.production

# API keys and secrets
*.key
secrets/

# Python cache
__pycache__/
*.pyc
*.pyo

# Virtual environments
venv/
env/
ENV/

# IDE files
.vscode/
.idea/
*.swp
*.swo

# OS files
.DS_Store
Thumbs.db

# Logs
*.log
logs/

# Database
*.db
*.sqlite

# Temporary files
tmp/
temp/
```

## 📝 Repository Structure

Your final repository should look like this:
```
question-classifier/
├── .github/
│   ├── workflows/          # GitHub Actions (optional)
│   └── ISSUE_TEMPLATE/     # Issue templates
├── .streamlit/
│   └── config.toml         # Streamlit configuration
├── docs/                   # Documentation (optional)
├── tests/                  # Test files
├── streamlit_app.py        # Main web application
├── enhanced_classifier.py  # Enhanced classifier
├── question_classifier.py  # Basic classifier
├── api_example.py          # API server
├── requirements.txt        # Dependencies
├── .env.example           # Environment template
├── .gitignore             # Git ignore rules
├── LICENSE                # MIT License
├── README.md              # Project overview
├── CONTRIBUTING.md        # Contribution guidelines
├── CHANGELOG.md           # Version history
├── Dockerfile             # Docker configuration
├── docker-compose.yml     # Docker Compose
└── setup.py              # Package setup
```

## 🚀 GitHub Actions (Optional)

Create `.github/workflows/ci.yml` for automated testing:

```yaml
name: CI

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.7, 3.8, 3.9, '3.10', '3.11']

    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v3
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        pip install pytest
    
    - name: Run tests
      run: |
        python test_classifier.py
        python test_streamlit_app.py
    
    - name: Test Streamlit app
      run: |
        streamlit run streamlit_app.py --server.headless true &
        sleep 10
        curl -f http://localhost:8501 || exit 1
```

## 📊 Repository Badges

Add these badges to your README.md:
```markdown
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/yourusername/question-classifier.svg)](https://github.com/yourusername/question-classifier/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/yourusername/question-classifier.svg)](https://github.com/yourusername/question-classifier/network)
[![GitHub issues](https://img.shields.io/github/issues/yourusername/question-classifier.svg)](https://github.com/yourusername/question-classifier/issues)
```

## 🌟 Post-Push Tasks

After successfully pushing to GitHub:

### 1. Create Release
1. Go to Releases section
2. Click "Create a new release"
3. Tag version: `v1.0.0`
4. Release title: "AI Question Classifier v1.0.0"
5. Add release notes from CHANGELOG.md

### 2. Set Up Project Board (Optional)
1. Go to Projects tab
2. Create new project
3. Add columns: To Do, In Progress, Done
4. Link issues to project

### 3. Enable Discussions
1. Go to Settings
2. Scroll to Features section
3. Enable Discussions
4. Set up discussion categories

### 4. Add Social Preview
1. Go to Settings
2. Scroll to Social preview
3. Upload a preview image (1280x640px)

## 📱 Streamlit Cloud Deployment

Deploy your app to Streamlit Cloud:

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click "New app"
3. Connect your GitHub repository
4. Configure:
   - **Repository**: `yourusername/question-classifier`
   - **Branch**: `main`
   - **Main file path**: `streamlit_app.py`
5. Add secrets:
   - `MISTRAL_API_KEY`
   - `OPENAI_API_KEY`
6. Deploy!

Your app will be available at: `https://yourusername-question-classifier-streamlit-app-xyz123.streamlit.app`

## 🔧 Maintenance Commands

Regular maintenance commands:
```bash
# Update dependencies
pip install --upgrade -r requirements.txt

# Run tests before pushing
python test_classifier.py
python test_streamlit_app.py

# Check code style
black .
flake8 .

# Update documentation
# Edit README.md, CHANGELOG.md as needed

# Create new release
git tag v1.0.1
git push origin v1.0.1
```

## 🎉 Success!

Once everything is set up, your repository will have:
- ✅ Professional README with badges
- ✅ Comprehensive documentation
- ✅ Automated testing (if using GitHub Actions)
- ✅ Easy deployment options
- ✅ Community-friendly setup
- ✅ Professional project structure

## 📞 Need Help?

If you encounter issues:
1. Check GitHub's documentation
2. Review error messages carefully
3. Ensure all files are committed
4. Verify remote URL is correct
5. Check internet connection and GitHub status

## 🚀 Quick Commands Summary

```bash
# Initial setup
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/USERNAME/REPO.git
git branch -M main
git push -u origin main

# Regular updates
git add .
git commit -m "Update: description of changes"
git push

# Create release
git tag v1.0.0
git push origin v1.0.0
```

Your AI Question Classifier is now ready for the world! 🌍