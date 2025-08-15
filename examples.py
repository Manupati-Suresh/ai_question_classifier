#!/usr/bin/env python3
"""
Usage examples for the question classifier
"""

import json
import requests
from question_classifier import QuestionClassifier
from enhanced_classifier import EnhancedQuestionClassifier


def basic_usage_example():
    """Example of basic classifier usage."""
    print("=== Basic Classifier Usage ===")
    
    classifier = QuestionClassifier()
    
    questions = [
        "What is Python?",
        "Which is better, cats or dogs?", 
        "What is 50 + 25?"
    ]
    
    for question in questions:
        result = classifier.process_question(question)
        print(f"Q: {question}")
        print(f"Classification: {result['classification']}")
        print(f"Response: {result['response']}")
        print()


def enhanced_usage_example():
    """Example of enhanced classifier with LLM."""
    print("=== Enhanced Classifier Usage ===")
    
    # Note: Requires OPENAI_API_KEY environment variable
    classifier = EnhancedQuestionClassifier(use_llm=False)  # Set to True if you have API key
    
    questions = [
        "Explain quantum computing",
        "What's your favorite color?",
        "Calculate the area of a circle with radius 5"
    ]
    
    for question in questions:
        result = classifier.process_question(question)
        print(f"Q: {question}")
        print(f"Classification: {result['classification']}")
        print(f"Response: {result['response']}")
        print(f"LLM Enabled: {result['llm_enabled']}")
        print()


def api_usage_example():
    """Example of using the API (requires running server)."""
    print("=== API Usage Example ===")
    print("Note: Start the API server first with 'python api_example.py'")
    
    # Example API calls (uncomment if server is running)
    """
    base_url = "http://localhost:5000"
    
    # Single question
    response = requests.post(f"{base_url}/classify", 
                           json={"question": "What is machine learning?"})
    print("Single question:", response.json())
    
    # Batch questions
    questions = [
        "What is AI?",
        "Do you like pizza?",
        "What is 10 * 10?"
    ]
    response = requests.post(f"{base_url}/batch-classify", 
                           json={"questions": questions})
    print("Batch questions:", response.json())
    
    # Health check
    response = requests.get(f"{base_url}/health")
    print("Health check:", response.json())
    """
    
    print("API endpoints available:")
    print("- POST /classify - Single question")
    print("- POST /batch-classify - Multiple questions") 
    print("- GET /health - Health check")


def custom_classification_example():
    """Example of extending the classifier."""
    print("=== Custom Classification Example ===")
    
    class CustomClassifier(QuestionClassifier):
        def __init__(self):
            super().__init__()
            # Add custom keywords
            self.technical_keywords = ['api', 'database', 'server', 'code', 'bug']
        
        def classify_question(self, question: str) -> str:
            question_lower = question.lower()
            
            # Check for technical questions first
            if any(keyword in question_lower for keyword in self.technical_keywords):
                return 'technical'
            
            # Fall back to parent classification
            return super().classify_question(question)
        
        def generate_response(self, question: str, classification: str) -> str:
            if classification == 'technical':
                return "That's a technical question! I'd recommend checking documentation or Stack Overflow."
            return super().generate_response(question, classification)
    
    classifier = CustomClassifier()
    
    questions = [
        "How do I fix this API bug?",
        "What database should I use?",
        "What is the weather today?"
    ]
    
    for question in questions:
        result = classifier.process_question(question)
        print(f"Q: {question}")
        print(f"Classification: {result['classification']}")
        print(f"Response: {result['response']}")
        print()


if __name__ == "__main__":
    basic_usage_example()
    enhanced_usage_example()
    api_usage_example()
    custom_classification_example()