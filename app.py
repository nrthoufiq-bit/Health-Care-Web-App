"""
Healthcare Chatbot - Streamlit Web Version
Converted from TKinter desktop app for cloud deployment
"""

import streamlit as st
from bot import getresponse, get_pridected_value, get_diesese_practions

# Page config
st.set_page_config(
    page_title="Healthcare Chatbot",
    page_icon="🏥",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #2E86AB;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #555;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stChatMessage {
        background-color: #f0f2f6;
        border-radius: 10px;
        padding: 10px;
        margin: 5px 0;
    }
    .symptom-box {
        background-color: #e8f4f8;
        border-left: 4px solid #2E86AB;
        padding: 15px;
        margin: 10px 0;
        border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "user_name" not in st.session_state:
    st.session_state.user_name = None
if "awaiting_questions" not in st.session_state:
    st.session_state.awaiting_questions = []
if "awaiting_days" not in st.session_state:
    st.session_state.awaiting_days = False
if "outputs" not in st.session_state:
    st.session_state.outputs = []
if "days" not in st.session_state:
    st.session_state.days = 0

# Header
st.markdown('<h1 class="main-header">🏥 Healthcare Chatbot</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">AI-powered symptom analysis and disease prediction</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("About")
    st.info("""
    **Healthcare Chatbot** uses machine learning and natural language processing 
    to help predict possible diseases based on your symptoms.
    
    **How to use:**
    1. Enter your name
    2. Describe your symptoms
    3. Answer follow-up questions
    4. Get disease predictions and precautions
    
    ⚠️ **Disclaimer:** This is for educational purposes only. 
    Always consult a healthcare professional for medical advice.
    """)
    
    st.header("Example Symptoms")
    st.markdown("""
    - fever, cold, cough
    - headache, dizziness
    - stomach_pain
    - nausea, vomiting
    - fatigue, weakness
    - skin_rash, itching
    - chest_pain
    - joint_pain
    
    *Use underscores for multi-word symptoms*
    """)
    
    if st.button("🔄 Reset Chat"):
        st.session_state.messages = []
        st.session_state.user_name = None
        st.session_state.awaiting_questions = []
        st.session_state.awaiting_days = False
        st.session_state.outputs = []
        st.session_state.days = 0
        st.rerun()

# Get user name first
if st.session_state.user_name is None:
    st.markdown("### Welcome! Please enter your name to begin")
    name_input = st.text_input("Your Name:", key="name_input", placeholder="Enter at least 2 characters")
    
    if st.button("Start Chat") or (name_input and len(name_input) >= 2):
        if len(name_input) >= 2:
            st.session_state.user_name = name_input.strip()
            first_name = st.session_state.user_name.split()[0]
            welcome_msg = f"""Hey! {first_name}, Are you not feeling well? 

Please tell me what symptoms you're experiencing. Here are some examples:
- fever, cold, cough
- headache, stomach_pain
- abdominal_pain, dehydration
- swelling, acidity
- internal_itching, sneezing
- vomiting, anxiety

**Note:** Please use underscore ( _ ) in place of spacing in symptom names.
"""
            st.session_state.messages.append({"role": "assistant", "content": welcome_msg})
            st.rerun()
        else:
            st.error("Please enter at least 2 characters for your name.")
else:
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Handle awaiting questions
    if st.session_state.awaiting_days:
        days_input = st.text_input("How many days have you been suffering?", key="days_input")
        if st.button("Submit Days") and days_input:
            if days_input.isnumeric() and int(days_input) > 0:
                st.session_state.days = int(days_input)
                st.session_state.messages.append({"role": "user", "content": f"Since {days_input} days"})
                st.session_state.awaiting_days = False
                st.rerun()
            else:
                st.error("Please enter a valid number of days.")
    
    elif st.session_state.awaiting_questions:
        current_symptom = st.session_state.awaiting_questions[0]
        st.markdown(f"### Are you suffering from **{current_symptom}**?")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("✅ Yes", key=f"yes_{current_symptom}"):
                st.session_state.outputs.append(current_symptom)
                st.session_state.messages.append({"role": "user", "content": f"{current_symptom}: Yes"})
                st.session_state.awaiting_questions.pop(0)
                st.rerun()
        with col2:
            if st.button("❌ No", key=f"no_{current_symptom}"):
                st.session_state.messages.append({"role": "user", "content": f"{current_symptom}: No"})
                st.session_state.awaiting_questions.pop(0)
                st.rerun()
        
        # Process final results when all questions answered
        if len(st.session_state.awaiting_questions) == 0 and len(st.session_state.outputs) > 0:
            # Generate prediction
            msg = "You may also have diseases like:\n\n"
            for i, symptom in enumerate(st.session_state.outputs, 1):
                msg += f"{i}. {symptom}\n"
            msg += "\n"
            
            # Check days
            if st.session_state.days > 10:
                msg += "⚠️ **Warning:** You've been suffering for more than 10 days. Please consult a doctor immediately!\n\n"
            
            # Get disease prediction
            try:
                final_disease = get_pridected_value(st.session_state.outputs)
                disease_info = get_diesese_practions(final_disease)
                msg += f"\n{disease_info}"
            except Exception as e:
                msg += f"\n⚠️ Could not determine specific disease. Please consult a healthcare professional."
            
            st.session_state.messages.append({"role": "assistant", "content": msg})
            
            # Reset for next query
            st.session_state.outputs = []
            st.session_state.days = 0
            st.rerun()
    
    # Chat input
    else:
        if prompt := st.chat_input("Describe your symptoms..."):
            # Check for quit messages
            quit_msgs = ["quit", "exit", "bye", "bye bye"]
            if prompt.lower() in quit_msgs:
                st.session_state.messages.append({"role": "user", "content": prompt})
                st.session_state.messages.append({"role": "assistant", "content": "Thank you for using Healthcare Chatbot. Take care! 👋"})
                st.rerun()
            else:
                # Add user message
                st.session_state.messages.append({"role": "user", "content": prompt})
                
                # Get bot response
                try:
                    chat_response = getresponse(prompt.lower())
                    
                    if len(chat_response) == 1:
                        # Simple response
                        st.session_state.messages.append({"role": "assistant", "content": chat_response[0]})
                    elif len(chat_response) > 1:
                        # Complex response with questions
                        initial_msg = f"{chat_response[0]}\n\nPlease answer the following questions:"
                        st.session_state.messages.append({"role": "assistant", "content": initial_msg})
                        
                        # Set up questions
                        st.session_state.awaiting_days = True
                        st.session_state.awaiting_questions = chat_response[1][0] if isinstance(chat_response[1], tuple) else chat_response[1]
                except Exception as e:
                    st.session_state.messages.append({"role": "assistant", "content": f"⚠️ An error occurred: {str(e)}\n\nPlease try rephrasing your symptoms."})
                
                st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 0.9rem;'>
    <p><strong>Healthcare Chatbot v2.0</strong> | Powered by Machine Learning & NLP</p>
    <p>⚠️ For educational purposes only. Always consult a healthcare professional.</p>
</div>
""", unsafe_allow_html=True)
