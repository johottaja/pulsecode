import asyncio
import json
import os
import random
import re
from pathlib import Path

from dotenv import load_dotenv
from openai import AsyncOpenAI

from encoder import encode

SYSTEM_PROMPT = (
    "You are a Pulse Compiler. Convert the User's React/Tailwind code into "
    "Pulse Hex-Markup using the v1.0 spec."
)

GENERATION_PROMPTS_PATH = Path(__file__).parent / "pulse_prompts.json"
load_dotenv(Path(__file__).parent / ".env")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-5-nano")


def _strip_code_fences(text: str) -> str:
    cleaned = text.strip()
    cleaned = re.sub(r"^```[a-zA-Z0-9_-]*\s*", "", cleaned)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    return cleaned.strip()


def _load_generation_prompts() -> list[str]:
    with GENERATION_PROMPTS_PATH.open(encoding="utf-8") as f:
        prompts = json.load(f)
    if not isinstance(prompts, list) or not all(isinstance(p, str) for p in prompts):
        raise ValueError("pulse_prompts.json must be a JSON array of strings")
    if not prompts:
        raise ValueError("pulse_prompts.json is empty")
    return prompts


async def _ask_model(client: AsyncOpenAI, prompt: str) -> str:
    full_prompt = (
        f"{prompt}\n\n"
        "Return ONLY the raw HTML/JSX. No markdown blocks. "
        "No explanation text. No comments. No code fences."
    )
    response = await client.responses.create(
        model=OPENAI_MODEL,
        input=full_prompt,
    )
    return _strip_code_fences(response.output_text)


def _pick_prompts(prompts: list[str], count: int) -> list[str]:
    if count <= len(prompts):
        return random.sample(prompts, count)
    return random.choices(prompts, k=count)


async def _build_record(client: AsyncOpenAI, prompt: str, index: int, total: int, semaphore: asyncio.Semaphore) -> dict:
    async with semaphore:
        print(f"Generating training data {index} of {total}")
        print(f"Prompt: {prompt}")
        user_code = await _ask_model(client, prompt)
        pulse = encode(user_code)
        return {
            "system": SYSTEM_PROMPT,
            "user": user_code,
            "assistant": pulse,
        }


async def make_training_data(count: int = 5, output_path: str = "training_data.jsonl") -> Path:
    if count < 1:
        raise ValueError("count must be >= 1")
    prompts = _load_generation_prompts()
    selected_prompts = _pick_prompts(prompts, count)
    client = AsyncOpenAI()
    semaphore = asyncio.Semaphore(min(5, count))

    tasks = [
        _build_record(client, prompt, idx + 1, count, semaphore)
        for idx, prompt in enumerate(selected_prompts)
    ]
    records = await asyncio.gather(*tasks)

    out = Path(output_path)
    with out.open("w", encoding="utf-8") as f:
        for row in records:
            f.write(json.dumps(row, ensure_ascii=True) + "\n")

    return out


if __name__ == "__main__":
    path = asyncio.run(make_training_data(count=5, output_path="training_data.jsonl"))
    print(f"Wrote training data to {path}")
