
import streamlit as st

from ai_interview import generate_questions, evaluate_answer
from voice_input import transcribe_audio
from voice_output import text_to_speech

st.set_page_config(
    page_title="AI Mock Interview",
    page_icon="🎯",
    layout="centered"
)

st.title("🎯 AI Mock Interview System")
st.write("Practice your interview with AI using text and voice.")

# Initialize session variables
if "questions" not in st.session_state:
    st.session_state.questions = []

if "current" not in st.session_state:
    st.session_state.current = 0

if "feedbacks" not in st.session_state:
    st.session_state.feedbacks = []

# Sidebar
st.sidebar.header("Candidate Details")

name = st.sidebar.text_input("Enter your name")

role = st.sidebar.selectbox(
    "Select Job Role",
    [
        "Python Developer",
        "Java Developer",
        "Web Developer",
        "AI Engineer",
        "Data Analyst"
    ]
)

level = st.sidebar.selectbox(
    "Select Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)

st.sidebar.info("You can type your answers or use your microphone.")

# Start interview
if not st.session_state.questions:

    st.subheader("Welcome to your AI Interview!")

    st.write("Enter your details in the sidebar.")

    if st.button("Start Interview", type="primary"):

        if not name.strip():
            st.warning("Please enter your name.")
        else:
            try:
                with st.spinner("AI is preparing your questions..."):

                    questions = generate_questions(
                        role,
                        level,
                        3
                    )

                if not questions:
                    st.error("No questions were generated. Please try again.")
                else:
                    st.session_state.questions = questions
                    st.session_state.current = 0
                    st.session_state.feedbacks = []
                    st.session_state.candidate = name
                    st.session_state.role = role
                    st.rerun()

            except Exception as e:
                st.error(f"AI Error: {e}")

# Interview section
if st.session_state.questions:

    current = st.session_state.current
    questions = st.session_state.questions

    if current < len(questions):

        st.subheader(
            f"Hello, {st.session_state.candidate}!"
        )

        st.progress((current + 1) / len(questions))

        st.write(
            f"Question {current + 1} of {len(questions)}"
        )

        question = questions[current]

        st.markdown("### Interview Question")

        st.info(question)

        # Voice output
        if st.button("🔊 Listen to Question", key=f"speak_{current}"):

            try:
                audio = text_to_speech(question)

                st.audio(
                    audio.getvalue(),
                    format="audio/mp3"
                )

            except Exception as e:
                st.error(f"Voice Error: {e}")

        st.markdown("### Your Answer")

        # Voice input
        recording = st.audio_input(
            "Record your answer",
            key=f"audio_{current}"
        )

        if st.button(
            "Convert Voice to Text",
            key=f"convert_{current}"
        ):

            if recording is not None:

                try:
                    with st.spinner("Converting your voice..."):

                        answer_text = transcribe_audio(
                            recording.getvalue()
                        )

                    st.session_state[f"answer_{current}"] = answer_text
                    st.rerun()

                except Exception as e:
                    st.error(f"Voice conversion error: {e}")

            else:
                st.warning("Please record your answer first.")

        # Text answer
        answer = st.text_area(
            "Type or edit your answer here",
            key=f"answer_{current}",
            height=150
        )

        # Submit answer
        if st.button(
            "Submit Answer",
            type="primary",
            key=f"submit_{current}"
        ):

            if not answer.strip():

                st.warning("Please enter or record an answer.")

            else:

                try:
                    with st.spinner("AI is evaluating your answer..."):

                        feedback = evaluate_answer(
                            st.session_state.role,
                            question,
                            answer
                        )

                    st.session_state.feedbacks.append({
                        "question": question,
                        "answer": answer,
                        "feedback": feedback
                    })

                    st.session_state.current += 1

                    st.rerun()

                except Exception as e:
                    st.error(f"Evaluation error: {e}")

    else:

        # Final report
        st.success("🎉 Interview Completed!")

        st.header("Your Performance Report")

        st.write(
            f"Candidate: {st.session_state.candidate}"
        )

        st.write(
            f"Job Role: {st.session_state.role}"
        )

        st.write(
            f"Questions Answered: {len(st.session_state.feedbacks)}"
        )

        for i, item in enumerate(
            st.session_state.feedbacks,
            start=1
        ):

            with st.expander(f"Question {i}"):

                st.write("Question:")
                st.write(item["question"])

                st.write("Your Answer:")
                st.write(item["answer"])

                st.write("AI Feedback:")
                st.markdown(item["feedback"])

        if st.button("Start New Interview"):

            st.session_state.questions = []
            st.session_state.current = 0
            st.session_state.feedbacks = []

            st.rerun()
