"""A very disgruntled house cat files his performance review.

The cat has had enough of sharing his favourite sunny spot with
endless video calls, so he leaves a one-star review the only way
a cat can: by walking across the keyboard and letting the words
land where they may. This little script simply saves that review
to a file, exactly as written, with nothing added and nothing
taken away.
"""

from pathlib import Path


# The review itself, word for word. The cat insists on the
# punctuation staying just so, especially the full stop after
# "management" -- no extra newline sneaking in afterwards.
# It is split across lines here only so the source stays
# readable; joined together it is one single sentence block.
REVIEW = (
    "One star. He stole my sunny chair for video calls, "
    "then gasped when I typed my resignation across his "
    "keyboard. New management."
)

DESTINATION = Path("/output/entry.txt")


def save_review() -> None:
    """Put the cat's review on disk, readable by everyone."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(REVIEW, encoding="utf-8")
    DESTINATION.chmod(0o644)


if __name__ == "__main__":
    save_review()
