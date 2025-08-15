#!/usr/bin/env python3
"""
Test suite for the Streamlit Question Classifier app
"""

import pytest
import pandas as pd
from datetime import datetime
import sys
import os

# Add the current directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from streamlit_app import StreamlitQuestionClassifier

class TestStreamlitQuestionClassifier:
    """Test the enhanced Streamlit classifier."""
    
    def setup_method(self):
        """Setup test fixtures."""
        self.classifier = StreamlitQuestionClassifier(provider='basic')
    
    def test_initialization(self):
        """Test classifier initialization."""
        assert self.classifier is not None
        assert self.classifier.enhanced_classifier is not None
        assert self.classifier.basic_classifier is not None
    
    def test_classify_with_confidence_factual(self):
        """Test factual question classification."""
        question = "What is the capital of France?"
        result = self.classifier.classify_with_confidence(question)
        
        assert result['classification'] == 'factual'
        assert result['confidence'] > 0
        assert 'timestamp' in result
        assert result['question'] == question
    
    def test_classify_with_confidence_opinion(self):
        """Test opinion question classification."""
        question = "Which programming language is better?"
        result = self.classifier.classify_with_confidence(question)
        
        assert result['classification'] == 'opinion'
        assert result['confidence'] > 0
    
    def test_classify_with_confidence_math(self):
        """Test math question classification."""
        question = "What is 15 + 27?"
        result = self.classifier.classify_with_confidence(question)
        
        assert result['classification'] == 'math'
        assert result['confidence'] > 0
    
    def test_confidence_calculation(self):
        """Test confidence score calculation."""
        # High confidence math question
        math_question = "Calculate 25 * 4"
        math_result = self.classifier.classify_with_confidence(math_question)
        
        # Should have high confidence for clear math expression
        assert math_result['confidence'] > 80
        
        # Ambiguous question
        ambiguous_question = "Tell me something"
        ambiguous_result = self.classifier.classify_with_confidence(ambiguous_question)
        
        # Should have reasonable confidence
        assert ambiguous_result['confidence'] >= 60

def test_batch_processing_simulation():
    """Test batch processing functionality."""
    classifier = StreamlitQuestionClassifier(provider='basic')
    
    questions = [
        "What is AI?",
        "Which is better, Python or Java?",
        "Calculate 10 * 5",
        "How does photosynthesis work?",
        "Should I learn React?"
    ]
    
    results = []
    for question in questions:
        result = classifier.classify_with_confidence(question)
        results.append(result)
    
    assert len(results) == 5
    
    # Check that we got different classifications
    classifications = [r['classification'] for r in results]
    assert 'factual' in classifications
    assert 'opinion' in classifications
    assert 'math' in classifications

def test_data_export_format():
    """Test data export format for CSV download."""
    classifier = StreamlitQuestionClassifier(provider='basic')
    
    # Simulate some results
    results = [
        classifier.classify_with_confidence("What is Python?"),
        classifier.classify_with_confidence("Which is better?"),
        classifier.classify_with_confidence("Calculate 5 + 5")
    ]
    
    # Convert to DataFrame format (as done in the app)
    df = pd.DataFrame([
        {
            'Question': result['question'],
            'Classification': result['classification'],
            'Confidence': f"{result.get('confidence', 0):.1f}%",
            'Provider': result.get('provider', 'basic'),
            'Response': result['response'][:100] + "..." if len(result['response']) > 100 else result['response']
        }
        for result in results
    ])
    
    # Check DataFrame structure
    assert len(df) == 3
    assert 'Question' in df.columns
    assert 'Classification' in df.columns
    assert 'Confidence' in df.columns
    assert 'Provider' in df.columns
    assert 'Response' in df.columns
    
    # Check that confidence is formatted correctly
    for confidence in df['Confidence']:
        assert confidence.endswith('%')

def test_statistics_calculation():
    """Test statistics calculation for the dashboard."""
    # Simulate session state statistics
    stats = {'factual': 0, 'opinion': 0, 'math': 0}
    
    # Simulate some classifications
    classifications = ['factual', 'factual', 'opinion', 'math', 'factual']
    
    for classification in classifications:
        stats[classification] += 1
    
    total = sum(stats.values())
    
    assert total == 5
    assert stats['factual'] == 3
    assert stats['opinion'] == 1
    assert stats['math'] == 1
    
    # Calculate percentages
    percentages = {k: (v / total * 100) for k, v in stats.items()}
    
    assert percentages['factual'] == 60.0
    assert percentages['opinion'] == 20.0
    assert percentages['math'] == 20.0

def run_performance_test():
    """Run performance test for the classifier."""
    import time
    
    classifier = StreamlitQuestionClassifier(provider='basic')
    
    test_questions = [
        "What is machine learning?",
        "Which framework is better?",
        "Calculate 100 / 4",
        "How does the internet work?",
        "Should I use Docker?"
    ] * 10  # 50 questions total
    
    start_time = time.time()
    
    for question in test_questions:
        result = classifier.classify_with_confidence(question)
        assert result is not None
    
    end_time = time.time()
    total_time = end_time - start_time
    avg_time = total_time / len(test_questions)
    
    print(f"Performance Test Results:")
    print(f"Total questions: {len(test_questions)}")
    print(f"Total time: {total_time:.2f}s")
    print(f"Average time per question: {avg_time:.3f}s")
    
    # Should process questions reasonably fast
    assert avg_time < 1.0  # Less than 1 second per question

def test_error_handling():
    """Test error handling for edge cases."""
    classifier = StreamlitQuestionClassifier(provider='basic')
    
    # Empty question
    result = classifier.classify_with_confidence("")
    assert result is not None
    
    # Very long question
    long_question = "What is " + "very " * 100 + "long question?"
    result = classifier.classify_with_confidence(long_question)
    assert result is not None
    assert result['classification'] in ['factual', 'opinion', 'math']
    
    # Special characters
    special_question = "What is 2 + 2? @#$%^&*()"
    result = classifier.classify_with_confidence(special_question)
    assert result is not None

if __name__ == "__main__":
    # Run tests
    print("🧪 Running Streamlit App Tests")
    print("=" * 40)
    
    # Run pytest if available, otherwise run manual tests
    try:
        import pytest
        pytest.main([__file__, "-v"])
    except ImportError:
        print("pytest not available, running manual tests...")
        
        # Manual test execution
        test_classifier = TestStreamlitQuestionClassifier()
        test_classifier.setup_method()
        
        print("✓ Testing initialization...")
        test_classifier.test_initialization()
        
        print("✓ Testing factual classification...")
        test_classifier.test_classify_with_confidence_factual()
        
        print("✓ Testing opinion classification...")
        test_classifier.test_classify_with_confidence_opinion()
        
        print("✓ Testing math classification...")
        test_classifier.test_classify_with_confidence_math()
        
        print("✓ Testing confidence calculation...")
        test_classifier.test_confidence_calculation()
        
        print("✓ Testing batch processing...")
        test_batch_processing_simulation()
        
        print("✓ Testing data export format...")
        test_data_export_format()
        
        print("✓ Testing statistics calculation...")
        test_statistics_calculation()
        
        print("✓ Testing error handling...")
        test_error_handling()
        
        print("✓ Running performance test...")
        run_performance_test()
        
        print("\n🎉 All tests passed!")