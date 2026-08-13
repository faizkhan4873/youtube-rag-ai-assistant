import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000"


# ----------------------------------
# Page configuration
# ----------------------------------

st.set_page_config(
    page_title="AI YouTube Assistant",
    page_icon="🎥",
    layout="wide"
)


# ----------------------------------
# Title
# ----------------------------------

st.title("🎥 AI-Powered YouTube Assistant")

st.write(
    "Ask questions about the content of a YouTube video "
    "using Retrieval-Augmented Generation."
)


# ----------------------------------
# Session state
# ----------------------------------

if "video_id" not in st.session_state:

    st.session_state.video_id = None


# ----------------------------------
# Video processing
# ----------------------------------

st.header("1. Process YouTube Video")

youtube_url = st.text_input(
    "YouTube URL",
    placeholder="https://www.youtube.com/watch?v=..."
)


if st.button("Process Video"):

    if not youtube_url:

        st.warning(
            "Please enter a YouTube URL."
        )

    else:

        with st.spinner(
            "Processing video..."
        ):

            try:

                response = requests.post(
                    f"{API_URL}/process-video",
                    json={
                        "youtube_url": youtube_url
                    }
                )

                if response.status_code == 200:

                    data = response.json()

                    st.session_state.video_id = (
                        data["video_id"]
                    )

                    st.success(
                        "Video processed successfully!"
                    )

                    st.write(
                        f"Created "
                        f"{data['chunks_created']} chunks."
                    )

                else:

                    st.error(
                        response.json().get(
                            "detail",
                            "Failed to process video."
                        )
                    )

            except requests.exceptions.ConnectionError:

                st.error(
                    "Could not connect to FastAPI backend. "
                    "Make sure the server is running."
                )


# ----------------------------------
# Question answering
# ----------------------------------

st.header("2. Ask a Question")

question = st.text_input(
    "Your question",
    placeholder="What is RAG?"
)


if st.button("Ask"):

    if not st.session_state.video_id:

        st.warning(
            "Please process a YouTube video first."
        )

    elif not question:

        st.warning(
            "Please enter a question."
        )

    else:

        with st.spinner(
            "Searching the video..."
        ):

            try:

                response = requests.post(
                    f"{API_URL}/ask",
                    json={
                        "video_id": (
                            st.session_state.video_id
                        ),
                        "question": question
                    }
                )

                if response.status_code == 200:

                    data = response.json()

                    # Answer

                    st.subheader("Answer")

                    st.write(
                        data["answer"]
                    )

                    # Sources

                    if data["sources"]:

                        st.subheader(
                            "Video Sources"
                        )

                        for source in data["sources"]:

                            start = source[
                                "start_time"
                            ]

                            end = source[
                                "end_time"
                            ]

                            st.write(
                                f"⏱️ "
                                f"{start:.2f}s → "
                                f"{end:.2f}s"
                            )

                else:

                    st.error(
                        response.json().get(
                            "detail",
                            "Failed to answer question."
                        )
                    )

            except requests.exceptions.ConnectionError:

                st.error(
                    "Could not connect to FastAPI backend."
                )