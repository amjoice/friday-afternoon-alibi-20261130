"""make.fun entry: The Friday Afternoon Alibi.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after breaking something on a Friday afternoon. The line admits
one concrete slip — a verification step that ran after the action it
was meant to guard — in flat machine phrasing, and ends on the
consequence every Friday-afternoon slip carries: the fix waits until
Monday. Standard library only; the output is always the same.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
_MIN_LEN = 1
_MAX_LEN = 160

_BEATS = (
    "I checked twice before I pressed it.",
    "The second check was after I pressed it.",
    "Production is now a Monday problem.",
)


def _assemble_entry() -> str:
    cleaned = [beat.strip() for beat in _BEATS]
    return " ".join(beat for beat in cleaned if beat)


def _check_length(text: str) -> None:
    length = len(text)
    if length < _MIN_LEN or length > _MAX_LEN:
        raise ValueError(f"entry length {length} outside gate {_MIN_LEN}-{_MAX_LEN}")


def _check_not_blank(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is only white space")


def _validate(text: str) -> None:
    _check_length(text)
    _check_not_blank(text)


def _write_entry(text: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")


def main() -> None:
    entry = _assemble_entry()
    _validate(entry)
    _write_entry(entry, OUTPUT_PATH)


if __name__ == "__main__":
    main()
