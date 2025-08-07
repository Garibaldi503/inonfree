import streamlit as st
import random
from datetime import datetime

# Page setup
st.set_page_config(page_title="IN vs ON Business Checker", layout="centered")

# Inject custom CSS for gold & navy branding
st.markdown("""
    <style>
        body {
            background-color: #ffffff;
        }
        h1 {
            color: #005b96;
        }
        h2 {
            color: #0072c6;
        }
        .stButton>button, .stDownloadButton>button {
            background-color: #FFD700 !important;
            color: black !important;
            font-weight: bold;
        }
        .stTextInput>div>div>input {
            border: 2px solid #005b96;
        }
    </style>
""", unsafe_allow_html=True)

# Title and intro
st.title("🔍 Are You Working *IN* or *ON* Your Business?")
st.markdown("Answer 10 quick questions to see where you stand")

# Question pool
questions_pool = [
    "How often do you step away to work on long-term planning?",
    "Do you have systems and processes that run independently of you?",
    "Do you track business KPIs and use them to drive strategy?",
    "Does your team solve problems without your involvement?",
    "Do you regularly invest in training and team development?",
    "How often do you work ON new revenue opportunities or markets?",
    "Do you delegate daily tasks and focus on growth?",
    "Can your business operate efficiently when you're on leave?",
    "Do you have a clear 6–12 month growth strategy?",
    "How much time do you spend analyzing profitability by product or service?",
    "Do you step in daily to manage operational crises?",
    "Do you have automation or tools in place to reduce manual work?",
]

# Persist 10 random questions across reruns
if "selected_questions" not in st.session_state:
    st.session_state.selected_questions = random.sample(questions_pool, 10)
selected_questions = st.session_state.selected_questions

# Inputs
user_name = st.text_input("🧑 Your Name")
user_email = st.text_input("📧 Your Email")

st.subheader("📝 Self-Assessment (0 = Never, 10 = Always)")
if "responses" not in st.session_state:
    st.session_state.responses = [0] * 10

for i, q in enumerate(selected_questions):
    st.session_state.responses[i] = st.slider(
        f"{i+1}. {q}",
        0,
        10,
        value=st.session_state.responses[i],
        key=f"slider_{i}"
    )

accepted_terms = st.checkbox("✅ I agree to the T&C's available on request for Free AI Solutions")

# Process and generate report
if st.button("📁 Generate My Report"):
    if not user_name or not user_email:
        st.error("Please enter your name and email.")
    elif not accepted_terms:
        st.warning("You must accept the terms to generate your report.")
    else:
        total_score = sum(st.session_state.responses)

        if total_score <= 40:
            tier = "Working IN your business"
            advice = "You're stuck in daily operations. Time to step back and create space for strategy."
        elif total_score <= 70:
            tier = "Balancing IN and ON"
            advice = "You’re trying to shift gears, but still firefighting. Focus on systems and delegation."
        else:
            tier = "Working ON your business"
            advice = "Great job! Keep building scalable systems and empowering your team."

        st.subheader("📊 Your Results")
        st.metric("Total Score", f"{total_score} / 100")
        st.success(f"Tier: {tier}")
        st.markdown(f"**Advice:** {advice}")

        st.markdown("---")
        st.subheader("💡 Why Work *ON* Your Business in a Declining Economy")
        st.markdown("""
        - ✅ Improved cash flow and control  
        - ✅ Strategic thinking leads to resilience  
        - ✅ Reduced owner-dependency  
        - ✅ Better use of people and systems  
        - ✅ Smarter inventory and pricing decisions  
        - ✅ Competitive advantage when others shrink  
        """)

        report_lines = [
            f"IN vs ON Business Report",
            f"Name: {user_name}",
            f"Email: {user_email}",
            f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"Score: {total_score} / 100",
            f"Tier: {tier}",
            f"Advice: {advice}",
            "",
            "Detailed Responses:"
        ]
        report_lines += [
            f"{i+1}. {q} - Score: {s}"
            for i, (q, s) in enumerate(zip(selected_questions, st.session_state.responses))
        ]
        report_lines += [
            "",
            "To receive your FREE AI Solutions (T&Cs apply available on request), email this report to:",
            "📧 promotions@realanalytics101.co.za"
        ]

        report_text = "\n".join(report_lines)
        filename = f"{user_name.replace(' ', '_')}_INvsON_Report.txt"

        st.download_button(
            label="📥 Download My Report",
            data=report_text,
            file_name=filename,
            mime="text/plain"
        )

        st.info("Once downloaded, please email your report to **promotions@realanalytics101.co.za**.")
