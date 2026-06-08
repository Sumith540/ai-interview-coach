import streamlit as st
from streamlit_mic_recorder import speech_to_text

from llm_helper import get_answer
from resume_parser import extract_resume_text

st.set_page_config(page_title="AI Interview Coach")

st.title("🎤 AI Interview Coach")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file and "resume_text" not in st.session_state:

    st.session_state.resume_text = extract_resume_text(
        uploaded_file
    )

st.subheader("Speak Your Question")

spoken_text = speech_to_text(
    language="en",
    use_container_width=True,
    just_once=True,
    key="STT"
)

if spoken_text:

    try:

        if "resume_text" not in st.session_state:

            st.warning("Upload resume first")
            st.stop()

        resume_text = st.session_state.resume_text

        with st.spinner("Generating Answer..."):

            answer = get_answer(
                spoken_text,
                resume_text,
                st.session_state.chat_history
            )

        st.session_state.chat_history.append(
            {
                "question": spoken_text,
                "answer": answer
            }
        )

        st.markdown("### Latest Answer")
        st.write(answer)

        st.markdown("---")
        st.markdown("## Interview History")

        for item in reversed(st.session_state.chat_history):

            st.markdown(
                f"**Question:** {item['question']}"
            )

            st.markdown(
                f"**Answer:** {item['answer']}"
            )

            st.markdown("---")

    except Exception as e:

        st.error(str(e))