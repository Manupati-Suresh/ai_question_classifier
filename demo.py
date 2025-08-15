#!/usr/bin/env python3
"""
Demo script showing the question classifier in action
"""

from question_classifier import QuestionClassifier


def run_demo():
    """Run a demonstration of the question classifier."""
    classifier = QuestionClassifier()
    
    demo_questions = [
        "What is the capital of Japan?",
        "Which programming language is better, Python or Java?",
        "Calculate 25 * 4",
        "How does machine learning work?",
        "Do you think remote work is better?",
        "What is 100 - 37?",
        "When was the first computer invented?",
        "Should I learn React or Vue?",
        "Solve 144 / 12"
    ]
    
    print("🤖 Question Classifier Demo")
    print("=" * 50)
    print()
    
    for i, question in enumerate(demo_questions, 1):
        print(f"Question {i}: {question}")
        
        result = classifier.process_question(question)
        
        print(f"📊 Classification: {result['classification'].upper()}")
        print(f"💬 Response: {result['response']}")
        print("-" * 50)
    
    print("\n✨ Demo completed! Try running the interactive version:")
    print("   python question_classifier.py")
    print("   python enhanced_classifier.py")


if __name__ == "__main__":
    run_demo()