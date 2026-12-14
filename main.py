"""A battery at 3% delivers its verdict in a single sentence.

Two hours of strangers organising fridges, then blame for dying during
the one call that mattered: that contrast is the whole judgement.
"""

VERDICT = (
    "I'm at 3% because you watched strangers organize their fridges "
    "for two hours, then called me unreliable for dying during your "
    "one important call."
)


def emit() -> None:
    """Persist the verdict exactly as written, newline terminated."""
    import os
    from pathlib import Path

    path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(VERDICT + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()

