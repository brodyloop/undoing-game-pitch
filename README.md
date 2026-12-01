# Undoing

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)

Entry for the [Pitch a Game in One Line](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57) bounty on make.fun.

## The pitch

> Undoing: every puzzle you solve deletes the tutorial that taught you how, so the final level is a game you never learned to play.

## How it works

`main.py` writes the pitch line to `/output/entry.txt` — one line, 129 characters, within the 140-character limit. It validates the length and that the text is a single line before writing, then reads the file back to confirm it matches.

Run it locally:

```sh
python3 main.py
```

## License

MIT
