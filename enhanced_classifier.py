#!/usr/bin/env python3
"""
Enhanced Question Classifier with API/LLM Support
Supports OpenAI API and other LLM providers for better classification and responses.
"""

import os
import json
import requests
from typing import Dict, Any, Optional
from dotenv import load_dotenv
from question_classifier import QuestionClassifier

# Load environment variables
load_dotenv()


class EnhancedQuestionClassifier(QuestionClassifier):
    def __init__(self, use_llm: bool = True, provider: str = 'auto'):
        super().__init__()
        self.use_llm = use_llm
        self.provider = provider
        
        # API configurations
        self.openai_api_key = os.getenv('OPENAI_API_KEY')
        self.openai_base_url = os.getenv('OPENAI_BASE_URL', 'https://api.openai.com/v1')
        
        self.mistral_api_key = os.getenv('MISTRAL_API_KEY')
        self.mistral_base_url = os.getenv('MISTRAL_BASE_URL', 'https://api.mistral.ai/v1')
        
        # Auto-detect provider if not specified
        if provider == 'auto':
            if self.mistral_api_key:
                self.provider = 'mistral'
            elif self.openai_api_key:
                self.provider = 'openai'
            else:
                self.provider = None
        
    def classify_with_llm(self, question: str) -> str:
        """Use LLM for more accurate classification."""
        if not self._has_api_key():
            return super().classify_question(question)
        
        prompt = f"""
        Classify the following question into exactly one category: factual, opinion, or math.
        
        - factual: Questions asking for facts, definitions, or objective information
        - opinion: Questions asking for subjective views, preferences, or recommendations  
        - math: Questions involving calculations, mathematical problems, or numerical operations
        
        Question: "{question}"
        
        Respond with only one word: factual, opinion, or math
        """
        
        try:
            response = self._call_llm_api(prompt, max_tokens=10)
            classification = response.strip().lower()
            
            if classification in ['factual', 'opinion', 'math']:
                return classification
            else:
                return super().classify_question(question)
                
        except Exception as e:
            print(f"LLM classification failed: {e}")
            return super().classify_question(question)
    
    def generate_llm_response(self, question: str, classification: str) -> str:
        """Generate response using LLM."""
        if not self._has_api_key():
            return super().generate_response(question, classification)
        
        prompts = {
            'factual': f"Answer this factual question concisely and accurately: {question}",
            'opinion': f"Provide a balanced perspective on this opinion question: {question}",
            'math': f"Solve this math problem step by step: {question}"
        }
        
        try:
            response = self._call_llm_api(prompts[classification], max_tokens=150)
            return response.strip()
        except Exception as e:
            print(f"LLM response generation failed: {e}")
            return super().generate_response(question, classification)
    
    def _has_api_key(self) -> bool:
        """Check if any API key is available."""
        return bool(self.openai_api_key or self.mistral_api_key)
    
    def _call_llm_api(self, prompt: str, max_tokens: int = 150) -> str:
        """Make API call to the configured LLM provider."""
        if self.provider == 'mistral':
            return self._call_mistral_api(prompt, max_tokens)
        elif self.provider == 'openai':
            return self._call_openai_api(prompt, max_tokens)
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")
    
    def _call_openai_api(self, prompt: str, max_tokens: int = 150) -> str:
        """Make API call to OpenAI or compatible endpoint."""
        headers = {
            'Authorization': f'Bearer {self.openai_api_key}',
            'Content-Type': 'application/json'
        }
        
        data = {
            'model': 'gpt-3.5-turbo',
            'messages': [{'role': 'user', 'content': prompt}],
            'max_tokens': max_tokens,
            'temperature': 0.3
        }
        
        response = requests.post(
            f'{self.openai_base_url}/chat/completions',
            headers=headers,
            json=data,
            timeout=30
        )
        
        response.raise_for_status()
        return response.json()['choices'][0]['message']['content']
    
    def _call_mistral_api(self, prompt: str, max_tokens: int = 150) -> str:
        """Make API call to Mistral AI endpoint."""
        headers = {
            'Authorization': f'Bearer {self.mistral_api_key}',
            'Content-Type': 'application/json'
        }
        
        data = {
            'model': 'mistral-small-latest',  # or 'mistral-medium-latest', 'mistral-large-latest'
            'messages': [{'role': 'user', 'content': prompt}],
            'max_tokens': max_tokens,
            'temperature': 0.3
        }
        
        response = requests.post(
            f'{self.mistral_base_url}/chat/completions',
            headers=headers,
            json=data,
            timeout=30
        )
        
        response.raise_for_status()
        return response.json()['choices'][0]['message']['content']
    
    def process_question(self, question: str) -> Dict[str, Any]:
        """Enhanced question processing with LLM support."""
        if self.use_llm and self._has_api_key():
            classification = self.classify_with_llm(question)
            response = self.generate_llm_response(question, classification)
        else:
            classification = super().classify_question(question)
            response = super().generate_response(question, classification)
        
        return {
            'question': question,
            'classification': classification,
            'response': response,
            'llm_enabled': self.use_llm and self._has_api_key(),
            'provider': self.provider if self._has_api_key() else None
        }


class APIServer:
    """Simple API server for the question classifier."""
    
    def __init__(self, classifier: EnhancedQuestionClassifier):
        self.classifier = classifier
    
    def create_flask_app(self):
        """Create Flask app for API endpoints."""
        try:
            from flask import Flask, request, jsonify
        except ImportError:
            raise ImportError("Flask not installed. Run: pip install flask")
        
        app = Flask(__name__)
        
        @app.route('/classify', methods=['POST'])
        def classify_question():
            data = request.get_json()
            if not data or 'question' not in data:
                return jsonify({'error': 'Question is required'}), 400
            
            result = self.classifier.process_question(data['question'])
            return jsonify(result)
        
        @app.route('/health', methods=['GET'])
        def health_check():
            return jsonify({'status': 'healthy'})
        
        return app


def main():
    """Enhanced CLI with LLM support."""
    print("Enhanced Question Classifier with LLM Support")
    print("=" * 45)
    
    # Check for API keys and determine provider
    openai_key = bool(os.getenv('OPENAI_API_KEY'))
    mistral_key = bool(os.getenv('MISTRAL_API_KEY'))
    
    if mistral_key:
        provider = 'mistral'
        print("LLM Support: Enabled (Mistral AI)")
    elif openai_key:
        provider = 'openai'
        print("LLM Support: Enabled (OpenAI)")
    else:
        provider = None
        print("LLM Support: Disabled (no API key)")
    
    classifier = EnhancedQuestionClassifier(use_llm=bool(provider), provider=provider or 'auto')
    
    print("\nCommands:")
    print("- Ask any question")
    print("- Type 'api' to start API server")
    print("- Type 'quit' to exit\n")
    
    while True:
        user_input = input("Your question: ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        if user_input.lower() == 'api':
            try:
                api_server = APIServer(classifier)
                app = api_server.create_flask_app()
                print("Starting API server on http://localhost:5000")
                print("Endpoints: POST /classify, GET /health")
                app.run(debug=True, port=5000)
            except ImportError as e:
                print(f"Error: {e}")
            continue
        
        if not user_input:
            continue
        
        result = classifier.process_question(user_input)
        
        print(f"\nClassification: {result['classification'].upper()}")
        print(f"Response: {result['response']}")
        if result.get('llm_enabled'):
            print(f"(Generated using {result['provider'].upper()} LLM)")
        print("-" * 45)


if __name__ == "__main__":
    main()