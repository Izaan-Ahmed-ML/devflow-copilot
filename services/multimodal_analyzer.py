import base64
import json
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Optional, Union

from pydantic import ValidationError

from prompts.multimodal_v1 import PROMPT_VERSION, SYSTEM_PROMPT, build_multimodal_prompt
from schemas.multimodal import MultimodalAnalysisResult, NormalizedRequirementContext

OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"
DEFAULT_VISION_MODEL = "qwen3.5:0.8b"


def _encode_image_base64(image_path: Union[str, Path]) -> str:
    path = Path(image_path)
    if not path.exists() or not path.is_file():
        raise FileNotFoundError(f"Image file not found: {path}")
    return base64.b64encode(path.read_bytes()).decode("utf-8")


def analyze_multimodal(
    text_input: str = "",
    image_path: Optional[Union[str, Path]] = None,
    model: str = DEFAULT_VISION_MODEL,
    num_ctx: int = 2048,
    num_predict: int = 600,
    timeout_seconds: int = 180,
) -> MultimodalAnalysisResult:
    start = time.perf_counter()
    clean_text = (text_input or "").strip()

    if not clean_text and image_path is None:
        return MultimodalAnalysisResult(
            ok=False,
            model_name=model,
            prompt_version=PROMPT_VERSION,
            duration_seconds=round(time.perf_counter() - start, 2),
            error="Both text_input and image_path are empty; provide text, an image, or both.",
        )

    image_b64: Optional[str] = None
    if image_path is not None:
        try:
            image_b64 = _encode_image_base64(image_path)
        except Exception as exc:
            return MultimodalAnalysisResult(
                ok=False,
                model_name=model,
                prompt_version=PROMPT_VERSION,
                duration_seconds=round(time.perf_counter() - start, 2),
                error=str(exc),
            )

    user_message = {
        "role": "user",
        "content": build_multimodal_prompt(clean_text, has_image=image_b64 is not None),
    }
    if image_b64 is not None:
        user_message["images"] = [image_b64]

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            user_message,
        ],
        "stream": False,
        "think": False,
        "format": "json",
        "options": {
            "temperature": 0.2,
            "num_ctx": num_ctx,
            "num_predict": num_predict,
        },
    }

    raw_text: Optional[str] = None
    try:
        req = urllib.request.Request(
            OLLAMA_CHAT_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=timeout_seconds) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            
        raw_text = (body.get("message") or {}).get("content", "")
        parsed_json = json.loads(raw_text)

        if isinstance(parsed_json, dict) and isinstance(parsed_json.get("ui_elements"), list):
            for elem in parsed_json["ui_elements"]:
                if isinstance(elem, dict) and not str(elem.get("evidence_note") or "").strip():
                    elem["evidence_note"] = "Extracted during multimodal requirement analysis."
        context = NormalizedRequirementContext.model_validate(parsed_json)

        return MultimodalAnalysisResult(
            ok=True,
            model_name=model,
            prompt_version=PROMPT_VERSION,
            duration_seconds=round(time.perf_counter() - start, 2),
            context=context,
            raw_output=raw_text,
        )
    except urllib.error.URLError as exc:
        return MultimodalAnalysisResult(
            ok=False,
            model_name=model,
            prompt_version=PROMPT_VERSION,
            duration_seconds=round(time.perf_counter() - start, 2),
            error=f"Ollama connection error: {exc}",
            raw_output=raw_text,
        )
    except (json.JSONDecodeError, ValidationError, TypeError) as exc:
        return MultimodalAnalysisResult(
            ok=False,
            model_name=model,
            prompt_version=PROMPT_VERSION,
            duration_seconds=round(time.perf_counter() - start, 2),
            error=f"Schema/JSON parse error: {exc}",
            raw_output=raw_text,
        )