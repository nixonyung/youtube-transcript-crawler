from itertools import chain, pairwise

from youtube_transcript_api import YouTubeTranscriptApi

DEFAULT_MAX_WIDTH = 55


def fmt_timestamp(secs: float, enabled: bool):
    if not enabled:
        return ""

    mins, secs = divmod(int(secs), 60)
    hours, mins = divmod(mins, 60)
    return f"[{hours:02}:{mins:02}:{secs:02}] "


def crawl_transcript(
    video_id: str,
    accepted_languages: list[str] = [  # readonly, can be shared between calls
        "ja",
        "zh-HK",
        "zh-TW",
        "zh-Hant",
        "zh-Hans",
        "en",
    ],
    include_timestamp: bool = False,
    max_width: int = DEFAULT_MAX_WIDTH,
):
    transcript = YouTubeTranscriptApi().fetch(
        video_id=video_id,
        languages=accepted_languages,
    )
    print(f'fetched transcript for language "{transcript.language_code}"')

    sentences = list[str]()
    token_count = 0
    if not transcript.is_generated:
        for snippet in transcript:
            text = snippet.text.strip()
            token_count += len(text.split()) if transcript.language_code == "en" else len(text)

            sentences.append(f"{fmt_timestamp(snippet.start, enabled=include_timestamp)}{text}")
    else:  # implies language_code == "en"
        sentences = list[str]()
        for snippet in transcript:
            token_count += len(snippet.text.split())

            for ch, ch2 in chain(
                [(" ", None)],  # may need to pad 1 space at start
                pairwise(snippet.text.strip()),
                [(snippet.text[-1], None)],  # includes the final char
            ):
                match ch, ch2:
                    case " ", _:
                        if not sentences or len(sentences[-1]) >= max_width:
                            sentences.append(
                                f"{fmt_timestamp(snippet.start, enabled=include_timestamp)}"
                            )
                        elif sentences[-1] and not sentences[-1].endswith(" "):
                            sentences[-1] += " "
                    case "." | "?" | ":" | ";", " ":
                        sentences[-1] += ch
                        sentences.append(
                            f"{fmt_timestamp(snippet.start, enabled=include_timestamp)}"
                        )
                    case _:
                        sentences[-1] += ch

    return sentences, transcript.language_code, token_count
