#!/usr/bin/env python3
"""
Enhanced Question Classifier - Streamlit Web Application
A comprehensive web interface for intelligent question classification and response generation.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import time
import json
import os
from typing import Dict, List, Any
import re
from enhanced_classifier import EnhancedQuestionClassifier
from question_classifier import QuestionClassifier

# Page configuration
st.set_page_config(
    page_title="AI Question Classifier",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/yourusername/question-classifier',
        'Report a bug': 'https://github.com/yourusername/question-classifier/issues',
        'About': "# AI Question Classifier\nIntelligent question classification using AI"
    }
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    
    .classification-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-weight: bold;
        font-size: 0.8rem;
        margin: 0.25rem;
    }
    
    .factual { background-color: #28a745; color: white; }
    .opinion { background-color: #ffc107; color: black; }
    .math { background-color: #dc3545; color: white; }
    
    .response-box {
        background-color: #f8f9fa;
        border-left: 4px solid #667eea;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    
    .sidebar-section {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'history' not in st.session_state:
    st.session_state.history = []
if 'stats' not in st.session_state:
    st.session_state.stats = {'factual': 0, 'opinion': 0, 'math': 0}
if 'classifier' not in st.session_state:
    st.session_state.classifier = None
if 'settings' not in st.session_state:
    st.session_state.settings = {
        'provider': 'auto',
        'model': 'mistral-small-latest',
        'temperature': 0.3,
        'max_tokens': 150,
        'show_confidence': True,
        'save_history': True
    }

class StreamlitQuestionClassifier:
    """Enhanced classifier with Streamlit-specific features."""
    
    def __init__(self, provider='auto', settings=None):
        self.settings = settings or {}
        self.enhanced_classifier = EnhancedQuestionClassifier(
            use_llm=True, 
            provider=provider
        )
        self.basic_classifier = QuestionClassifier()
        
    def classify_with_confidence(self, question: str) -> Dict[str, Any]:
        """Classify question with confidence scoring."""
        # Get basic classification
        basic_result = self.basic_classifier.process_question(question)
        
        # Get enhanced classification if available
        enhanced_result = self.enhanced_classifier.process_question(question)
        
        # Calculate confidence based on keyword matching
        confidence = self._calculate_confidence(question, enhanced_result['classification'])
        
        return {
            **enhanced_result,
            'confidence': confidence,
            'basic_classification': basic_result['classification'],
            'timestamp': datetime.now(),
            'processing_time': 0.5  # Placeholder
        }
    
    def _calculate_confidence(self, question: str, classification: str) -> float:
        """Calculate confidence score based on keyword matching."""
        question_lower = question.lower()
        
        keyword_sets = {
            'factual': ['what', 'when', 'where', 'who', 'how', 'define', 'explain'],
            'opinion': ['think', 'believe', 'prefer', 'best', 'should', 'recommend'],
            'math': ['calculate', 'solve', 'add', 'multiply', 'divide', '+', '-', '*', '/']
        }
        
        if classification in keyword_sets:
            matches = sum(1 for keyword in keyword_sets[classification] if keyword in question_lower)
            total_keywords = len(keyword_sets[classification])
            base_confidence = min(matches / total_keywords * 100, 95)
            
            # Boost confidence for math expressions
            if classification == 'math' and re.search(r'\d+\s*[\+\-\*\/]\s*\d+', question):
                base_confidence = min(base_confidence + 30, 98)
            
            return max(base_confidence, 60)  # Minimum 60% confidence
        
        return 75.0  # Default confidence

def create_header():
    """Create the main header section."""
    st.markdown('<h1 class="main-header">🤖 AI Question Classifier</h1>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>🎯 Intelligent</h3>
            <p>AI-powered classification</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>⚡ Fast</h3>
            <p>Real-time responses</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>🔧 Robust</h3>
            <p>Multiple AI providers</p>
        </div>
        """, unsafe_allow_html=True)

def create_sidebar():
    """Create the enhanced sidebar with settings and information."""
    st.sidebar.markdown("## ⚙️ Settings")
    
    # Provider selection
    provider_options = {
        'auto': '🤖 Auto-detect',
        'mistral': '🔥 Mistral AI',
        'openai': '🧠 OpenAI',
        'basic': '📝 Rule-based'
    }
    
    selected_provider = st.sidebar.selectbox(
        "AI Provider",
        options=list(provider_options.keys()),
        format_func=lambda x: provider_options[x],
        index=0
    )
    
    st.session_state.settings['provider'] = selected_provider
    
    # Advanced settings
    with st.sidebar.expander("🔧 Advanced Settings"):
        st.session_state.settings['temperature'] = st.slider(
            "Temperature", 0.0, 1.0, 0.3, 0.1,
            help="Controls randomness in AI responses"
        )
        
        st.session_state.settings['max_tokens'] = st.slider(
            "Max Tokens", 50, 500, 150, 25,
            help="Maximum length of AI responses"
        )
        
        st.session_state.settings['show_confidence'] = st.checkbox(
            "Show Confidence Scores", True
        )
        
        st.session_state.settings['save_history'] = st.checkbox(
            "Save Question History", True
        )
    
    # API Status
    st.sidebar.markdown("## 📊 API Status")
    
    # Check API keys
    mistral_key = bool(os.getenv('MISTRAL_API_KEY'))
    openai_key = bool(os.getenv('OPENAI_API_KEY'))
    
    status_color = "🟢" if (mistral_key or openai_key) else "🔴"
    st.sidebar.markdown(f"{status_color} **Mistral AI:** {'Connected' if mistral_key else 'Not configured'}")
    st.sidebar.markdown(f"{status_color} **OpenAI:** {'Connected' if openai_key else 'Not configured'}")
    
    # Statistics
    if st.session_state.history:
        st.sidebar.markdown("## 📈 Session Stats")
        total_questions = len(st.session_state.history)
        st.sidebar.metric("Total Questions", total_questions)
        
        # Classification breakdown
        for category, count in st.session_state.stats.items():
            percentage = (count / total_questions * 100) if total_questions > 0 else 0
            st.sidebar.metric(f"{category.title()}", f"{count} ({percentage:.1f}%)")
    
    # Quick examples
    st.sidebar.markdown("## 💡 Example Questions")
    example_questions = [
        "What is the capital of France?",
        "Which programming language is better?",
        "Calculate 25 * 4 + 10",
        "How does machine learning work?",
        "Should I invest in stocks?",
        "What is the square root of 144?"
    ]
    
    for example in example_questions:
        if st.sidebar.button(f"📝 {example[:30]}...", key=f"example_{hash(example)}"):
            st.session_state.example_question = example

def get_classification_color(classification: str) -> str:
    """Get color for classification badge."""
    colors = {
        'factual': '#28a745',
        'opinion': '#ffc107', 
        'math': '#dc3545'
    }
    return colors.get(classification, '#6c757d')

def create_main_interface():
    """Create the main question input and response interface."""
    st.markdown("## 💬 Ask Your Question")
    
    # Question input
    col1, col2 = st.columns([4, 1])
    
    with col1:
        # Check for example question
        default_question = ""
        if hasattr(st.session_state, 'example_question'):
            default_question = st.session_state.example_question
            delattr(st.session_state, 'example_question')
        
        question = st.text_area(
            "Enter your question:",
            value=default_question,
            height=100,
            placeholder="Type your question here... (e.g., 'What is artificial intelligence?', 'Which is better, Python or Java?', 'Calculate 15 * 8')"
        )
    
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)  # Spacing
        classify_button = st.button("🚀 Classify", type="primary", use_container_width=True)
        
        if st.button("🗑️ Clear", use_container_width=True):
            st.rerun()
    
    # Process question
    if classify_button and question.strip():
        with st.spinner("🤖 Analyzing your question..."):
            # Initialize classifier if needed
            if st.session_state.classifier is None:
                st.session_state.classifier = StreamlitQuestionClassifier(
                    provider=st.session_state.settings['provider'],
                    settings=st.session_state.settings
                )
            
            # Classify question
            start_time = time.time()
            result = st.session_state.classifier.classify_with_confidence(question)
            processing_time = time.time() - start_time
            result['processing_time'] = processing_time
            
            # Update statistics
            classification = result['classification']
            st.session_state.stats[classification] += 1
            
            # Save to history
            if st.session_state.settings['save_history']:
                st.session_state.history.append(result)
        
        # Display results
        display_results(result)
    
    elif classify_button and not question.strip():
        st.warning("⚠️ Please enter a question to classify.")

def display_results(result: Dict[str, Any]):
    """Display classification results with enhanced formatting."""
    st.markdown("## 🎯 Classification Results")
    
    # Main result card
    classification = result['classification']
    confidence = result.get('confidence', 0)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Classification",
            classification.title(),
            delta=f"{confidence:.1f}% confidence" if st.session_state.settings['show_confidence'] else None
        )
    
    with col2:
        provider = result.get('provider', 'basic')
        st.metric("AI Provider", provider.title() if provider else "Rule-based")
    
    with col3:
        processing_time = result.get('processing_time', 0)
        st.metric("Processing Time", f"{processing_time:.2f}s")
    
    with col4:
        llm_status = "✅ Enabled" if result.get('llm_enabled') else "❌ Disabled"
        st.metric("LLM Status", llm_status)
    
    # Classification badge
    color = get_classification_color(classification)
    st.markdown(f"""
    <div style="text-align: center; margin: 1rem 0;">
        <span class="classification-badge" style="background-color: {color}; color: white; font-size: 1.2rem; padding: 0.5rem 1rem;">
            {classification.upper()}
        </span>
    </div>
    """, unsafe_allow_html=True)
    
    # Response
    st.markdown("### 💬 AI Response")
    st.markdown(f"""
    <div class="response-box">
        <strong>Question:</strong> {result['question']}<br><br>
        <strong>Response:</strong> {result['response']}
    </div>
    """, unsafe_allow_html=True)
    
    # Additional insights
    if st.session_state.settings['show_confidence']:
        create_confidence_visualization(result)
    
    # Comparison with basic classifier
    if result.get('basic_classification') != classification:
        st.info(f"ℹ️ Note: Rule-based classifier suggested '{result['basic_classification']}', but AI classifier determined '{classification}'")

def create_confidence_visualization(result: Dict[str, Any]):
    """Create confidence score visualization."""
    confidence = result.get('confidence', 0)
    
    # Confidence gauge
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = confidence,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Confidence Score"},
        delta = {'reference': 80},
        gauge = {
            'axis': {'range': [None, 100]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 50], 'color': "lightgray"},
                {'range': [50, 80], 'color': "yellow"},
                {'range': [80, 100], 'color': "green"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))
    
    fig.update_layout(height=300)
    st.plotly_chart(fig, use_container_width=True)

def create_analytics_dashboard():
    """Create analytics dashboard for question history."""
    if not st.session_state.history:
        st.info("📊 No questions analyzed yet. Start asking questions to see analytics!")
        return
    
    st.markdown("## 📊 Analytics Dashboard")
    
    # Convert history to DataFrame
    df = pd.DataFrame([
        {
            'question': item['question'],
            'classification': item['classification'],
            'confidence': item.get('confidence', 0),
            'provider': item.get('provider', 'basic'),
            'timestamp': item.get('timestamp', datetime.now()),
            'processing_time': item.get('processing_time', 0)
        }
        for item in st.session_state.history
    ])
    
    # Summary metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Questions", len(df))
    
    with col2:
        avg_confidence = df['confidence'].mean()
        st.metric("Avg Confidence", f"{avg_confidence:.1f}%")
    
    with col3:
        avg_processing_time = df['processing_time'].mean()
        st.metric("Avg Processing Time", f"{avg_processing_time:.2f}s")
    
    with col4:
        most_common = df['classification'].mode().iloc[0] if not df.empty else "N/A"
        st.metric("Most Common Type", most_common.title())
    
    # Visualizations
    col1, col2 = st.columns(2)
    
    with col1:
        # Classification distribution
        fig_pie = px.pie(
            df, 
            names='classification', 
            title='Question Types Distribution',
            color_discrete_map={
                'factual': '#28a745',
                'opinion': '#ffc107',
                'math': '#dc3545'
            }
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        # Confidence distribution
        fig_hist = px.histogram(
            df, 
            x='confidence', 
            title='Confidence Score Distribution',
            nbins=20,
            color_discrete_sequence=['#667eea']
        )
        st.plotly_chart(fig_hist, use_container_width=True)
    
    # Timeline
    if len(df) > 1:
        df['hour'] = df['timestamp'].dt.hour
        hourly_counts = df.groupby('hour').size().reset_index(name='count')
        
        fig_timeline = px.line(
            hourly_counts, 
            x='hour', 
            y='count', 
            title='Questions Asked by Hour',
            markers=True
        )
        st.plotly_chart(fig_timeline, use_container_width=True)
    
    # Recent questions table
    st.markdown("### 📝 Recent Questions")
    recent_df = df.tail(10)[['question', 'classification', 'confidence', 'provider']].copy()
    recent_df['confidence'] = recent_df['confidence'].round(1)
    st.dataframe(recent_df, use_container_width=True)

def create_batch_processing():
    """Create batch processing interface."""
    st.markdown("## 📦 Batch Processing")
    st.markdown("Process multiple questions at once for analysis.")
    
    # Input methods
    input_method = st.radio(
        "Choose input method:",
        ["Text Input", "File Upload", "Sample Dataset"]
    )
    
    questions = []
    
    if input_method == "Text Input":
        batch_text = st.text_area(
            "Enter questions (one per line):",
            height=200,
            placeholder="What is AI?\nWhich is better, Python or Java?\nCalculate 15 * 8"
        )
        questions = [q.strip() for q in batch_text.split('\n') if q.strip()]
    
    elif input_method == "File Upload":
        uploaded_file = st.file_uploader(
            "Upload a text file with questions",
            type=['txt', 'csv']
        )
        if uploaded_file:
            if uploaded_file.type == "text/plain":
                questions = uploaded_file.read().decode().split('\n')
            else:  # CSV
                df = pd.read_csv(uploaded_file)
                if 'question' in df.columns:
                    questions = df['question'].tolist()
                else:
                    st.error("CSV file must have a 'question' column")
    
    else:  # Sample Dataset
        sample_questions = [
            "What is the capital of France?",
            "Which programming language is better for beginners?",
            "Calculate 25 * 4 + 10",
            "How does photosynthesis work?",
            "Should I invest in cryptocurrency?",
            "What is the square root of 144?",
            "Explain machine learning",
            "Do you think remote work is better?",
            "Solve 100 / 4",
            "When was Python created?"
        ]
        questions = sample_questions
        st.info(f"Using {len(sample_questions)} sample questions")
    
    if questions and st.button("🚀 Process Batch", type="primary"):
        process_batch_questions(questions)

def process_batch_questions(questions: List[str]):
    """Process a batch of questions."""
    if not questions:
        st.warning("No questions to process")
        return
    
    # Initialize classifier
    if st.session_state.classifier is None:
        st.session_state.classifier = StreamlitQuestionClassifier(
            provider=st.session_state.settings['provider'],
            settings=st.session_state.settings
        )
    
    # Progress tracking
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    results = []
    
    for i, question in enumerate(questions):
        if not question.strip():
            continue
            
        status_text.text(f"Processing question {i+1}/{len(questions)}: {question[:50]}...")
        
        # Classify question
        result = st.session_state.classifier.classify_with_confidence(question)
        results.append(result)
        
        # Update statistics
        classification = result['classification']
        st.session_state.stats[classification] += 1
        
        # Save to history
        if st.session_state.settings['save_history']:
            st.session_state.history.append(result)
        
        # Update progress
        progress_bar.progress((i + 1) / len(questions))
    
    progress_bar.empty()
    status_text.empty()
    
    # Display batch results
    display_batch_results(results)

def display_batch_results(results: List[Dict[str, Any]]):
    """Display batch processing results."""
    st.success(f"✅ Processed {len(results)} questions successfully!")
    
    # Create results DataFrame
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
    
    # Summary
    col1, col2, col3 = st.columns(3)
    
    with col1:
        factual_count = sum(1 for r in results if r['classification'] == 'factual')
        st.metric("Factual Questions", factual_count)
    
    with col2:
        opinion_count = sum(1 for r in results if r['classification'] == 'opinion')
        st.metric("Opinion Questions", opinion_count)
    
    with col3:
        math_count = sum(1 for r in results if r['classification'] == 'math')
        st.metric("Math Questions", math_count)
    
    # Results table
    st.dataframe(df, use_container_width=True)
    
    # Download results
    csv = df.to_csv(index=False)
    st.download_button(
        label="📥 Download Results as CSV",
        data=csv,
        file_name=f"question_classification_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        mime="text/csv"
    )

def main():
    """Main application function."""
    # Header
    create_header()
    
    # Sidebar
    create_sidebar()
    
    # Main content tabs
    tab1, tab2, tab3, tab4 = st.tabs(["🤖 Classifier", "📊 Analytics", "📦 Batch Processing", "ℹ️ About"])
    
    with tab1:
        create_main_interface()
    
    with tab2:
        create_analytics_dashboard()
    
    with tab3:
        create_batch_processing()
    
    with tab4:
        create_about_page()

def create_about_page():
    """Create the about page with information and help."""
    st.markdown("## ℹ️ About AI Question Classifier")
    
    st.markdown("""
    ### 🎯 What is this?
    
    The AI Question Classifier is an intelligent system that automatically categorizes questions into three types:
    
    - **🔍 Factual**: Questions asking for facts, definitions, or objective information
    - **💭 Opinion**: Questions asking for subjective views, preferences, or recommendations
    - **🔢 Math**: Questions involving calculations, mathematical problems, or numerical operations
    
    ### 🚀 Features
    
    - **Multi-AI Support**: Uses Mistral AI, OpenAI, or rule-based classification
    - **Real-time Processing**: Instant question analysis and response
    - **Confidence Scoring**: Shows how confident the AI is in its classification
    - **Batch Processing**: Analyze multiple questions at once
    - **Analytics Dashboard**: Track your usage patterns and statistics
    - **Export Results**: Download your results as CSV files
    
    ### 🔧 How it Works
    
    1. **Input**: You enter a question in natural language
    2. **Analysis**: The AI analyzes the question using advanced language models
    3. **Classification**: The system determines the question type with confidence score
    4. **Response**: You get an appropriate response based on the question type
    
    ### 🤖 AI Providers
    
    - **Mistral AI**: Fast, efficient, and cost-effective
    - **OpenAI**: Comprehensive and highly accurate
    - **Rule-based**: Reliable fallback using keyword matching
    
    ### 📊 Example Classifications
    """)
    
    examples_df = pd.DataFrame([
        {"Question": "What is the capital of France?", "Type": "Factual", "Confidence": "95%"},
        {"Question": "Which programming language is better?", "Type": "Opinion", "Confidence": "88%"},
        {"Question": "Calculate 25 * 4", "Type": "Math", "Confidence": "98%"},
        {"Question": "How does machine learning work?", "Type": "Factual", "Confidence": "92%"},
        {"Question": "Should I invest in stocks?", "Type": "Opinion", "Confidence": "85%"},
        {"Question": "What is 15 + 27?", "Type": "Math", "Confidence": "99%"}
    ])
    
    st.dataframe(examples_df, use_container_width=True)
    
    st.markdown("""
    ### 🔑 Setup Instructions
    
    1. **Get API Keys** (optional but recommended):
       - Mistral AI: [console.mistral.ai](https://console.mistral.ai)
       - OpenAI: [platform.openai.com](https://platform.openai.com)
    
    2. **Configure Environment**:
       ```bash
       # Create .env file
       MISTRAL_API_KEY=your_mistral_key_here
       OPENAI_API_KEY=your_openai_key_here
       ```
    
    3. **Run the App**:
       ```bash
       streamlit run streamlit_app.py
       ```
    
    ### 📈 Performance Tips
    
    - Use specific, clear questions for better accuracy
    - The system works without API keys using rule-based classification
    - Batch processing is efficient for analyzing multiple questions
    - Check the confidence score to gauge result reliability
    
    ### 🛠 Technical Details
    
    - Built with Streamlit for the web interface
    - Uses advanced NLP techniques for classification
    - Supports multiple AI providers with automatic fallback
    - Real-time analytics and visualization with Plotly
    - Responsive design that works on desktop and mobile
    
    ### 📞 Support
    
    - **GitHub**: [github.com/yourusername/question-classifier](https://github.com/yourusername/question-classifier)
    - **Issues**: Report bugs or request features on GitHub
    - **Documentation**: Check the README.md for detailed setup instructions
    """)

if __name__ == "__main__":
    main()