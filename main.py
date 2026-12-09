"""One-line playbook: make $1,000 in 7 days selling an AI email flow.

The program holds the entry text as a constant, validates it against
the competition gate (UTF-8, 1 to 900 characters, not whitespace only),
and writes it to /output/entry.txt.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY_TEXT = (
    "Make $1,000 in 7 days by selling one AI email flow to 10 small "
    "Shopify stores at $100 each. Your agent finds stores with no "
    "abandoned-cart email, drafts each a 3-email recovery sequence in "
    "the store's own voice, and you send it with the first email "
    "attached as proof. Cost to start: $0, free agent and email tiers "
    "only. First step today: list 30 stores and message all 30. "
    "Close 10 and you have $1,000; if only 5 say yes, message 30 more "
    "on day 4."
)


def entry_text() -> str:
    """Return the playbook entry text exactly as submitted."""
    return ENTRY_TEXT


def validate_gate(text: str) -> None:
    """Check the text against the competition gate.

    The gate requires UTF-8 text between 1 and 900 characters that
    is not whitespace only. Raises ValueError on any violation.
    """
    text.encode("utf-8")
    if not 1 <= len(text) <= 900:
        raise ValueError(f"entry must be 1-900 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")


def main() -> None:
    """Validate the entry and write it to /output/entry.txt."""
    text = entry_text()
    validate_gate(text)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
