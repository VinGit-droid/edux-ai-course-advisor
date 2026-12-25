"""
EduX AI Course Advisor

This is the main application file.

It creates the chatbot interface using Streamlit,
loads the course catalogue and manages conversations
between students and the AI engine.
"""

import streamlit as st

from ai_engine import load_courses, generate_response


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

"""
Configure the browser page title, icon and layout.
"""

st.set_page_config(
    page_title="EduX AI Course Advisor",
    page_icon="🎓",
    layout="centered"
)


# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------

"""
Display the application name and introduction.
"""

st.title("🎓 EduX AI Course Advisor")

st.caption(
    "Your intelligent learning companion. "
    "Discover courses, explore learning paths "
    "and make informed learning decisions."
)

st.divider()


# --------------------------------------------------
# LOAD COURSE DATABASE
# --------------------------------------------------

"""
Load the course catalogue when the application starts.
"""

try:
    courses = load_courses()

except Exception as error:
    st.error(
        f"Unable to load the course catalogue: {error}"
    )
    st.stop()


# --------------------------------------------------
# INITIALIZE CHAT HISTORY
# --------------------------------------------------

"""
Streamlit reruns the application whenever a user interacts
with the interface.

Session state preserves conversation messages across
these reruns.
"""

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

"""
Display additional information and available courses
in the application sidebar.
"""

with st.sidebar:

    st.header("About EduX")

    st.write(
        "EduX is an online learning platform. "
        "This AI assistant helps students explore "
        "educational courses and learning opportunities."
    )

    st.divider()

    st.subheader("Available Courses")

    st.metric(
        "Total Courses",
        len(courses)
    )

    # Display the available course names.
    for course in courses:

        st.write(
            f"**{course['name']}**"
        )

        st.caption(
            f"{course['category']} | "
            f"{course['level']} | "
            f"{course['duration']}"
        )

    st.divider()

    st.caption(
        "AI Engine: Ollama (Local Model)"
    )

    # Clear the existing conversation.
    if st.button(
        "Clear Conversation",
        use_container_width=True
    ):

        st.session_state.messages = []
        st.rerun()


# --------------------------------------------------
# WELCOME MESSAGE
# --------------------------------------------------

"""
Display a welcome message when the student opens
the chatbot for the first time.
"""

if not st.session_state.messages:

    with st.chat_message("assistant"):

        st.markdown(
            """
            Hello! Welcome to **EduX**.

            I'm your AI Course Advisor.

            I can help you with:

            - Finding suitable courses.
            - Getting personalized recommendations.
            - Comparing available courses.
            - Creating a learning roadmap.

            What would you like to learn today?
            """
        )

    st.info(
        "Example: I am a beginner interested in "
        "Artificial Intelligence. Which courses "
        "should I start with?"
    )


# --------------------------------------------------
# DISPLAY PREVIOUS CONVERSATION
# --------------------------------------------------

"""
Display all existing messages in chronological order.
This allows students to see the complete conversation.
"""

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# --------------------------------------------------
# RECEIVE STUDENT QUESTION
# --------------------------------------------------

"""
Accept a new question through Streamlit's chat input.
"""

user_query = st.chat_input(
    "Ask EduX about courses, recommendations or learning paths..."
)


# --------------------------------------------------
# PROCESS STUDENT QUESTION
# --------------------------------------------------

"""
Send the student's question to the AI engine,
display the generated answer and save both messages
in Streamlit session state.
"""

if user_query:

    # Display the student's question.
    with st.chat_message("user"):

        st.markdown(user_query)

    # Save the question in conversation history.
    st.session_state.messages.append({
        "role": "user",
        "content": user_query
    })

    # Generate and display the AI response.
    with st.chat_message("assistant"):

        with st.spinner(
            "EduX is preparing your answer..."
        ):

            try:

                # Pass previous messages, excluding the
                # current question which is already saved.
                previous_history = (
                    st.session_state.messages[:-1]
                )

                # Generate the response.
                answer = generate_response(
                    user_query,
                    previous_history,
                    courses
                )

                st.markdown(answer)

                # Save the assistant's response.
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:

                st.error(
                    "Unable to generate a response. "
                    "Please check whether Ollama is running "
                    "and the required model is available."
                )

                st.caption(str(error))