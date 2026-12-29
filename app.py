
import streamlit as st

from backend.url_validator import validate_college_url
from backend.college_pipeline import (
    generate_college_id,
    extract_college_information,
    store_college_information,
    ask_college_assistant
)


# PAGE CONFIGURATION
st.set_page_config(
    page_title="AI College Assistant",
    page_icon="🎓",
    layout="centered"
)


# SESSION STATE
if "college_id" not in st.session_state:
    st.session_state.college_id = None

if "college_url" not in st.session_state:
    st.session_state.college_url = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "indexed" not in st.session_state:
    st.session_state.indexed = False


# APPLICATION TITLE
st.title("🎓 AI College Website Assistant")

st.write(
    "Ask questions about any college using its official website."
)

st.caption(
    "English and Tamil text-based prototype"
)

st.divider()


# STEP 1: COLLEGE WEBSITE INPUT
st.header("1. Add College Website")

with st.form("college_form"):

    college_url = st.text_input(
        "Enter College Website URL",
        placeholder="https://www.examplecollege.edu.in"
    )

    submitted = st.form_submit_button(
        "Validate Website",
        type="primary"
    )


if submitted:

    with st.spinner("Validating website..."):

        is_valid, message, clean_url = validate_college_url(
            college_url
        )

    if is_valid:

        st.success(message)

        st.session_state.college_url = clean_url

        new_college_id = generate_college_id(clean_url)

        if new_college_id != st.session_state.college_id:

            st.session_state.college_id = new_college_id
            st.session_state.indexed = False
            st.session_state.chat_history = []

    else:

        st.error(message)


# STEP 2: DISPLAY VALIDATED WEBSITE
if st.session_state.college_url:

    st.write("Selected college website:")

    st.code(st.session_state.college_url)


# STEP 3: CRAWL AND STORE INFORMATION
if st.session_state.college_url:

    st.header("2. Build College Knowledge Base")

    if st.button(
        "Crawl Website and Build Knowledge Base",
        type="primary"
    ):

        try:

            with st.spinner(
                "Crawling webpages and extracting PDFs..."
            ):

                college_id, chunks = extract_college_information(
                    st.session_state.college_url
                )

                if not chunks:

                    st.error(
                        "No college information could be extracted."
                    )

                else:

                    stored_count = store_college_information(
                        college_id,
                        chunks
                    )

                    if stored_count > 0:

                        st.session_state.college_id = college_id
                        st.session_state.indexed = True
                        st.session_state.chat_history = []

                        st.success(
                            "College knowledge base created successfully!"
                        )

                        st.write(
                            f"Total information chunks stored: {stored_count}"
                        )

        except Exception as error:

            st.error(
                f"An error occurred while building the knowledge base: {error}"
            )


# STEP 4: CHATBOT
if st.session_state.indexed:

    st.divider()

    st.header("3. Ask Your College Assistant")

    st.success("College knowledge base is ready!")

    # Display previous messages
    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message.get("sources"):

                with st.expander("View Sources"):

                    for source in message["sources"]:

                        st.markdown(f"- [{source}]({source})")


    # Chat input
    question = st.chat_input(
        "Ask a question about this college..."
    )

    if question:

        # Display user question
        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):

            st.markdown(question)


        # Generate assistant answer
        with st.chat_message("assistant"):

            with st.spinner("Finding information and generating answer..."):

                try:

                    result = ask_college_assistant(
                        question,
                        st.session_state.college_id
                    )

                    answer = result["answer"]
                    sources = result["sources"]

                    st.markdown(answer)

                    if sources:

                        with st.expander("View Sources"):

                            for source in sources:

                                st.markdown(
                                    f"- [{source}]({source})"
                                )

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources
                    })

                except Exception as error:

                    error_message = (
                        "Sorry, the AI service is temporarily unavailable. "
                        "Please try again."
                    )

                    st.error(error_message)

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": error_message,
                        "sources": []
                    })


# FOOTER
st.divider()

st.caption(
    "AI College Website Assistant | "
    "Powered by Python, ChromaDB, Sentence Transformers and Gemini"
)
