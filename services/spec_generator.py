import json
import time
import urllib.error
import urllib.request
from pydantic import ValidationError

from prompts.spec_v1 import PROMPT_VERSION, SYSTEM_PROMPT, build_user_prompt
from schemas.spec import GenerationResult, ProjectSpec

OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"
DEFAULT_MODEL = "qwen3:0.6b"


def generate_spec(
    raw_text: str,
    model_name: str = DEFAULT_MODEL,
    num_ctx: int = 2048,
    temperature: float = 0.2,
    timeout_seconds: int = 120,
    think: bool = False,
) -> GenerationResult:
    start = time.perf_counter()

    if not raw_text or not raw_text.strip():
        return GenerationResult(
            ok=False,
            model_name=model_name,
            prompt_version=PROMPT_VERSION,
            duration_seconds=round(time.perf_counter() - start, 2),
            error="Input requirement text is empty.",
        )

    payload = {
        "model": model_name,
        "stream": False,
        "think": False,
        "format": "json",
        "options": {
            "num_ctx": num_ctx,
            "temperature": temperature,
        },
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_user_prompt(raw_text)},
        ],
    }

    req = urllib.request.Request(
        OLLAMA_CHAT_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=timeout_seconds) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        return GenerationResult(
            ok=False,
            model_name=model_name,
            prompt_version=PROMPT_VERSION,
            duration_seconds=round(time.perf_counter() - start, 2),
            error=f"Could not reach Ollama at {OLLAMA_CHAT_URL}: {exc}",
        )
    except Exception as exc:
        return GenerationResult(
            ok=False,
            model_name=model_name,
            prompt_version=PROMPT_VERSION,
            duration_seconds=round(time.perf_counter() - start, 2),
            error=f"Unexpected runtime error: {exc}",
        )

    message_obj = body.get("message", {})
    raw_content = message_obj.get("content", "")
    thinking_text = message_obj.get("thinking") or ""
    thinking_used = bool(thinking_text.strip()) or ("<think>" in raw_content)

    try:
        parsed = json.loads(raw_content)
        spec = ProjectSpec.model_validate(parsed)
    except json.JSONDecodeError as exc:
        return GenerationResult(
            ok=False,
            model_name=model_name,
            prompt_version=PROMPT_VERSION,
            duration_seconds=round(time.perf_counter() - start, 2),
            error=f"Model returned invalid JSON: {exc}",
            raw_output=raw_content,
        )
    except ValidationError as exc:
        return GenerationResult(
            ok=False,
            model_name=model_name,
            prompt_version=PROMPT_VERSION,
            duration_seconds=round(time.perf_counter() - start, 2),
            error=f"Schema validation failed: {exc.errors()}",
            raw_output=raw_content,
        )

    return GenerationResult(
        ok=True,
        model_name=model_name,
        prompt_version=PROMPT_VERSION,
        duration_seconds=round(time.perf_counter() - start, 2),
        spec=spec,
        raw_output=raw_content,
    )