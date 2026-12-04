"""Generate the make.fun entry for Fridge Raid Breakfast: The $5 Student Recipe Contest."""

from __future__ import annotations

import os
from pathlib import Path

ENTRY_TEXT = "\n".join(
    [
        "Crisp-Toast Chili-Yogurt Egg Skillet (10 min | ~34g protein)",
        "",
        "Ingredients (1 serving):",
        "- 3 large eggs",
        "- 120g (1/2 cup) plain Greek yogurt",
        "- 60g (1/2 cup) frozen spinach (or peas)",
        "- 2 slices sandwich bread",
        "- 1 tbsp butter or cooking oil",
        "- 1/4 tsp garlic powder, 1/4 tsp chili flakes, 1/4 tsp salt, 1/4 tsp black pepper",
        "",
        "Steps:",
        "1. Stir yogurt with half the garlic powder and half the salt; spread across a warm plate.",
        "2. Melt half the butter/oil in 1 frying pan on medium; toast bread 2 min/side until crisp, then plate beside the yogurt.",
        "3. Add remaining butter/oil and frozen spinach; fry 2 min until dry, seasoning with pepper, remaining garlic powder, and salt.",
        "4. Crack in the 3 eggs, scatter chili flakes on top, cover with a lid (or plate), and cook 3 min until whites set and yolks stay runny.",
        "5. Slide hot eggs and greens over the cool yogurt and scoop with crisp toast.",
    ]
)

MIN_CHARS = 1
MAX_CHARS = 1000


def validate_entry(text: str) -> bytes:
    """Validate recipe gate limits, sections, and numbered steps."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("Entry must not be empty.")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(f"Entry length {len(text)} outside [{MIN_CHARS}, {MAX_CHARS}].")
    for token in ("Ingredients", "Steps:", "protein", "1.", "2.", "3."):
        if token not in text:
            raise ValueError(f"Missing required section/token: {token}")
    return text.encode("utf-8")


def write_entry(output_dir: Path, payload: bytes) -> Path:
    """Write payload deterministically with mode 0644 and verify written bytes."""
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(payload)
    os.chmod(output_path, 0o644)
    if output_path.read_bytes() != payload:
        raise RuntimeError("Written artifact verification failed.")
    return output_path


def main() -> None:
    payload = validate_entry(ENTRY_TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(output_dir, payload)


if __name__ == "__main__":
    main()
