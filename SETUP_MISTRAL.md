# 🚀 Mistral AI Setup Guide

## Quick Start with Mistral AI

### 1. Get Your API Key
1. Go to [console.mistral.ai](https://console.mistral.ai)
2. Sign up or log in
3. Navigate to "API Keys" section
4. Create a new API key
5. Copy the key (starts with `mr-...`)

### 2. Configure Environment
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your key:
MISTRAL_API_KEY=mr-your-actual-api-key-here
```

### 3. Test the Integration
```bash
# Test basic functionality
python test_mistral.py

# Try the enhanced classifier
python enhanced_classifier.py

# Test Mistral-specific examples
python mistral_example.py

# Use official Mistral client
python mistral_client_example.py
```

## 🎯 What You Get with Mistral AI

### Better Classification
- More accurate question categorization
- Context-aware responses
- Support for complex queries

### Available Models
- **mistral-small-latest** - Fast, cost-effective (default)
- **mistral-medium-latest** - Balanced performance
- **mistral-large-latest** - Best accuracy

### Example Usage
```python
from enhanced_classifier import EnhancedQuestionClassifier

# Auto-detects Mistral if API key is available
classifier = EnhancedQuestionClassifier()

result = classifier.process_question("What is machine learning?")
print(f"Classification: {result['classification']}")
print(f"Response: {result['response']}")
print(f"Provider: {result['provider']}")
```

## 🔧 Troubleshooting

### Common Issues

**401 Unauthorized Error:**
- Check your API key is correct
- Ensure it's properly set in .env file
- Verify the key hasn't expired

**Import Errors:**
- Run: `pip install -r requirements.txt`
- Make sure mistralai package is installed: `pip install mistralai`

**No API Key Found:**
- The system will fall back to rule-based classification
- This is expected behavior when no API key is configured

### Testing Without API Key
You can still test the system without an API key:
```bash
python question_classifier.py  # Basic version
python demo.py                 # Demo with sample questions
python test_classifier.py      # Run test suite
```

## 💡 Tips

1. **Start with mistral-small-latest** - It's fast and cost-effective
2. **Use environment variables** - Never hardcode API keys
3. **Test fallback behavior** - The system works without API keys too
4. **Monitor usage** - Check your Mistral console for API usage

## 🎉 You're Ready!

Once you have your API key configured, you'll get:
- ✅ Intelligent question classification
- ✅ Context-aware responses  
- ✅ Multiple model options
- ✅ Automatic fallback to rule-based system
- ✅ REST API endpoints for integration