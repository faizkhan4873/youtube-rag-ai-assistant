from langchain_text_splitters import RecursiveCharacterTextSplitter


def process_transcript(transcript, video_id):
    """
    Convert YouTube transcript into timestamped segments.
    """

    segments = []

    for snippet in transcript:

        text = snippet.text.strip()

        if not text:
            continue

        segments.append({
            "text": text,
            "start_time": snippet.start,
            "end_time": snippet.start + snippet.duration,
            "video_id": video_id
        })

    return segments


def build_full_text(segments):
    """
    Combine transcript segments while keeping
    character-level timestamp information.
    """

    full_text = ""
    character_map = []

    for segment in segments:

        start_index = len(full_text)

        text = segment["text"]

        full_text += text + " "

        end_index = len(full_text)

        character_map.append({
            "start_index": start_index,
            "end_index": end_index,
            "start_time": segment["start_time"],
            "end_time": segment["end_time"]
        })

    return full_text, character_map


def get_timestamp_for_chunk(
    chunk_start,
    chunk_end,
    character_map
):
    """
    Find the timestamp range corresponding
    to a chunk.
    """

    matching_segments = []

    for segment in character_map:

        if (
            segment["end_index"] >= chunk_start
            and
            segment["start_index"] <= chunk_end
        ):
            matching_segments.append(segment)

    if not matching_segments:
        return None, None

    start_time = min(
        segment["start_time"]
        for segment in matching_segments
    )

    end_time = max(
        segment["end_time"]
        for segment in matching_segments
    )

    return start_time, end_time


def create_chunks(segments):
    """
    Create semantic-friendly chunks and preserve
    their approximate video timestamps.
    """

    full_text, character_map = build_full_text(
        segments
    )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ],
        add_start_index=True
    )

    split_documents = splitter.create_documents(
        [full_text]
    )

    chunks = []

    for document in split_documents:

        text = document.page_content

        chunk_start = document.metadata[
            "start_index"
        ]

        chunk_end = (
            chunk_start
            + len(text)
        )

        start_time, end_time = (
            get_timestamp_for_chunk(
                chunk_start,
                chunk_end,
                character_map
            )
        )

        chunks.append({
            "text": text,
            "start_time": start_time,
            "end_time": end_time,
            "video_id": segments[0]["video_id"]
        })

    return chunks