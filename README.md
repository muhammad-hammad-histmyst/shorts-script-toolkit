# Shorts Script Toolkit

A tiny, dependency-free Python tool for short-form video creators. It checks
whether a script fits a Short/Reel before you record it.

## What it does

- Counts script words
- Estimates spoken duration from your speaking speed
- Splits the script into 4-word caption chunks
- Shows the opening hook (first 12 words) so you can judge it on its own

## Usage

```bash
python3 shorts_script_toolkit.py "Your script text here"
python3 shorts_script_toolkit.py --file script.txt --wpm 165
```

No installs needed. Python 3.9+ only.

## Why

Short scripts live or die on length and the first seconds. This tool comes
from a real creator workflow: scripts of roughly 100-125 words, spoken in
about 40 seconds, with captions shown a few words at a time.

## License

MIT
