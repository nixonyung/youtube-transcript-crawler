from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, CliImplicitFlag, CliPositionalArg

from lib.crawl_transcript import crawl_transcript
from lib.summarize import summarize

OUT_DIR = Path("out")


class Settings(
    BaseSettings,
    cli_parse_args=True,
    cli_kebab_case=True,
):
    video_id: CliPositionalArg[str]

    force: CliImplicitFlag[bool] = False
    include_timestamp: CliImplicitFlag[bool] = False
    summarize: CliImplicitFlag[bool] = True

    @staticmethod
    @lru_cache(maxsize=1)
    def get():
        return Settings()  # type:ignore


def main():
    print(f"{Settings.get()}")

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    transcript_path = OUT_DIR / f"{Settings.get().video_id}.txt"
    if transcript_path.exists() and not Settings.get().force:
        print(f"transcript already exists at {transcript_path}, aborting ...")
        return

    (
        transcript,
        language_code,
        token_count,
    ) = crawl_transcript(video_id=Settings.get().video_id)
    transcript_path.write_text("\n".join(transcript))
    print(f"saved transcript to file {transcript_path}, {token_count=}")

    if Settings.get().summarize:
        summary_path = OUT_DIR / f"{Settings.get().video_id}.md"
        if summary_path.exists() and not Settings.get().force:
            print(f"summary already exists at {transcript_path}, aborting ...")
            return

        summary = summarize(transcript, language_code)
        summary_path.write_text(summary)
        print(f"saved summary to file {summary_path}")


if __name__ == "__main__":
    main()
