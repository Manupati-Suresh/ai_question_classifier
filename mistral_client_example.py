#!/usr/bin/env python3
"""
Alternative implementation using the official Mistral AI client
"""

import os
from typing import Dict, Any
from dotenv import load_dotenv
from question_classifier import QuestionClassifier

# Load environment variables
load_dotenv()

try:
    from mistralai import Mistral
    MISTRAL_AVAILABLE = True
except ImportError:
    MISTRAL_AVAILABLE = False


class MistralQuestionClassifier(QuestionClassifier):
    """Question classifier using official Mistral AI client."""
    
    def __init__(self, use_mistral: bool = True):
        super().__init__()
        self.use_mistral = use_mistral
        self.api_key = os.getenv('MISTRAL_API_KEY')
        
        if self.use_mistral and self.api_key and MISTRAL_AVAILABLE:
            self.client = Mistral(api_key=self.api_key)
            self.model = "mistral-small-latest"  # or "mistral-medium-latest", "mistral-large-latest"
        else:
            self.client = None
    
    def classify_with_mistral(self, question: str) -> str:
        """Use Mistral AI for classification."""
        if not self.client:
            return super().classify_question(question)
        
        prompt = f"""
        Classify this question into exactly one category: factual, opinion, or math.
        
        Categories:
        - factual: Questions asking for facts, definitions, or objective information
        - opinion: Questions asking for subjective views, preferences, or recommendations  
        - math: Questions involving calculations, mathematical problems, or numerical operations
        
        Question: "{question}"
        
        Answer with only one word: factual, opinion, or math
        """
        
        try:
            messages = [{"role": "user", "content": prompt}]
            
            response = self.client.chat.complete(
                model=self.model,
                messages=messages,
                max_tokens=10,
                temperature=0.1
            )
            
            classification = response.choices[0].message.content.strip().lower()
            
            if classification in ['factual', 'opinion', 'math']:
                return classification
            else:
                return super().classify_question(question)
                
        except Exception as e:
            print(f"Mistral classification failed: {e}")
            return super().classify_question(question)
    
    def generate_mistral_response(self, question: str, classification: str) -> str:
        """Generate response using Mistral AI."""
        if not self.client:
            return super().generate_response(question, classification)
        
        prompts = {
            'factual': f"Answer this factual question concisely and accurately: {question}",
            'opinion': f"Provide a balanced perspective on this opinion question: {question}",
            'math': f"Solve this math problem step by step: {question}"
        }
        
        try:
            messages = [{"role": "user", "content": prompts[classification]}]
            
            response = self.client.chat.complete(
                model=self.model,
                messages=messages,
                max_tokens=150,
                temperature=0.3
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"Mistral response generation failed: {e}")
            return super().generate_response(question, classification)
    
    def process_question(self, question: str) -> Dict[str, Any]:
        """Process question with Mistral AI support."""
        if self.use_mistral and self.client:
            classification = self.classify_with_mistral(question)
            response = self.generate_mistral_response(question, classification)
        else:
            classification = super().classify_question(question)
            response = super().generate_response(question, classification)
        
        return {
            'question': question,
            'classification': classification,
            'response': response,
            'mistral_enabled': bool(self.client),
            'model': self.model if self.client else None
        }


def main():
    """Demo using official Mistral client."""
    print("🤖 Question Classifier with Official Mistral Client")
    print("=" * 50)
    
    if not MISTRAL_AVAILABLE:
        print("❌ Mistral AI client not installed")
        print("Install with: pip install mistralai")
        return
    
    if not os.getenv('MISTRAL_API_KEY'):
        print("❌ MISTRAL_API_KEY not found")
        print("Add your API key to .env file")
        return
    
    classifier = MistralQuestionClassifier(use_mistral=True)
    
    if not classifier.client:
        print("❌ Failed to initialize Mistral client")
        return
    
    print(f"✅ Using Mistral AI model: {classifier.model}")
    print("\nType your questions (or 'quit' to exit):")
    
    while True:
        question = input("\nYour question: ").strip()
        
        if question.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        if not question:
            continue
        
        result = classifier.process_question(question)
        
        print(f"\n📊 Classification: {result['classification'].upper()}")
        print(f"🤖 Model: {result['model']}")
        print(f"💬 Response: {result['response']}")
        print("-" * 50)


if __name__ == "__main__":
    main()