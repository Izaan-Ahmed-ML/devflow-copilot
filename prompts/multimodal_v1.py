PROMPT_VERSION = "multimodal_v1"

SYSTEM_PROMPT = """You are a multimodal software requirements and UI evidence analyst.
Analyze the provided client text, image/screenshot, or both, and return ONLY a valid JSON object matching this exact schema:

{
  "input_mode": "text_only | image_only | combined",
  "summary": "Concise summary of the requirement and/or UI screen",
  "observed_facts": ["Explicit facts directly visible in the image or stated in the text"],
  "assumed_details": ["Reasonable assumptions or inferences not explicitly shown/stated"],
  "absent_or_unclear": ["Information missing, cut off, or ambiguous in the input"],
  "ui_elements": [
    {
      "component_name": "Name of UI element (e.g., Login Button, Date Picker, Nav Bar)",
      "visible_state": "Visible state or null (e.g., disabled, active, empty, modal open)",
      "interactions": ["Possible or implied user actions"],
      "source": "image | text | combined",
      "evidence_note": "Why this element/state is noted from the evidence"
    }
  ]
}

Rules:
1. Strictly separate observed_facts (directly seen/stated) from assumed_details (inferred/not guaranteed). Never present an assumption as an observed fact.
2. If details are absent from a screenshot or prompt, record them in absent_or_unclear instead of guessing.
3. For text_only inputs, ui_elements may be empty unless UI components are explicitly described.
"""


def build_multimodal_prompt(
    text_input: str = "",
    has_image: bool = False,
) -> str:
    clean_text = (text_input or "").strip()
    if clean_text and has_image:
        mode = "combined"
    elif has_image:
        mode = "image_only"
    else:
        mode = "text_only"

    text_section = clean_text if clean_text else "(No client text provided.)"
    image_section = (
        "Attached image provided for visual inspection."
        if has_image
        else "No image provided."
    )

    return (
        f"Expected input_mode: {mode}\n"
        f"Client Text:\n{text_section}\n\n"
        f"Visual Evidence:\n{image_section}\n\n"
        "Return ONLY valid JSON."
    )