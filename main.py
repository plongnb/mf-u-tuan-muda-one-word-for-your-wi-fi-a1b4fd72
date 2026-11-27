"""Deterministic single-word Wi-Fi entry generator for make.fun competition."""

from __future__ import annotations

import os
from pathlib import Path


CANDIDATES: tuple[dict[str, object], ...] = (
    {
        "word": "Gaslighting",
        "fit": 10,
        "laugh": 10,
        "truth": 10,
        "freshness": 9,
        "clarity": 10,
    },
    {
        "word": "Allegedly",
        "fit": 8,
        "laugh": 9,
        "truth": 9,
        "freshness": 10,
        "clarity": 9,
    },
    {
        "word": "Ghosting",
        "fit": 9,
        "laugh": 8,
        "truth": 9,
        "freshness": 7,
        "clarity": 10,
    },
)


def select_best_word() -> str:
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (
            int(c["fit"]) * 3
            + int(c["laugh"]) * 3
            + int(c["truth"]) * 2
            + int(c["freshness"]) * 2
            + int(c["clarity"]),
            -len(str(c["word"])),
        ),
        reverse=True,
    )
    word = str(ranked[0]["word"]).strip()
    raw = word.encode("utf-8")
    if not (1 <= len(raw) <= 20) or any(ch.isspace() for ch in word):
        raise ValueError(f"Gate violation for candidate word: {word!r}")
    return word


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    word = select_best_word()
    (out_dir / "entry.txt").write_text(word, encoding="utf-8")


if __name__ == "__main__":
    main()
