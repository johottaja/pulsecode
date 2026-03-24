import asyncio
import json
import os
import random
import re
from pathlib import Path

from dotenv import load_dotenv
from openai import AsyncOpenAI

from .encoder import encode

SYSTEM_PROMPT = (
    "You are a Pulse Compiler. Convert the User's React/Tailwind code into "
    "Pulse Hex-Markup using the v1.0 spec."
)

GENERATION_PROMPTS_PATH = Path(__file__).parent.parent / "data" / "pulse_prompts.json"
load_dotenv(Path(__file__).parent.parent / ".env")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-nano")

JSX_INSTRUCTIONS = (
    "You are a UI-to-JSX Serializer. Output ONLY the raw JSX tree."
    "DO NOT include import statements."
    "DO NOT include export default function or any component wrappers."
    "DO NOT include return ()."
    "DO NOT include Markdown code blocks (```)."
    "START your response immediately with the opening tag (e.g., <div...) and END with the final closing tag."
    "CRITICAL: Do not use JavaScript arrays, .map() functions, or variables."
    "UNROLL ALL LOOPS: If you need multiple items, write the full HTML for each item individually."
    "NO DYNAMIC LOGIC: Output static, hard-coded JSX only. Every element must be explicitly written out."
)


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


def _pick_prompts(prompts: list[str], count: int) -> list[str]:
    if count <= len(prompts):
        return random.sample(prompts, count)
    return random.choices(prompts, k=count)


def extract_jsx_payload(raw: str) -> str:
    clean = re.sub(r'```[a-z]*\n|```', '', raw).strip()
    match = re.search(r'(<.*>)', clean, re.DOTALL)
    return match.group(1) if match else clean


async def _generate_one(client: AsyncOpenAI, prompt: str, semaphore: asyncio.Semaphore, completed: list) -> dict:
    full_prompt = f"{prompt}\n\n{JSX_INSTRUCTIONS}"
    async with semaphore:
        response = await client.responses.create(model=OPENAI_MODEL, input=full_prompt)
        user_code = extract_jsx_payload(_strip_code_fences(response.output_text))
        pulse = encode(user_code)
        completed.append(1)
        print(f"  {len(completed)} done")
        return {"system": SYSTEM_PROMPT, "user": user_code, "assistant": pulse}


async def _make_training_data(count: int, output_path: str) -> Path:
    prompts = _load_generation_prompts()
    selected = _pick_prompts(prompts, count)
    client = AsyncOpenAI()
    semaphore = asyncio.Semaphore(100)
    completed: list = []

    print(f"Generating {count} training samples (100 at a time)…")
    tasks = [_generate_one(client, p, semaphore, completed) for p in selected]
    records = await asyncio.gather(*tasks)

    out = Path(output_path)
    with out.open("w", encoding="utf-8") as f:
        for row in records:
            f.write(json.dumps(row, ensure_ascii=True) + "\n")
    return out


_DEFAULT_OUTPUT = Path(__file__).parent.parent / "data" / "training_data.jsonl"


def make_training_data(count: int = 100, output_path: str | Path = _DEFAULT_OUTPUT) -> Path:
    if count < 1:
        raise ValueError("count must be >= 1")
    return asyncio.run(_make_training_data(count, str(output_path)))


if __name__ == "__main__":
    path = make_training_data(count=100)
    print(f"Wrote training data to {path}")
