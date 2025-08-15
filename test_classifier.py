#!/usr/bin/env python3
"""
Test script for the question classifier
"""

from question_classifier import QuestionClassifier


def test_classifier():
    """Test the basic classifier with sample questions."""
    classifier = QuestionClassifier()
    
    test_questions = [
        # Factual questions
        ("What is the capital of France?", "factual"),
        ("How does Python work?", "factual"),
        ("When was the internet invented?", "factual"),
        
        # Opinion questions
        ("What's the best programming language?", "opinion"),
        ("Do you think AI is dangerous?", "opinion"),
        ("Which movie should I watch?", "opinion"),
        
        # Math questions
        ("What is 15 + 27?", "math"),
        ("Calculate 2 * 8", "math"),
        ("Solve 100 / 4", "math"),
    ]
    
    print("Testing Question Classifier")
    print("=" * 40)
    
    correct = 0
    total = len(test_questions)
    
    for question, expected in test_questions:
        result = classifier.process_question(question)
        actual = result['classification']
        
        status = "✓" if actual == expected else "✗"
        print(f"{status} {question}")
        print(f"  Expected: {expected}, Got: {actual}")
        print(f"  Response: {result['response']}")
        print()
        
        if actual == expected:
            correct += 1
    
    print(f"Accuracy: {correct}/{total} ({correct/total*100:.1f}%)")


if __name__ == "__main__":
    test_classifier()