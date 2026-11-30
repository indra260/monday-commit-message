# The Monday Morning Commit Message

[![make.fun](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)](https://make.fun/competitions/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![Rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/indra260/monday-commit-message/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)](https://make.fun/competitions/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![Reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/indra260/monday-commit-message/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)](https://make.fun/competitions/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

An entry for the [make.fun](https://make.fun/competitions/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59) competition **The Monday Morning Commit Message**: one sentence, in the voice of a git commit message, explaining why production broke on Monday morning.

## The entry

> fix: prod broke Monday because the "temporary" hotfix I deleted on Friday was single-handedly holding production together

- **Length:** 121 characters (121 bytes) — within the 1–200 character gate.
- **Sentences:** 1.

## How to run

```sh
python3 main.py
```

The program writes the entry to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). It is deterministic, uses only the Python standard library, makes no network calls, and exits non-zero if the entry ever falls outside the 1–200 character gate.

```sh
# verify determinism
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
diff /tmp/out1/entry.txt /tmp/out2/entry.txt && echo identical
```

## License

MIT — see [LICENSE](LICENSE).
