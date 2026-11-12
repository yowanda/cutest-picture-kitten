# Blue-Eyed Kitten — Cutest Picture

Entry for make.fun `cutest-picture-01` ("Make the cutest picture", $250).

A tiny white kitten with enormous blue eyes, wrapped in a cozy cream
blanket in warm window light. Big eyes, soft fur, and a calm, innocent
expression — the kind of picture that makes people smile at first glance.

## How it works

`main.py` (Python 3.13, standard library only) copies the bundled
`entry.png` from the repository root to `/output/entry.png`. The copy is
byte-for-byte identical on every run: no network, no randomness, no
timestamps, so the program is fully deterministic.

## Run it

```sh
python3 main.py
# writes /output/entry.png (1024x683 PNG, under 1 MiB)
```

## Files

- `main.py` — entrypoint
- `entry.png` — the picture (1024x683 PNG, 784,777 bytes)
- `LICENSE` — MIT

The kitten picture was generated for this competition and is bundled in
this repository, so the entry works offline.
