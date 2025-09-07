# YouTube Transcript Crawler

Crawl English or Chinese transcript from a YouTube video.

Developed using Python 3.12. Tested on RTX 4070 Ti.

## Prerequisites

- `ollama`
  - pull `gemma3:12b-it-qat` if using the default model
- create a new environment (e.g. `python -m venv .venv` and `source .venv/bin/activate`), then run `pip install -r requirements.txt`

## Usage

- run `python main.py <video_id>`
  - if found English or Chinese transcript, save it to `./out/<video_id>.txt`
  - then generate a summary and save it to `./out/<video_id>.md`
- run `python main.py <video_id> --force` to overwrite existing outputs
- run `python main.py <video_id> --include-timestamp` to include timestamps in transcript
- run `python main.py <video_id> --no-summarize` to skip generating the summary
