from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi


def extract_video_id(url):
    parsed_url = urlparse(url)

    if parsed_url.hostname in ["www.youtube.com", "youtube.com"]:
        return parse_qs(parsed_url.query).get("v", [None])[0]

    if parsed_url.hostname == "youtu.be":
        return parsed_url.path.lstrip("/")

    return None


def get_transcript(video_id):
    api = YouTubeTranscriptApi()

    transcript = api.fetch(video_id)

    return transcript


url = input("Enter YouTube URL: ")

video_id = extract_video_id(url)

if video_id is None:
    print("Invalid YouTube URL")

else:
    print("Video ID:", video_id)

    transcript = get_transcript(video_id)

    print("\nTranscript:\n")

    for snippet in transcript:
        print(
            f"[{snippet.start:.2f}s] {snippet.text}"
        )