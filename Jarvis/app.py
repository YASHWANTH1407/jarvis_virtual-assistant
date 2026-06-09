import streamlit as st
from jarvis_engine import Jarvis

# Initialize Jarvis
jarvis = Jarvis()
jarvis.wish()

# Initialize chat history
if 'chat' not in st.session_state:
    st.session_state.chat = []

st.title("🎙️ Jarvis - Voice Assistant with Streamlit")
st.markdown("Speak or type to interact with your assistant.")

# User input via text
user_input = st.text_input("Type your command (or use voice)", "")

# Handle voice input
if st.button("🎤 Speak Now"):
    st.write("🎧 Listening...")
    spoken_text = jarvis.take_command()
    if spoken_text != "None":
        st.session_state.chat.append(("You (voice)", spoken_text))
        result, continue_flag = jarvis.handle_query(spoken_text)
        st.session_state.chat.append(("Jarvis", result))
        if not continue_flag:
            st.warning("Jarvis has stopped.")
            st.stop()
    else:
        st.warning("Could not understand your voice. Please try again.")

# Handle text input
if user_input:
    st.session_state.chat.append(("You", user_input))
    result, continue_flag = jarvis.handle_query(user_input)
    st.session_state.chat.append(("Jarvis", result))
    if not continue_flag:
        st.warning("Jarvis has stopped.")
        st.stop()

# Display chat
st.markdown("---")
for speaker, text in st.session_state.chat:
    st.markdown(f"**{speaker}:** {text}")
