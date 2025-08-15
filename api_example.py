#!/usr/bin/env python3
"""
Standalone Flask API for question classification
"""

from flask import Flask, request, jsonify
from enhanced_classifier import EnhancedQuestionClassifier

app = Flask(__name__)
classifier = EnhancedQuestionClassifier()


@app.route('/classify', methods=['POST'])
def classify_question():
    """Classify a question via POST request."""
    try:
        data = request.get_json()
        
        if not data or 'question' not in data:
            return jsonify({
                'error': 'Missing required field: question'
            }), 400
        
        result = classifier.process_question(data['question'])
        return jsonify(result)
        
    except Exception as e:
        return jsonify({
            'error': f'Processing failed: {str(e)}'
        }), 500


@app.route('/batch-classify', methods=['POST'])
def batch_classify():
    """Classify multiple questions at once."""
    try:
        data = request.get_json()
        
        if not data or 'questions' not in data:
            return jsonify({
                'error': 'Missing required field: questions (array)'
            }), 400
        
        results = []
        for question in data['questions']:
            result = classifier.process_question(question)
            results.append(result)
        
        return jsonify({'results': results})
        
    except Exception as e:
        return jsonify({
            'error': f'Batch processing failed: {str(e)}'
        }), 500


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'llm_enabled': classifier.use_llm and bool(classifier.openai_api_key)
    })


@app.route('/', methods=['GET'])
def home():
    """API documentation."""
    return jsonify({
        'name': 'Question Classifier API',
        'version': '1.0.0',
        'endpoints': {
            'POST /classify': 'Classify a single question',
            'POST /batch-classify': 'Classify multiple questions',
            'GET /health': 'Health check',
            'GET /': 'This documentation'
        },
        'example_request': {
            'question': 'What is the capital of France?'
        }
    })


if __name__ == '__main__':
    print("Question Classifier API Server")
    print("Starting on http://localhost:5000")
    print("\nEndpoints:")
    print("- POST /classify - Single question")
    print("- POST /batch-classify - Multiple questions")
    print("- GET /health - Health check")
    print("- GET / - API documentation")
    
    app.run(debug=True, host='0.0.0.0', port=5000)