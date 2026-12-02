"""Validate a Faster Whisper transcription job."""
from __future__ import annotations

def accept(filename: str, language: str, beam: int = 1) -> dict:
    name = filename.strip().lower()
    if not name.endswith((".wav", ".mp3", ".m4a", ".flac")):
        raise ValueError("audio file required")
    if not language.isalpha() or not 2 <= len(language) <= 5:
        raise ValueError("language code required")
    if not isinstance(beam, int) or not 1 <= beam <= 5:
        raise ValueError("beam must be 1 to 5")
    return {"file": name, "language": language.lower(), "beam": beam}

def main() -> None:
    print(accept("note.wav", "en", 2))

if __name__ == "__main__":
    main()
