#!/usr/bin/env python3
"""
Question Classifier and Response System
Classifies user questions as factual, opinion, or math and provides appropriate responses.
"""

import re
import math
import operator
from typing import Dict, Tuple, Any


class QuestionClassifier:
    def __init__(self):
        # Keywords for classification
        self.factual_keywords = [
            'what', 'when', 'where', 'who', 'how', 'define', 'explain',
            'describe', 'list', 'name', 'identify', 'capital', 'population'
        ]
        
        self.opinion_keywords = [
            'think', 'believe', 'opinion', 'feel', 'prefer', 'like', 'dislike',
            'best', 'worst', 'better', 'should', 'recommend', 'favorite'
        ]
        
        self.math_keywords = [
            'calculate', 'solve', 'compute', 'add', 'subtract', 'multiply',
            'divide', 'sum', 'difference', 'product', 'quotient', 'equals'
        ]
        
        # Math operators for expression evaluation
        self.operators = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': operator.truediv,
            '**': operator.pow,
            '^': operator.pow
        }

    def classify_question(self, question: str) -> str:
        """Classify a question as factual, opinion, or math."""
        question_lower = question.lower()
        
        # Check for math expressions or numbers
        if self._contains_math_expression(question):
            return 'math'
        
        # Count keyword matches
        factual_score = sum(1 for keyword in self.factual_keywords 
                           if keyword in question_lower)
        opinion_score = sum(1 for keyword in self.opinion_keywords 
                           if keyword in question_lower)
        math_score = sum(1 for keyword in self.math_keywords 
                        if keyword in question_lower)
        
        # Determine classification based on highest score
        scores = {'factual': factual_score, 'opinion': opinion_score, 'math': math_score}
        max_category = max(scores, key=scores.get)
        
        # If no clear winner, default to factual
        return max_category if scores[max_category] > 0 else 'factual'

    def _contains_math_expression(self, question: str) -> bool:
        """Check if question contains mathematical expressions."""
        # Look for numbers with operators
        math_pattern = r'\d+\s*[\+\-\*\/\^\=]\s*\d+'
        return bool(re.search(math_pattern, question))

    def _evaluate_math_expression(self, expression: str) -> str:
        """Safely evaluate simple math expressions."""
        try:
            # Clean the expression
            expression = expression.replace('^', '**').replace('=', '')
            # Remove non-math characters but keep operators and numbers
            expression = re.sub(r'[^\d\+\-\*\/\(\)\.\s]', '', expression).strip()
            
            # If expression is empty after cleaning, extract from original
            if not expression:
                return "I couldn't find a clear math expression to solve."
            
            # Evaluate safely
            result = eval(expression)
            return f"The answer is: {result}"
        except Exception as e:
            return "I couldn't solve that math problem. Please check the format."

    def generate_response(self, question: str, classification: str) -> str:
        """Generate appropriate response based on classification."""
        responses = {
            'factual': self._handle_factual_question,
            'opinion': self._handle_opinion_question,
            'math': self._handle_math_question
        }
        
        return responses[classification](question)

    def _handle_factual_question(self, question: str) -> str:
        """Handle factual questions with basic knowledge."""
        question_lower = question.lower()
        
        # Simple factual responses
        if 'capital' in question_lower:
            if 'france' in question_lower:
                return "The capital of France is Paris."
            elif 'japan' in question_lower:
                return "The capital of Japan is Tokyo."
        
        if 'python' in question_lower and 'language' in question_lower:
            return "Python is a high-level programming language created by Guido van Rossum."
        
        return "That's an interesting factual question! For detailed information, I'd recommend checking reliable sources."

    def _handle_opinion_question(self, question: str) -> str:
        """Handle opinion-based questions."""
        return "That's a great opinion question! Everyone might have different perspectives on this topic."

    def _handle_math_question(self, question: str) -> str:
        """Handle mathematical questions."""
        # Try to extract and solve math expressions
        # Look for patterns like "15 + 27", "2 * 8", etc.
        math_patterns = [
            r'\d+\s*[\+\-\*\/\^]\s*\d+',  # Simple operations
            r'\d+\s*[\+\-\*\/\^]\s*\d+\s*[\+\-\*\/\^]\s*\d+',  # Chained operations
        ]
        
        for pattern in math_patterns:
            math_match = re.search(pattern, question)
            if math_match:
                expression = math_match.group()
                return self._evaluate_math_expression(expression)
        
        # If no clear expression found, try to extract numbers and guess operation
        numbers = re.findall(r'\d+', question)
        if len(numbers) >= 2:
            if 'add' in question.lower() or '+' in question:
                result = sum(int(n) for n in numbers)
                return f"The answer is: {result}"
            elif 'multiply' in question.lower() or '*' in question:
                result = 1
                for n in numbers:
                    result *= int(n)
                return f"The answer is: {result}"
        
        return "I can help with math! Please provide a clear mathematical expression."

    def process_question(self, question: str) -> Dict[str, Any]:
        """Main method to process a question and return classification + response."""
        classification = self.classify_question(question)
        response = self.generate_response(question, classification)
        
        return {
            'question': question,
            'classification': classification,
            'response': response
        }


def main():
    """Interactive CLI for the question classifier."""
    classifier = QuestionClassifier()
    
    print("Question Classifier and Response System")
    print("=" * 40)
    print("Ask me anything! Type 'quit' to exit.\n")
    
    while True:
        question = input("Your question: ").strip()
        
        if question.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        if not question:
            continue
        
        result = classifier.process_question(question)
        
        print(f"\nClassification: {result['classification'].upper()}")
        print(f"Response: {result['response']}")
        print("-" * 40)


if __name__ == "__main__":
    main()