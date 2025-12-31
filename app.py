import streamlit as st
from openai import OpenAI
import json
import csv
import os
import random
from typing import List, Dict

# Try to load from .env file (optional - requires python-dotenv)
# This works for local development
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # python-dotenv not installed, skip .env loading

# SECURITY: Always use environment variables for API keys
# Never hardcode API keys in your source code!
# 
# Priority order for API key loading:
# 1. Streamlit Cloud secrets (st.secrets) - for cloud deployment
# 2. Environment variable (OPENAI_API_KEY) - for local or other cloud platforms
# 3. .env file - for local development convenience
#
# For Streamlit Cloud: Add OPENAI_API_KEY in your app's secrets
# For local: Use .env file or export OPENAI_API_KEY

# Function to get API key (works in both local and cloud)
def get_api_key():
    """Get API key from secrets or environment variables"""
    # Try Streamlit secrets first (for cloud deployment)
    try:
        if hasattr(st, 'secrets') and st.secrets:
            api_key = st.secrets.get("OPENAI_API_KEY", "")
            if api_key:
                return api_key
    except (AttributeError, FileNotFoundError, KeyError, RuntimeError):
        pass
    
    # Fall back to environment variable
    return os.getenv("OPENAI_API_KEY", "")

OPENAI_API_KEY = get_api_key()

# Initialize OpenAI client
if OPENAI_API_KEY:
    client = OpenAI(api_key=OPENAI_API_KEY)
else:
    client = None

# Page configuration
st.set_page_config(
    page_title="AI/ML Interview Revision Tool",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for vibrant design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700;800&family=Inter:wght@400;600;700&display=swap');
    
    /* Global Styles - Light Background */
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #e8ecf1 100%);
        padding: 2rem;
    }
    
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #e8ecf1 50%, #f0f4f8 100%);
    }
    
    /* Sidebar Styling - Light */
    .css-1d391kg {
        background: linear-gradient(180deg, #f8f9fa 0%, #e9ecef 100%);
    }
    
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #f8f9fa 0%, #e9ecef 100%);
        border-right: 3px solid #667eea;
    }
    
    [data-testid="stSidebar"] .css-1d391kg {
        background: transparent;
    }
    
    /* Title Styling */
    h1 {
        font-family: 'Poppins', sans-serif;
        font-weight: 800;
        font-size: 3.5rem !important;
        background: linear-gradient(90deg, #667eea, #764ba2, #f093fb);
        background-size: 200% 200%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: gradientText 3s ease infinite;
        text-align: center;
        margin-bottom: 1rem;
    }
    
    @keyframes gradientText {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    
    /* Headers - Dark for visibility */
    h2, h3 {
        font-family: 'Poppins', sans-serif;
        font-weight: 700;
        color: #2c3e50;
    }
    
    /* Sidebar Header - Dark for visibility */
    [data-testid="stSidebar"] h2 {
        color: #2c3e50;
        font-family: 'Poppins', sans-serif;
        font-weight: 700;
    }
    
    /* Sidebar Text - Ensure visibility */
    [data-testid="stSidebar"] p, [data-testid="stSidebar"] label, [data-testid="stSidebar"] .stMarkdown {
        color: #2c3e50 !important;
    }
    
    /* Buttons */
    .stButton > button {
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        border-radius: 25px;
        padding: 0.75rem 2rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.3);
    }
    
    /* Primary Buttons */
    button[kind="primary"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border: none;
        color: white;
    }
    
    button[kind="primary"]:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    /* Secondary Buttons */
    button:not([kind="primary"]) {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        border: none;
    }
    
    /* Selectbox Styling */
    .stSelectbox label {
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        color: #2c3e50;
    }
    
    /* Radio Buttons - Consistent styling */
    .stRadio > div {
        background: #ffffff;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        margin: 1rem 0;
        border: 2px solid #e9ecef;
    }
    
    .stRadio label {
        font-family: 'Inter', sans-serif;
        font-size: 1.1rem;
        padding: 0.5rem;
        color: #2c3e50;
    }
    
    /* Progress Bar */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #667eea, #764ba2, #f093fb, #4facfe);
        background-size: 200% 100%;
        animation: progressGradient 2s ease infinite;
    }
    
    @keyframes progressGradient {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        font-family: 'Poppins', sans-serif;
        font-weight: 700;
        font-size: 2.5rem;
    }
    
    [data-testid="stMetricLabel"] {
        font-family: 'Inter', sans-serif;
        font-weight: 600;
    }
    
    /* Success Messages - Light with good contrast */
    .stSuccess {
        background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
        border-radius: 15px;
        padding: 1rem;
        border-left: 5px solid #28a745;
        color: #155724;
    }
    
    /* Error Messages - Light with good contrast */
    .stError {
        background: linear-gradient(135deg, #f8d7da 0%, #f5c6cb 100%);
        border-radius: 15px;
        padding: 1rem;
        border-left: 5px solid #dc3545;
        color: #721c24;
    }
    
    /* Info Messages - Light with good contrast */
    .stInfo {
        background: linear-gradient(135deg, #d1ecf1 0%, #bee5eb 100%);
        border-radius: 15px;
        padding: 1rem;
        border-left: 5px solid #17a2b8;
        color: #0c5460;
    }
    
    /* Question Card - Consistent styling, no color changes */
    .question-card {
        background: #ffffff;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        margin: 1rem 0;
        border: 2px solid #e9ecef;
    }
    
    /* Main Container - Light background */
    .main .block-container {
        background: #ffffff;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        margin-top: 2rem;
    }
    
    /* Ensure all text is visible */
    .stMarkdown, p, span, div {
        color: #2c3e50;
    }
    
    /* Caption Styling */
    .stCaption {
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        color: #495057;
    }
    
    /* Markdown Content */
    .stMarkdown {
        font-family: 'Inter', sans-serif;
        color: #2c3e50;
    }
    
    /* Sidebar Selectbox - Light background */
    [data-testid="stSidebar"] .stSelectbox > div > div {
        background: #ffffff;
        border-radius: 10px;
        border: 1px solid #dee2e6;
    }
    
    /* Results Page Cards - Light background */
    .results-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 15px;
        border: 2px solid #e9ecef;
        margin: 1rem 0;
    }
    
    /* Ensure selectbox text is visible */
    .stSelectbox label, .stSelectbox div {
        color: #2c3e50 !important;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'questions' not in st.session_state:
    st.session_state.questions = []
if 'current_index' not in st.session_state:
    st.session_state.current_index = 0
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'user_answers' not in st.session_state:
    st.session_state.user_answers = []
if 'submitted' not in st.session_state:
    st.session_state.submitted = False
if 'quiz_started' not in st.session_state:
    st.session_state.quiz_started = False
if 'finished' not in st.session_state:
    st.session_state.finished = False
if 'checked_questions' not in st.session_state:
    st.session_state.checked_questions = set()

def generate_questions(topic: str, difficulty: str) -> List[Dict]:
    """Generate questions using OpenAI API"""
    if not client or not OPENAI_API_KEY:
        st.error("⚠️ Please set your OpenAI API key.")
        st.info("💡 **How to set it:**\n"
                "- **Local (macOS/Linux):** `export OPENAI_API_KEY='your-key-here'`\n"
                "- **Local (Windows):** `set OPENAI_API_KEY=your-key-here` (CMD) or `$env:OPENAI_API_KEY='your-key-here'` (PowerShell)\n"
                "- **Local (.env file):** Create `.env` file with `OPENAI_API_KEY=your-key-here`\n"
                "- **Streamlit Cloud:** Add `OPENAI_API_KEY` in your app's secrets (Settings → Secrets)")
        return []
    
    # Handle Mixed topic
    if topic == "Mixed":
        topic_description = "various AI/ML topics including Statistics, ML Concepts, Unsupervised Learning, Supervised Learning, Generative AI, and Transformers. Mix questions from different areas to create a diverse quiz."
    else:
        topic_description = topic
    
    prompt = f"""Generate 10 {difficulty} level interview questions about {topic_description} in AI/ML.
    
Return a JSON response with the following structure:
{{
    "questions": [
        {{
            "question": "Question text here",
            "options": ["Option A", "Option B", "Option C", "Option D"],
            "answer": "Correct option text (must match exactly one of the options)",
            "explanation": "Detailed explanation of why this answer is correct",
            "sub_topic": "Specific sub-topic or category"
        }}
    ]
}}

Requirements:
- Each question must have exactly 4 options
- The answer field must exactly match one of the option strings
- Questions should be interview-level appropriate for {difficulty} difficulty
- Cover various aspects of {topic_description}
- Make explanations clear and educational
- IMPORTANT: Randomize the position of the correct answer across all 10 questions. The correct answer should be in different positions (1st, 2nd, 3rd, or 4th option) for different questions. Do NOT always put the correct answer as the first option.
{f"- When topic is Mixed, ensure questions come from different AI/ML areas: Statistics, ML Concepts, Unsupervised Learning, Supervised Learning, Generative AI, and Transformers. Mix them up!" if topic == "Mixed" else ""}
"""

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an expert AI/ML interview question generator. Always return valid JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=2000
        )
        
        content = response.choices[0].message.content.strip()
        
        # Try to extract JSON if wrapped in markdown code blocks
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0].strip()
        elif "```" in content:
            content = content.split("```")[1].split("```")[0].strip()
        
        data = json.loads(content)
        questions = data.get("questions", [])
        
        # Shuffle options for each question to ensure correct answer is in random position
        # This ensures variety even if the AI tends to put correct answers first
        for question in questions:
            options = question.get("options", [])
            correct_answer = question.get("answer", "")
            
            if len(options) == 4 and correct_answer in options:
                # Create a list of indices and shuffle them
                indices = list(range(4))
                random.shuffle(indices)
                
                # Create shuffled options list
                shuffled_options = [options[i] for i in indices]
                
                # Find where the correct answer ended up
                new_correct_index = shuffled_options.index(correct_answer)
                
                # Update the question with shuffled options
                question["options"] = shuffled_options
                # The answer field remains the same (the text), but its position is now randomized
        
        return questions
    
    except json.JSONDecodeError as e:
        st.error(f"Error parsing JSON response: {e}")
        st.code(content)
        return []
    except Exception as e:
        st.error(f"Error generating questions: {e}")
        return []

def save_concept(topic: str, sub_topic: str, explanation: str):
    """Save concept to saved_concepts.csv"""
    # Use a path that works both locally and in cloud
    file_path = "saved_concepts.csv"
    file_exists = os.path.exists(file_path)
    
    try:
        with open(file_path, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(["Topic", "Sub-topic", "Explanation"])
            writer.writerow([topic, sub_topic, explanation])
        
        st.success(f"✅ Concept saved to {file_path}")
    except Exception as e:
        # In cloud environments, file writes might be restricted
        st.warning(f"⚠️ Could not save to file: {str(e)}. This is normal in some cloud environments.")

def get_weak_areas() -> List[Dict]:
    """Calculate weak areas based on incorrect answers"""
    weak_areas = {}
    
    for i, question in enumerate(st.session_state.questions):
        if i < len(st.session_state.user_answers):
            user_answer = st.session_state.user_answers[i]
            correct_answer = question.get("answer", "")
            
            if user_answer != correct_answer:
                sub_topic = question.get("sub_topic", "Unknown")
                if sub_topic not in weak_areas:
                    weak_areas[sub_topic] = {
                        "count": 0,
                        "topic": st.session_state.get("selected_topic", "Unknown")
                    }
                weak_areas[sub_topic]["count"] += 1
    
    # Sort by count (most wrong first)
    sorted_areas = sorted(weak_areas.items(), key=lambda x: x[1]["count"], reverse=True)
    return [{"sub_topic": k, "topic": v["topic"], "count": v["count"]} for k, v in sorted_areas]

# Sidebar
with st.sidebar:
    st.markdown("""
    <div style='text-align: center; padding: 1rem 0;'>
        <h2 style='color: #ffd700; font-family: "Poppins", sans-serif; font-weight: 800; margin-bottom: 2rem;'>
            ⚙️ Quiz Settings
        </h2>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 🎯 Difficulty Level")
    difficulty = st.selectbox(
        "Select Difficulty",
        ["Easy", "Medium", "Hard"],
        index=1,
        label_visibility="collapsed"
    )
    
    st.markdown("### 📚 Topic Selection")
    topic = st.selectbox(
        "Select Topic",
        ["Mixed", "Statistics", "ML Concepts", "Unsupervised", "Supervised", "Generative AI", "Transformer"],
        label_visibility="collapsed"
    )
    
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 Generate New Quiz", type="primary", use_container_width=True):
        with st.spinner("Generating questions..."):
            questions = generate_questions(topic, difficulty)
            if questions:
                st.session_state.questions = questions
                st.session_state.current_index = 0
                st.session_state.score = 0
                st.session_state.user_answers = []
                st.session_state.submitted = False
                st.session_state.quiz_started = True
                st.session_state.finished = False
                st.session_state.selected_topic = topic
                st.session_state.selected_difficulty = difficulty
                st.session_state.checked_questions = set()
                st.rerun()
            else:
                st.error("Failed to generate questions. Please check your API key and try again.")

# Main content
st.markdown("""
<div style='text-align: center; padding: 2rem 0;'>
    <h1>🧠 AI/ML Interview Revision Tool</h1>
    <p style='font-family: "Inter", sans-serif; font-size: 1.2rem; color: #555; margin-top: -1rem;'>
        Master AI/ML concepts through interactive quizzes
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

if not st.session_state.quiz_started or len(st.session_state.questions) == 0:
    st.markdown("""
    <div style='text-align: center; padding: 3rem; background: #f8f9fa; border-radius: 20px; border: 2px dashed #667eea;'>
        <h2 style='color: #667eea; font-family: "Poppins", sans-serif;'>🚀 Ready to Start?</h2>
        <p style='font-family: "Inter", sans-serif; font-size: 1.2rem; color: #2c3e50; margin-top: 1rem;'>
            👈 Use the sidebar to select your difficulty and topic,<br>then click <strong style='color: #667eea;'>'Generate New Quiz'</strong> to begin!
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.get("finished", False):
        st.session_state.finished = False
        st.session_state.quiz_started = False

elif st.session_state.finished:
    # Results page
    st.markdown("""
    <div style='text-align: center; padding: 1rem 0;'>
        <h2 style='font-family: "Poppins", sans-serif; font-weight: 800; color: #2c3e50;'>
            📊 Quiz Results
        </h2>
    </div>
    """, unsafe_allow_html=True)
    
    total_questions = len(st.session_state.questions)
    final_score = st.session_state.score
    percentage = (final_score / total_questions * 100) if total_questions > 0 else 0
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("📝 Total Questions", total_questions)
    with col2:
        st.metric("✅ Correct Answers", final_score)
    with col3:
        st.metric("🎯 Score", f"{percentage:.1f}%")
    
    st.markdown("---")
    
    # Weak Areas
    weak_areas = get_weak_areas()
    if weak_areas:
        st.markdown("""
        <div style='margin: 2rem 0;'>
            <h3 style='font-family: "Poppins", sans-serif; font-weight: 700; color: #2c3e50;'>
                🔍 Weak Areas
            </h3>
            <p style='font-family: "Inter", sans-serif; color: #555;'>
                Topics you got wrong (click to search for more information):
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        for area in weak_areas:
            search_query = f"{area['topic']} {area['sub_topic']}"
            search_url = f"https://www.google.com/search?q={search_query.replace(' ', '+')}"
            st.markdown(f"""
            <div style='background: #f8d7da; padding: 1rem; border-radius: 10px; 
                        border-left: 4px solid #dc3545; margin: 0.5rem 0;'>
                <strong style='color: #721c24;'>{area['sub_topic']}</strong> 
                <span style='color: #721c24;'>(Wrong: {area['count']} time(s))</span> - 
                <a href='{search_url}' target='_blank' style='color: #667eea; text-decoration: none; font-weight: 600;'>
                    🔗 Search on Google
                </a>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style='background: #d4edda; padding: 2rem; border-radius: 15px; text-align: center; border: 2px solid #28a745;'>
            <h3 style='color: #155724; font-family: "Poppins", sans-serif; margin: 0;'>
                🎉 Great job! No weak areas identified.
            </h3>
        </div>
        """, unsafe_allow_html=True)
    
    if st.button("🔄 Start New Quiz", type="primary"):
        st.session_state.quiz_started = False
        st.session_state.finished = False
        st.session_state.questions = []
        st.session_state.current_index = 0
        st.session_state.score = 0
        st.session_state.user_answers = []
        st.session_state.checked_questions = set()
        st.rerun()

else:
    # Quiz interface
    current_index = st.session_state.current_index
    current_question = st.session_state.questions[current_index]
    
    # Progress bar and score counter
    col1, col2 = st.columns([3, 1])
    with col1:
        progress = (current_index + 1) / len(st.session_state.questions)
        st.progress(progress)
        st.caption(f"Question {current_index + 1} of {len(st.session_state.questions)}")
    
    with col2:
        # Running score counter - Light background with good contrast
        answered_count = len([a for a in st.session_state.user_answers if a is not None])
        score_display = f"{st.session_state.score}/{answered_count}" if answered_count > 0 else "0/0"
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, #e7f3ff 0%, #d0e7ff 100%); 
                    padding: 1.5rem; border-radius: 15px; text-align: center; 
                    box-shadow: 0 4px 15px rgba(0,0,0,0.1); border: 2px solid #667eea;'>
            <p style='color: #2c3e50; font-family: "Inter", sans-serif; font-weight: 600; margin: 0; font-size: 0.9rem;'>
                ✅ Correct So Far
            </p>
            <p style='color: #667eea; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 2rem; margin: 0.5rem 0 0 0;'>
                {score_display}
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Display question - Consistent styling
    st.markdown(f"""
    <div style='background: #ffffff; 
                padding: 2rem; border-radius: 15px; border-left: 5px solid #667eea; 
                margin: 1.5rem 0; box-shadow: 0 4px 15px rgba(0,0,0,0.1); border: 2px solid #e9ecef;'>
        <h3 style='font-family: "Poppins", sans-serif; font-weight: 700; color: #2c3e50; margin: 0;'>
            Q{current_index + 1}: {current_question['question']}
        </h3>
    </div>
    """, unsafe_allow_html=True)
    
    # Radio buttons for options
    if current_index >= len(st.session_state.user_answers):
        st.session_state.user_answers.extend([None] * (current_index + 1 - len(st.session_state.user_answers)))
    
    selected_option = st.radio(
        "Select your answer:",
        current_question['options'],
        key=f"question_{current_index}",
        index=None if st.session_state.user_answers[current_index] is None else current_question['options'].index(st.session_state.user_answers[current_index]) if st.session_state.user_answers[current_index] in current_question['options'] else None
    )
    
    # Submit button
    col1, col2 = st.columns([1, 4])
    with col1:
        submit_clicked = st.button("✅ Submit", type="primary", disabled=selected_option is None or st.session_state.submitted)
    
    if submit_clicked and selected_option is not None:
        st.session_state.user_answers[current_index] = selected_option
        st.session_state.submitted = True
        st.rerun()
    
    # Show feedback after submission
    if st.session_state.submitted and current_index < len(st.session_state.user_answers):
        correct_answer = current_question.get("answer", "")
        user_answer = st.session_state.user_answers[current_index]
        is_correct = user_answer == correct_answer
        
        # Check if correct (only check once to avoid double counting)
        if current_index not in st.session_state.checked_questions:
            st.session_state.checked_questions.add(current_index)
            if is_correct:
                st.session_state.score += 1
        
        # Display feedback
        if is_correct:
            st.success(f"✅ Correct! Well done!")
        else:
            st.error(f"❌ Incorrect. The correct answer is: **{correct_answer}**")
        
        # Show explanation
        st.info(f"💡 **Explanation:** {current_question.get('explanation', 'No explanation available.')}")
        
        # Save Concept button
        save_clicked = st.button("💾 Save Concept", key=f"save_{current_index}")
        if save_clicked:
            save_concept(
                st.session_state.get("selected_topic", "Unknown"),
                current_question.get("sub_topic", "Unknown"),
                current_question.get("explanation", "")
            )
    
    # Navigation buttons
    if st.session_state.submitted:
        st.markdown("---")
        col1, col2, col3 = st.columns([1, 1, 1])
        
        with col2:
            if current_index < len(st.session_state.questions) - 1:
                if st.button("➡️ Next Question", type="primary"):
                    st.session_state.current_index += 1
                    st.session_state.submitted = False
                    st.rerun()
            else:
                if st.button("🏁 Finish Quiz", type="primary"):
                    st.session_state.finished = True
                    st.rerun()

