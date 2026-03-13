import streamlit as st
import os
from dotenv import load_dotenv
from core import get_structured_summary

# Load environment variables
load_dotenv()

# ---------- CONFIGURATION ----------
st.set_page_config(
    page_title="StarCine | AI Summarizer",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
    .main {
        background-color: #f4f7f6;
    }
    .header-title {
        font-family: 'Inter', sans-serif;
        color: #1a1a2e;
        text-align: center;
        margin-top: 2rem;
        margin-bottom: 0.5rem;
    }
    .header-subtitle {
        color: #6b7280;
        text-align: center;
        margin-bottom: 3rem;
        font-size: 1.1rem;
    }
    .stTextArea textarea {
        border-radius: 12px;
        border: 1px solid #e5e7eb;
        padding: 15px;
        font-size: 1rem;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    }
    .stButton>button {
        background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%);
        color: white;
        border-radius: 12px;
        border: none;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px -1px rgba(99, 102, 241, 0.4);
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(99, 102, 241, 0.5);
    }
    .result-card {
        background: #0f172a;
        color: #f8fafc;
        border-radius: 16px;
        padding: 2rem;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.4);
        margin-top: 2rem;
    }
    .result-card, .result-card * {
        color: #f8fafc !important;
    }
    .result-title {
        color: #e2e8f0;
        font-size: 1.5rem;
        font-weight: 700;
        margin-bottom: 1rem;
        border-bottom: 2px solid rgba(226, 232, 240, 0.2);
        padding-bottom: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# ---------- CONFIG ----------
# Load the API key from the environment (from .env or real env vars)
env_api_key = os.getenv("MISTRAL_API_KEY", "")

# ---------- MAIN INTERFACE ----------
st.markdown("<h1 class='header-title'>✨ StarCine AI Summarizer</h1>", unsafe_allow_html=True)
st.markdown("<p class='header-subtitle'>Transform unstructured paragraphs into intelligent, structured insights.</p>", unsafe_allow_html=True)

if not env_api_key:
    st.warning("⚠️ No API key found. Please add MISTRAL_API_KEY to your .env file (or environment).")

st.markdown("---")

col_spacer1, col_main, col_spacer2 = st.columns([1, 8, 1])

with col_main:
    user_input = st.text_area(
        label="Input Text",
        placeholder="Paste your paragraph or article here to begin analysis...",
        height=250,
        label_visibility="collapsed"
    )
    
    col_btn_spacer1, col_btn, col_btn_spacer2 = st.columns([1, 2, 1])
    with col_btn:
        analyze_btn = st.button("Analyze & Summarize 🚀", use_container_width=True)

# ---------- LOGIC & RESULTS ----------
if analyze_btn:
    if not env_api_key:
        st.error("Please add MISTRAL_API_KEY to your .env file before proceeding.")
    elif not user_input.strip():
        st.error("Please enter some text to analyze.")
    else:
        with st.spinner("🧠 Sending to AI assistant for analysis..."):
            try:
                result = get_structured_summary(text=user_input, api_key=env_api_key)

                # Render structured result
                st.markdown("<div class='result-card'>", unsafe_allow_html=True)

                # Title & Sentiment Row
                col_title, col_sentiment = st.columns([3, 1])
                with col_title:
                    st.markdown(f"<div class='result-title'>📄 {result.get('title', 'Analysis Result')}</div>", unsafe_allow_html=True)
                with col_sentiment:
                    sentiment = result.get('sentiment', 'Neutral')
                    if "positive" in sentiment.lower() or "good" in sentiment.lower():
                        st.success(f"**Sentiment:** {sentiment} 🌟")
                    elif "negative" in sentiment.lower() or "bad" in sentiment.lower():
                        st.error(f"**Sentiment:** {sentiment} ⚠️")
                    else:
                        st.info(f"**Sentiment:** {sentiment} 📊")

                st.markdown("### 🔧 Structured Output")
                st.json(result)

                st.markdown("</div>", unsafe_allow_html=True)

                # Success balloons
                st.balloons()

            except Exception as e:
                st.error(f"❌ Analysis failed: {str(e)}")
                
                # Key Points
                st.markdown("### 🔑 Key Takeaways")
                for point in result.get('key_points', []):
                    st.markdown(f"<div class='key-point-item'>• {point}</div>", unsafe_allow_html=True)
                
                st.markdown("</div>", unsafe_allow_html=True)
                
                # Success balloons
                st.balloons()
                
            except Exception as e:
                st.error(f"❌ Analysis failed: {str(e)}")