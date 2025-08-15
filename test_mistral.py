#!/usr/bin/env python3
"""
Test script for Mistral AI integration
"""

import os
from dotenv import load_dotenv
from enhanced_classifier import EnhancedQuestionClassifier

load_dotenv()


def test_mistral_integration():
    """Test Mistral AI integration without making API calls."""
    print("Testing Mistral AI Integration")
    print("=" * 35)
    
    # Test 1: Check initialization
    classifier = EnhancedQuestionClassifier(use_llm=True, provider='mistral')
    print(f"✓ Classifier initialized with provider: {classifier.provider}")
    
    # Test 2: Check API key detection
    has_mistral_key = bool(os.getenv('MISTRAL_API_KEY'))
    print(f"✓ Mistral API key {'found' if has_mistral_key else 'not found'}")
    
    # Test 3: Check provider auto-detection
    auto_classifier = EnhancedQuestionClassifier(use_llm=True, provider='auto')
    print(f"✓ Auto-detected provider: {auto_classifier.provider}")
    
    # Test 4: Test fallback to rule-based classification
    result = classifier.process_question("What is 2 + 2?")
    print(f"✓ Fallback classification works: {result['classification']}")
    
    print("\n🎯 Integration test completed!")
    
    if has_mistral_key:
        print("\n🚀 Ready to use Mistral AI!")
        print("Run: python mistral_example.py")
    else:
        print("\n📝 To use Mistral AI:")
        print("1. Get API key from https://console.mistral.ai")
        print("2. Add MISTRAL_API_KEY to your .env file")
        print("3. Run: python mistral_example.py")


def test_provider_selection():
    """Test provider selection logic."""
    print("\nTesting Provider Selection")
    print("=" * 30)
    
    # Test different provider configurations
    test_cases = [
        ('mistral', 'Explicit Mistral'),
        ('openai', 'Explicit OpenAI'),
        ('auto', 'Auto-detection')
    ]
    
    for provider, description in test_cases:
        try:
            classifier = EnhancedQuestionClassifier(use_llm=True, provider=provider)
            print(f"✓ {description}: {classifier.provider}")
        except Exception as e:
            print(f"✗ {description}: Error - {e}")


if __name__ == "__main__":
    test_mistral_integration()
    test_provider_selection()