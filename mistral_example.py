#!/usr/bin/env python3
"""
Example using Mistral AI API with the question classifier
"""

import os
from dotenv import load_dotenv
from enhanced_classifier import EnhancedQuestionClassifier

# Load environment variables
load_dotenv()


def mistral_example():
    """Example using Mistral AI for question classification."""
    print("🤖 Question Classifier with Mistral AI")
    print("=" * 40)
    
    # Check if Mistral API key is available
    if not os.getenv('MISTRAL_API_KEY'):
        print("❌ MISTRAL_API_KEY not found in environment variables")
        print("Please add your Mistral API key to .env file")
        return
    
    # Initialize classifier with Mistral
    classifier = EnhancedQuestionClassifier(use_llm=True, provider='mistral')
    
    # Test questions
    test_questions = [
        "What is the capital of France?",
        "Which programming language do you think is better for beginners?",
        "Calculate 15 * 8 + 32",
        "How does machine learning work?",
        "Should I invest in cryptocurrency?",
        "What is the square root of 144?"
    ]
    
    print(f"✅ Using Mistral AI API")
    print(f"🔗 Endpoint: {classifier.mistral_base_url}")
    print()
    
    for i, question in enumerate(test_questions, 1):
        print(f"Question {i}: {question}")
        
        try:
            result = classifier.process_question(question)
            
            print(f"📊 Classification: {result['classification'].upper()}")
            print(f"🤖 Provider: {result['provider'].upper()}")
            print(f"💬 Response: {result['response']}")
            
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("-" * 40)


def compare_providers():
    """Compare responses from different providers."""
    print("\n🔄 Comparing Providers")
    print("=" * 40)
    
    question = "What are the benefits of renewable energy?"
    
    providers = []
    if os.getenv('MISTRAL_API_KEY'):
        providers.append('mistral')
    if os.getenv('OPENAI_API_KEY'):
        providers.append('openai')
    
    if not providers:
        print("❌ No API keys found. Please configure at least one provider.")
        return
    
    print(f"Question: {question}\n")
    
    for provider in providers:
        print(f"🤖 {provider.upper()} Response:")
        try:
            classifier = EnhancedQuestionClassifier(use_llm=True, provider=provider)
            result = classifier.process_question(question)
            print(f"Classification: {result['classification']}")
            print(f"Response: {result['response']}")
        except Exception as e:
            print(f"❌ Error: {e}")
        print()


def mistral_models_example():
    """Example showing different Mistral models."""
    print("\n🎯 Mistral Models Example")
    print("=" * 40)
    
    if not os.getenv('MISTRAL_API_KEY'):
        print("❌ MISTRAL_API_KEY required")
        return
    
    # You can modify the model in the _call_mistral_api method
    models = [
        'mistral-small-latest',   # Fast and efficient
        'mistral-medium-latest',  # Balanced performance
        'mistral-large-latest'    # Best performance
    ]
    
    print("Available Mistral models:")
    for model in models:
        print(f"  - {model}")
    
    print(f"\nCurrently using: mistral-small-latest")
    print("To change models, modify the 'model' parameter in _call_mistral_api()")


if __name__ == "__main__":
    mistral_example()
    compare_providers()
    mistral_models_example()