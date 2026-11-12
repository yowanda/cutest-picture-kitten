# Cutest Picture — Blue-Eyed Kitten

Entry for make.fun `cutest-picture-01` ("Make the cutest picture", $250).

A white kitten with big blue eyes, wrapped in a cream blanket — soft light,
gentle colors, and a calm, adorable expression. The image is written
deterministically: the program simply copies the bundled `entry.png` to
`/output/entry.png`, so every run produces identical bytes.

## How it works

`main.py` (Python 3.13, standard library only) copies `entry.png` from the
repository root to `/output/entry.png`. No network, no randomness.

## Files

- `main.py` — entrypoint
- `entry.png` — the picture (1024x683 PNG, under 1 MiB)
- `LICENSE` — MIT
