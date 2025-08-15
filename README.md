# 🤖 AI Question Classifier

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/yourusername/question-classifier.svg)](https://github.com/yourusername/question-classifier/stargazers)

An intelligent system that automatically classifies questions as `factual`, `opinion`, or `math` and provides appropriate AI-powered responses. Features a comprehensive web interface, multiple AI provider support, and robust batch processing capabilities.

## Features

- **Basic Classification**: Rule-based classification using keyword matching
- **Math Expression Evaluation**: Solves simple mathematical expressions
- **Multi-LLM Support**: Enhanced classification and responses using OpenAI or Mistral AI APIs
- **API Server**: REST API endpoints for integration
- **Interactive CLI**: Command-line interface for testing
- **Auto Provider Detection**: Automatically selects available LLM provider

## Installation

```bash
git clone <repository-url>
cd question-classifier
pip install -r requirements.txt
```

## Usage

### 🌐 Web App (Recommended)
```bash
# Launch the comprehensive Streamlit web app
streamlit run streamlit_app.py

# Or use the simple launcher
python run_app.py
```

### 💻 Command Line Versions
```bash
# Basic version
python question_classifier.py

# Enhanced version with LLM support
python enhanced_classifier.py

# Mistral-specific example
python mistral_example.py
```

### 🚀 API Server
```bash
python enhanced_classifier.py
# Type 'api' when prompted to start the server

# Or standalone API
python api_example.py
```

### 📦 Batch Processing
```bash
# Use the web app's batch processing feature
# Or run examples
python examples.py
```

## API Endpoints

- `POST /classify` - Classify a question
  ```json
  {
    "question": "What is the capital of France?"
  }
  ```

- `GET /health` - Health check

## Examples

### Factual Questions
- "What is the capital of France?"
- "How does photosynthesis work?"
- "When was Python created?"

### Opinion Questions  
- "What's the best programming language?"
- "Do you think AI will replace developers?"
- "Which framework should I use?"

### Math Questions
- "What is 15 + 27?"
- "Calculate 2^8"
- "Solve 100 / 4"

## LLM Integration

The enhanced version supports multiple LLM providers:
- **Mistral AI**: mistral-small/medium/large models for fast, efficient classification
- **OpenAI API**: GPT-3.5/GPT-4 for comprehensive responses
- **Auto Detection**: Automatically uses available provider (Mistral preferred)
- **Custom Endpoints**: Any OpenAI-compatible API
- **Fallback**: Uses rule-based classification if API fails

## Configuration

Environment variables:
- `MISTRAL_API_KEY`: Your Mistral AI API key
- `MISTRAL_BASE_URL`: Custom Mistral endpoint (optional)
- `OPENAI_API_KEY`: Your OpenAI API key  
- `OPENAI_BASE_URL`: Custom OpenAI endpoint (optional)

### Getting API Keys:
- **Mistral AI**: Sign up at [console.mistral.ai](https://console.mistral.ai)
- **OpenAI**: Sign up at [platform.openai.com](https://platform.openai.com)

## 📸 Screenshots

### Web Interface
![Main Interface](https://via.placeholder.com/800x400/667eea/ffffff?text=AI+Question+Classifier+Web+App)

### Analytics Dashboard
![Analytics](https://via.placeholder.com/800x400/764ba2/ffffff?text=Analytics+Dashboard)

### Batch Processing
![Batch Processing](https://via.placeholder.com/800x400/28a745/ffffff?text=Batch+Processing)

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 Changelog

See [CHANGELOG.md](CHANGELOG.md) for a list of changes and version history.

## 🙏 Acknowledgments

- [Streamlit](https://streamlit.io/) for the amazing web framework
- [Mistral AI](https://mistral.ai/) for powerful language models
- [OpenAI](https://openai.com/) for GPT models
- [Plotly](https://plotly.com/) for interactive visualizations

## 📞 Support

- 📖 [Documentation](STREAMLIT_GUIDE.md)
- 🐛 [Report Issues](https://github.com/yourusername/question-classifier/issues)
- 💬 [Discussions](https://github.com/yourusername/question-classifier/discussions)
- 📧 Email: your.email@example.com

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=yourusername/question-classifier&type=Date)](https://star-history.com/#yourusername/question-classifier&Date)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.