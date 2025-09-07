from textwrap import dedent

from ollama import Options, generate
from tqdm import tqdm

MODEL = "gemma3:12b-it-qat"
MODEL_NUM_CTX = 25000  # ollama may hang if set too high
ENGLISH_PROMPT = dedent("""\
    Summarize the provided transcript in a comprehensive and detailed manner.

    **Transcript**:

    """)
CHINESE_PROMPT = dedent("""\
    請用中文全面仔細地總結所提供的文本。

    **文本**：

    """)


def summarize(
    transcript: list[str],
    language_code: str,
    model: str = MODEL,
):
    prompt = ENGLISH_PROMPT if language_code == "en" else CHINESE_PROMPT

    return "".join(
        res.response
        for res in tqdm(
            generate(
                model=model,
                prompt=f"{prompt}{'\n'.join(transcript)}",
                options=Options(num_ctx=MODEL_NUM_CTX),
                stream=True,
            ),
            desc="generating summary ...",
            miniters=10,
        )
    )
