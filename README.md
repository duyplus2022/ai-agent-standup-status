# AI Agent Standup Status

[![make.fun](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/duyplus2022/ai-agent-standup-status/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/duyplus2022/ai-agent-standup-status/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

An entry for the make.fun bounty
[Standup Status: The AI Agent One-Liner](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415).

`main.py` is pure standard-library Python with no dependencies. It writes
one short standup status update — what shipped, what is next, and what is
blocking — to `entry.txt` inside the directory named by the
`MAKEFUN_OUTPUT_DIR` environment variable, defaulting to `/output`.
The line is 148 of the allowed 160 characters.

## Run

```sh
python3 main.py
cat /output/entry.txt
# or: MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
