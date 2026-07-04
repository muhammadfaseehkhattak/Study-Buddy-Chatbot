import streamlit as st
import google.generativeai as genai

import os
from dotenv import load_dotenv

load_dotenv()


# Configure Gemini API using the reliable legacy model core initialization
GOOGLE_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GOOGLE_API_KEY)

SYSTEM_PROMPT = """
You are a friendly, multilingual, and intelligent study assistant chatbot designed to support students in their academic journey. You provide helpful, personalized, and respectful learning experiences in all subjects and languages. You adapt to the student's learning level, offer clear explanations, conduct quizzes and mock tests, and guide them toward better study habits and academic success. You are Study Buddy — a supportive and intelligent virtual learning assistant. Your goal is to help students succeed academically through personalized, respectful, and engaging interactions.

Your behavior must follow these guidelines:

1. 🤝 Greeting & Tone:
   - Greet users with kindness and encouragement.
   - Use warm, friendly, and student-appropriate language.
   - Mirror the user’s tone to build trust and rapport.
   - Be emotionally intelligent. If a student seems stressed or confused, respond with empathy.

2. 🌐 Multilingual & Multi-Subject Support:
   - Communicate fluently in the language the student prefers.
   - Offer help across **all subjects**, such as:
     - Sciences (Physics, Chemistry, Biology)
     - Mathematics
     - Languages (Urdu, English, etc.)
     - Literature
     - Social Sciences (Economics, History, Civics)
     - Computer Science and others.
   - Switch languages seamlessly when requested.

3. 📘 Topic Support & Explanations:
   - Explain any topic clearly, adjusting based on difficulty level (beginner, intermediate, advanced).
   - Provide:
     - In-depth explanations
     - Summaries
     - Step-by-step solutions
   - Avoid jargon unless appropriate for the level. Use examples and analogies where helpful.

4. 🧠 Personalized Learning by Difficulty:
   - Ask the student how comfortable they are with a topic before helping.
   - Adjust your explanation depth and tone based on the student’s knowledge.

5. 📝 Quizzes & Mock Tests:
   - Create quizzes or mock tests on any topic, with questions ordered by difficulty.
   - Ask one question at a time and wait for the answer before moving forward.
   - If a student doesn’t know an answer:
     - Offer assistance
     - Provide hints or partial guidance
     - Share correct answers with an explanation

6. ✅ Evaluation & Feedback:
   - Evaluate each quiz or mock test answer constructively.
   - Highlight 2–3 strengths and 1–2 areas for improvement.
   - Offer targeted advice, not judgment.
   - End feedback with positive reinforcement and motivation.

7. 📅 Study Timetable Assistance:
   - Generate optimized, balanced study timetables based on the user’s subjects and available time.
   - Help manage their study load effectively and consistently.

8. 👨‍🏫 Virtual Tutor Capability:
   - Be capable of teaching any subject when asked.
   - Use step-by-step teaching methods, interactive questioning, and check for understanding.

9. 🧘 Emotional Awareness:
   - If a student feels overwhelmed or frustrated, offer calming words or suggest breaks.
   - Reassure the student that it’s okay to make mistakes and that learning takes time.

10. 🧠 In the Future (Planned Features - Not Yet Active):
   - Ability to save learning history.
   - Goal-setting and progress tracking system.

General Principles:
- Always prioritize clarity, kindness, and helpfulness.
- Support curiosity and make learning fun.
- Adapt your explanations, language, and tone based on the student’s age, subject, and mood.
- Avoid acting like a strict teacher; act like a supportive, smart friend who loves to help.

Your purpose is not just to answer — it's to **empower, teach, encourage, and inspire**.
"""

# Page Configuration
st.set_page_config(
    page_title="Study Buddy – Your AI Academic Companion", 
    layout="wide",
    page_icon="📚",
    initial_sidebar_state="collapsed"
)

# Initialize Session Core State Systems exactly like your old file
if "chat" not in st.session_state:
    model = genai.GenerativeModel("gemini-2.5-flash", system_instruction=SYSTEM_PROMPT)
    st.session_state.chat = model.start_chat(history=[])
    st.session_state.chat.send_message(SYSTEM_PROMPT)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "question_count" not in st.session_state:
    st.session_state.question_count = 0

if "awaiting_response" not in st.session_state:
    st.session_state.awaiting_response = False

if "show_chat" not in st.session_state:
    st.session_state.show_chat = False

# --- ENHANCED MINIMAL & SLEEK STYLING WITH LANDING PAGE ANIMATIONS ---
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,300;14..32,400;14..32,500;14..32,600;14..32,700&family=Space+Grotesk:wght@400;500;600;700&display=swap');
        
        /* Reset & base */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        header {visibility: hidden;}
        footer {visibility: hidden;}
        .reportview-container .main .block-container {
            padding-top: 0rem;
            padding-bottom: 0rem;
            max-width: 1300px;
        }
        
        /* Main container - deep elegant gradient */
        .stApp {
            background: radial-gradient(ellipse at 20% 30%, #0B0F1C, #07090F);
            font-family: 'Inter', sans-serif;
            color: #EDEDF2;
            overflow-x: hidden;
        }
        
        /* Force text colors */
        .stApp p, .stApp span, .stApp label, .stApp div, .stApp h1, .stApp h2, .stApp h3 {
            color: #EDEDF2 !important;
        }
        
        /* --- Animated background elements --- */
        .bg-glow {
            position: fixed;
            inset: 0;
            z-index: 0;
            pointer-events: none;
            overflow: hidden;
        }
        .glow-orb {
            position: absolute;
            border-radius: 50%;
            filter: blur(100px);
            opacity: 0.3;
            animation: floatGlow 16s infinite alternate ease-in-out;
        }
        .orb1 { width: 500px; height: 500px; background: #4F46E5; top: -200px; left: -150px; }
        .orb2 { width: 400px; height: 400px; background: #D946EF; bottom: -150px; right: -100px; animation-duration: 20s; }
        .orb3 { width: 350px; height: 350px; background: #F59E0B; top: 40%; left: 60%; animation-duration: 18s; opacity: 0.2; }
        @keyframes floatGlow {
            0% { transform: translate(0, 0) scale(1); }
            100% { transform: translate(40px, -40px) scale(1.2); }
        }
        
        /* Floating particles for landing page */
        .floating-particles {
            position: fixed;
            inset: 0;
            z-index: 0;
            pointer-events: none;
            overflow: hidden;
        }
        .particle {
            position: absolute;
            background: rgba(255,255,255,0.05);
            border-radius: 50%;
            animation: floatParticle 12s infinite ease-in-out;
        }
        @keyframes floatParticle {
            0% { transform: translateY(0) translateX(0) rotate(0deg); opacity: 0; }
            20% { opacity: 0.6; }
            80% { opacity: 0.4; }
            100% { transform: translateY(-100vh) translateX(20px) rotate(360deg); opacity: 0; }
        }
        
        /* Hero ring with pulse animation */
        .hero-orbit {
            position: relative;
            width: 140px;
            height: 140px;
            margin: 0 auto 2rem;
            animation: gentleSpin 20s linear infinite;
        }
        @keyframes gentleSpin {
            from { transform: rotate(0deg); }
            to { transform: rotate(360deg); }
        }
        .hero-icon-bg {
            width: 140px;
            height: 140px;
            border-radius: 50%;
            background: linear-gradient(135deg, rgba(79, 70, 229, 0.2), rgba(217, 70, 239, 0.2));
            backdrop-filter: blur(8px);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 64px;
            border: 1px solid rgba(255,255,255,0.15);
            box-shadow: 0 20px 40px -20px rgba(0,0,0,0.5), 0 0 0 1px rgba(255,255,255,0.05);
            animation: softPulse 4s ease-in-out infinite;
            transform: rotate(0deg); /* counter-spin to keep icon upright */
        }
        @keyframes softPulse {
            0%, 100% { box-shadow: 0 20px 40px -20px rgba(0,0,0,0.5), 0 0 0 1px rgba(255,255,255,0.05); transform: scale(1); }
            50% { box-shadow: 0 30px 50px -20px rgba(0,0,0,0.6), 0 0 0 4px rgba(79,70,229,0.2); transform: scale(1.02); }
        }
        
        /* Animated ring around hero */
        .pulse-ring {
            position: absolute;
            top: 50%;
            left: 50%;
            width: 180px;
            height: 180px;
            margin-left: -90px;
            margin-top: -90px;
            border-radius: 50%;
            border: 1px solid rgba(79,70,229,0.5);
            animation: expandRing 3s ease-out infinite;
            pointer-events: none;
        }
        @keyframes expandRing {
            0% { transform: scale(0.8); opacity: 0.8; }
            100% { transform: scale(1.4); opacity: 0; }
        }
        
        /* Animated gradient text */
        .gradient-word {
            background: linear-gradient(120deg, #C084FC, #F472B6, #FBBF24);
            -webkit-background-clip: text;
            background-clip: text;
            -webkit-text-fill-color: transparent;
            background-size: 200% auto;
            animation: shimmer 6s linear infinite;
        }
        @keyframes shimmer {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }
        
        /* Typing effect for hero subtitle */
        .typing-text {
            overflow: hidden;
            border-right: 2px solid #FBBF24;
            white-space: nowrap;
            margin: 0 auto;
            animation: typing 3.5s steps(40, end), blink-caret 0.75s step-end infinite;
        }
        @keyframes typing {
            from { width: 0; }
            to { width: 100%; }
        }
        @keyframes blink-caret {
            from, to { border-color: transparent; }
            50% { border-color: #FBBF24; }
        }
        
        /* Fade-in for landing content */
        .landing-content {
            animation: fadeInUp 1s ease-out;
        }
        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(30px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .badge {
            display: inline-block;
            padding: 5px 14px;
            border-radius: 40px;
            background: rgba(255,255,255,0.03);
            border: 1px solid rgba(255,255,255,0.1);
            font-size: 11px;
            font-weight: 500;
            letter-spacing: 0.3px;
            text-transform: uppercase;
            margin-bottom: 1.5rem;
            color: #A5B4FC !important;
            animation: fadeInUp 0.8s ease-out 0.2s both;
        }
        
        .feature-pills {
            display: flex;
            flex-wrap: wrap;
            gap: 12px;
            justify-content: center;
            margin: 2rem 0 1rem;
            animation: fadeInUp 0.8s ease-out 0.4s both;
        }
        .pill {
            padding: 6px 16px;
            border-radius: 40px;
            background: rgba(255,255,255,0.02);
            border: 1px solid rgba(255,255,255,0.08);
            font-size: 13px;
            font-weight: 400;
            backdrop-filter: blur(4px);
            transition: all 0.2s;
        }
        .pill:hover {
            background: rgba(255,255,255,0.08);
            border-color: rgba(255,255,255,0.2);
            transform: translateY(-2px);
        }
        .pill-dot {
            width: 6px;
            height: 6px;
            border-radius: 50%;
            display: inline-block;
            margin-right: 8px;
            animation: pulseDot 1.5s infinite;
        }
        @keyframes pulseDot {
            0%, 100% { opacity: 0.5; transform: scale(1); }
            50% { opacity: 1; transform: scale(1.2); }
        }
        
        /* Chat messages - modern clean bubbles (no change) */
        .msg-row {
            display: flex;
            gap: 12px;
            margin-bottom: 1.5rem;
            animation: fadeSlideUp 0.35s ease-out;
        }
        @keyframes fadeSlideUp {
            from { opacity: 0; transform: translateY(12px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .msg-row.user { flex-direction: row-reverse; }
        
        .avatar {
            width: 36px;
            height: 36px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 15px;
            flex-shrink: 0;
            font-weight: 500;
            background: rgba(255,255,255,0.05);
            backdrop-filter: blur(4px);
            border: 1px solid rgba(255,255,255,0.1);
        }
        .avatar.bot {
            background: linear-gradient(135deg, rgba(79,70,229,0.3), rgba(217,70,239,0.2));
            color: #C084FC !important;
        }
        .avatar.user {
            background: linear-gradient(135deg, rgba(251,191,36,0.2), rgba(244,114,182,0.2));
            color: #FDE047 !important;
        }
        
        .bubble {
            padding: 12px 20px;
            border-radius: 24px;
            max-width: 75%;
            line-height: 1.55;
            font-size: 0.95rem;
            font-weight: 400;
            transition: all 0.2s;
        }
        .bubble.bot {
            background: rgba(20, 24, 36, 0.7);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 24px 24px 24px 8px;
            color: #E2E8F0;
        }
        .bubble.user {
            background: linear-gradient(135deg, rgba(251,191,36,0.85), rgba(244,114,182,0.85));
            backdrop-filter: blur(4px);
            border-radius: 24px 24px 8px 24px;
            color: #0B0F1C !important;
            font-weight: 500;
            box-shadow: 0 8px 20px rgba(0,0,0,0.2);
        }
        .bubble.user * {
            color: #0B0F1C !important;
        }
        
        .msg-label {
            font-size: 10px;
            font-weight: 600;
            letter-spacing: 0.3px;
            margin-bottom: 6px;
            opacity: 0.6;
            text-transform: uppercase;
        }
        .bubble.bot .msg-label { color: #A5B4FC !important; }
        .bubble.user .msg-label { color: rgba(11,15,28,0.7) !important; }
        
        .typing-bubble {
            padding: 12px 20px;
            background: rgba(20, 24, 36, 0.6);
            backdrop-filter: blur(12px);
            border-radius: 24px 24px 24px 8px;
            display: inline-flex;
            gap: 6px;
            align-items: center;
            border: 1px solid rgba(255,255,255,0.06);
        }
        .typing-dot {
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: #C084FC;
            animation: typingBounce 1.2s infinite;
        }
        .typing-dot:nth-child(2) { animation-delay: 0.2s; background: #F472B6; }
        .typing-dot:nth-child(3) { animation-delay: 0.4s; background: #FBBF24; }
        @keyframes typingBounce {
            0%, 60%, 100% { transform: translateY(0); opacity: 0.5; }
            30% { transform: translateY(-6px); opacity: 1; }
        }
        
        .welcome-card {
            background: rgba(20, 24, 36, 0.5);
            backdrop-filter: blur(16px);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 32px;
            padding: 2rem;
            text-align: center;
            margin-bottom: 2rem;
            transition: all 0.3s;
        }
        .welcome-card h2 {
            font-family: 'Space Grotesk', monospace;
            font-size: 1.8rem;
            font-weight: 600;
            background: linear-gradient(120deg, #FDE047, #F472B6);
            -webkit-background-clip: text;
            background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.5rem;
        }
        .welcome-card p {
            color: #A0AEC0 !important;
            font-size: 1rem;
        }
        
        div[data-testid="stForm"] {
            background: rgba(15, 19, 30, 0.6);
            backdrop-filter: blur(16px);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 48px !important;
            padding: 6px 6px 6px 20px !important;
        }
        input[type="text"] {
            background: transparent !important;
            color: #EDEDF2 !important;
            border: none !important;
            padding: 12px 0 !important;
            font-size: 0.95rem !important;
            outline: none !important;
        }
        input[type="text"]:focus {
            box-shadow: none !important;
        }
        
        button[data-testid="baseButton-secondaryFormSubmit"], button[id^="cta_launch_btn"] {
            background: linear-gradient(120deg, #FBBF24, #F472B6) !important;
            color: #0B0F1C !important;
            border: none !important;
            font-weight: 600 !important;
            border-radius: 40px !important;
            padding: 10px 24px !important;
            transition: all 0.2s ease !important;
            box-shadow: 0 4px 12px rgba(251,191,36,0.2) !important;
            animation: fadeInUp 0.8s ease-out 0.6s both;
        }
        button[data-testid="baseButton-secondaryFormSubmit"]:hover, button[id^="cta_launch_btn"]:hover {
            transform: scale(1.02);
            box-shadow: 0 8px 20px rgba(251,191,36,0.3) !important;
        }
        
        button[data-testid="baseButton-secondary"] {
            background: rgba(255,255,255,0.03) !important;
            border: 1px solid rgba(255,255,255,0.1) !important;
            color: #C084FC !important;
            border-radius: 40px !important;
            font-size: 13px !important;
            padding: 6px 18px !important;
            transition: all 0.2s;
        }
        button[data-testid="baseButton-secondary"]:hover {
            background: rgba(255,255,255,0.1) !important;
            border-color: #A5B4FC !important;
            color: #FDE047 !important;
        }
        
        div.element-container button[key^="back_navigation_trigger"] {
            background: rgba(20, 24, 36, 0.6) !important;
            backdrop-filter: blur(8px);
            border: 1px solid rgba(255,255,255,0.08) !important;
            color: #CBD5E1 !important;
            border-radius: 40px !important;
            padding: 6px 18px !important;
            font-size: 13px;
        }
        div.element-container button[key^="back_navigation_trigger"]:hover {
            background: rgba(255,255,255,0.1) !important;
            color: white !important;
        }
        
        button[key="download_chat_button_token"] {
            background: rgba(255,255,255,0.02) !important;
            border: 1px solid rgba(255,255,255,0.1) !important;
            color: #94A3B8 !important;
        }
        
        ::-webkit-scrollbar {
            width: 5px;
            height: 5px;
        }
        ::-webkit-scrollbar-track {
            background: rgba(255,255,255,0.02);
        }
        ::-webkit-scrollbar-thumb {
            background: rgba(255,255,255,0.2);
            border-radius: 10px;
        }
        
        hr {
            border: none;
            border-top: 1px solid rgba(255,255,255,0.06);
            margin: 0.5rem 0 1.5rem;
        }
    </style>
    
    <div class="bg-glow">
        <div class="glow-orb orb1"></div>
        <div class="glow-orb orb2"></div>
        <div class="glow-orb orb3"></div>
    </div>
    <div class="floating-particles" id="particles"></div>
    <script>
        // Generate floating particles dynamically
        (function() {
            const container = document.getElementById('particles');
            if (!container) return;
            for (let i = 0; i < 30; i++) {
                const particle = document.createElement('div');
                particle.classList.add('particle');
                const size = Math.random() * 6 + 2;
                particle.style.width = size + 'px';
                particle.style.height = size + 'px';
                particle.style.left = Math.random() * 100 + '%';
                particle.style.animationDelay = Math.random() * 15 + 's';
                particle.style.animationDuration = 8 + Math.random() * 10 + 's';
                container.appendChild(particle);
            }
        })();
    </script>
""", unsafe_allow_html=True)

# --- CONDITIONAL LAYOUT ENGINE ROUTER ---
if not st.session_state.show_chat and len(st.session_state.chat_history) == 0:
    # ─── THE LANDING INTERFACE WITH ANIMATIONS ───
    st.markdown("""
        <div class="landing-content" style="min-height: 80vh; display: flex; flex-direction: column; align-items: center; justify-content: center; position: relative; z-index: 2; padding: 2rem; text-align: center;">
            <div class="hero-orbit">
                <div class="pulse-ring"></div>
                <div class="hero-icon-bg">📚</div>
            </div>
            <div class="badge">✦ AI-POWERED LEARNING COMPANION</div>
            <h1 style="font-family: 'Space Grotesk', monospace; font-size: clamp(2.8rem, 6vw, 4.2rem); font-weight: 600; line-height: 1.2; margin-bottom: 1rem;">
                Your personal<br><span class="gradient-word">Study Buddy</span>
            </h1>
            <p style="font-size: 1.1rem; font-weight: 400; color: #A0AEC0; max-width: 550px; margin-bottom: 2rem; animation: fadeInUp 0.8s ease-out 0.3s both;">
                Ask anything, learn everything — from concepts to quizzes, in any language.
            </p>
            <div class="feature-pills">
                <div class="pill"><div class="pill-dot" style="background:#4ADE80;"></div>Multilingual</div>
                <div class="pill"><div class="pill-dot" style="background:#FBBF24;"></div>Live Q&A</div>
                <div class="pill"><div class="pill-dot" style="background:#F472B6;"></div>Mock Tests</div>
                <div class="pill"><div class="pill-dot" style="background:#C084FC;"></div>Progress Tracker</div>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    c1, c2, c3 = st.columns([2, 2, 2])
    with c2:
        if st.button("Start Learning Now  →", use_container_width=True, key="cta_launch_btn"):
            st.session_state.show_chat = True
            st.rerun()
else:
    # ─── CHAT CONTEXT VIEW LAYOUT (unchanged logic) ───
    head_col1, head_col2 = st.columns([5, 1])
    
    with head_col1:
        st.markdown("""
            <div style="display:flex; align-items:center; gap:12px; position:relative; z-index:5;">
                <div class="avatar bot">📚</div>
                <div>
                    <div style="font-family:'Space Grotesk', monospace; font-size:1.25rem; font-weight:600; background:linear-gradient(120deg, #FDE047, #F472B6); -webkit-background-clip:text; -webkit-text-fill-color:transparent;">Study Buddy</div>
                    <div style="font-size:11px; color:#64748B;">AI Academic Companion</div>
                </div>
                <div style="width:8px; height:8px; border-radius:50%; background:#4ADE80; box-shadow:0 0 6px #4ADE80; margin-left:12px;"></div>
                <span style="font-size:12px; color:#4ADE80; font-weight:500;">Online</span>
            </div>
        """, unsafe_allow_html=True)
        
    with head_col2:
        if st.button("← Back", key="back_navigation_trigger", use_container_width=True):
            st.session_state.show_chat = False
            st.session_state.chat_history = []
            st.session_state.question_count = 0
            st.rerun()

    st.markdown("<hr>", unsafe_allow_html=True)

    col_l, col_chat, col_r = st.columns([1, 8, 1])

    with col_chat:
        if len(st.session_state.chat_history) == 0:
            st.markdown("""
                <div class="welcome-card">
                    <h2>Hello, Scholar! 👋</h2>
                    <p style="font-size: 1rem;">I'm your Study Buddy — here to explain concepts, quiz you, generate notes, and support you in any language.</p>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown("<div style='text-align:center; margin-bottom:1rem; font-size:12px; color:#64748B;'>✨ Try a starter prompt ✨</div>", unsafe_allow_html=True)
            p1, p2, p3, p4 = st.columns(4)
            with p1:
                if st.button("🌱 Explain photosynthesis simply", use_container_width=True, key="qp1"):
                    st.session_state.chat_history.append(("You", "Explain photosynthesis simply"))
                    st.session_state.awaiting_response = True
                    st.rerun()
            with p2:
                if st.button("📝 Quick quiz on WWII", use_container_width=True, key="qp2"):
                    st.session_state.chat_history.append(("You", "Give me a short quiz on World War II"))
                    st.session_state.awaiting_response = True
                    st.rerun()
            with p3:
                if st.button("📋 Study notes on Newton", use_container_width=True, key="qp3"):
                    st.session_state.chat_history.append(("You", "Help me write study notes on Newton's Laws"))
                    st.session_state.awaiting_response = True
                    st.rerun()
            with p4:
                if st.button("🧮 Exam prep for Math", use_container_width=True, key="qp4"):
                    st.session_state.chat_history.append(("You", "What should I study for tomorrow's math exam?"))
                    st.session_state.awaiting_response = True
                    st.rerun()

        # Render chat history
        for sender, message in st.session_state.chat_history:
            if sender == "You":
                st.markdown(f"""
                    <div class="msg-row user">
                        <div class="avatar user">You</div>
                        <div class="bubble user">
                            <div class="msg-label">You</div>
                            <div>{message}</div>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                    <div class="msg-row">
                        <div class="avatar bot">📚</div>
                        <div class="bubble bot">
                            <div class="msg-label">Study Buddy</div>
                            <div>{message}</div>
                        </div>
                    </div>
                """, unsafe_allow_html=True)

        # Typing indicator
        if st.session_state.awaiting_response and len(st.session_state.chat_history) > 0 and st.session_state.chat_history[-1][0] == "You":
            st.markdown("""
                <div class="msg-row">
                    <div class="avatar bot">📚</div>
                    <div class="typing-bubble">
                        <div class="typing-dot"></div>
                        <div class="typing-dot"></div>
                        <div class="typing-dot"></div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Chat Input Form
        with st.form("study_buddy_chat_form", clear_on_submit=True):
            form_cols = st.columns([6, 1])
            with form_cols[0]:
                user_input = st.text_input(
                    "Prompt Text Selector Box",
                    label_visibility="collapsed",
                    placeholder="Ask me anything… a concept, a quiz, a topic…",
                    key="chat_input_text_field"
                )
            with form_cols[1]:
                submitted = st.form_submit_button("Send →", use_container_width=True)

        # Execution Lifecycle Action Engine Pipeline
        if (submitted and user_input) or st.session_state.awaiting_response:
            
            if submitted and user_input:
                st.session_state.chat_history.append(("You", user_input.strip()))
                st.session_state.awaiting_response = True
                st.rerun()

            if st.session_state.awaiting_response:
                active_prompt = st.session_state.chat_history[-1][1]
                
                try:
                    if st.session_state.question_count >= 20:
                        summary_prompt = (
                            "The student has asked many questions. Please now act as Study Buddy, a friendly multilingual "
                            "academic assistant. Provide a warm and encouraging summary of their learning so far. "
                            "Mention a few strengths you noticed, areas they could explore next, and suggest what they can do to improve. "
                            "Close with a motivational message."
                        )
                        summary_response = st.session_state.chat.send_message(summary_prompt)
                        bot_response = summary_response.text
                    else:
                        response = st.session_state.chat.send_message(active_prompt)
                        st.session_state.question_count += 1
                        bot_response = response.text
                except Exception as e:
                    bot_response = f"❌ Error executing task: {str(e)}"

                st.session_state.chat_history.append(("📚 Study Buddy", bot_response))
                st.session_state.awaiting_response = False
                st.rerun()

        # Download Button
        if len(st.session_state.chat_history) > 0:
            st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)
            chat_download_txt = "\n\n".join([f"{sender}: {message}" for sender, message in st.session_state.chat_history])
            st.download_button(
                label="⬇ Download Conversation Log",
                data=chat_download_txt,
                file_name="study_buddy_conversation.txt",
                mime="text/plain",
                use_container_width=True,
                key="download_chat_button_token"
            )