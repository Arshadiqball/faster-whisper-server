# Faster Whisper Server

The request checker for a Faster Whisper server. Language, file name, and beam size are validated before work starts.

People look this up as `faster-whisper github` when they want source code they can run, read, and change.

## Features

- Language is a short code.
- Beam size stays between 1 and 5.
- The file name must be audio.
- A valid job returns a queue record.

## Quick start

```bash
python faster_whisper_server.py
python test_faster_whisper_server.py
```

## Example

```python
from faster_whisper_server import accept
print(accept("note.wav", "en", 1)["file"])
```

## How it fits together

Call accept() from the API handler. The worker can trust the record.

## Limits

The model server is separate. This is the contract the HTTP layer should enforce.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
