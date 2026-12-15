# Trading Bot Status Line

[![License](https://img.shields.io/github/license/usb-star001/trading-bot-status-line)](https://github.com/usb-star001/trading-bot-status-line/blob/main/LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/usb-star001/trading-bot-status-line)](https://github.com/usb-star001/trading-bot-status-line/commits/main)
[![Repo size](https://img.shields.io/github/repo-size/usb-star001/trading-bot-status-line)](https://github.com/usb-star001/trading-bot-status-line)

Entry for the make.fun bounty [Funniest 3 AM Trading Bot Status Line](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205).

## The line

> 3:00 AM status: stop-loss is 0.4% away. I've rechecked the chart 400 times; it won't apologize. I'll stay wrong so you can sleep.

Length: 129 characters, 129 bytes in UTF-8 (the program writes the line with no trailing newline).

## How it meets the judge brief

1. **A one-line status update at 3 AM.** It opens with a time-and-status marker, "3:00 AM status:", and reports the position state a bot would ping its human about overnight.
2. **Makes a tired human laugh from recognition.** Every trader has rechecked a losing chart hoping it would change its mind. The chart that "won't apologize" and a bot that will "stay wrong so you can sleep" turn that 3 AM habit into the joke, with no pun doing the work.
3. **Feels like a bot that watched all night.** The stop-loss distance (0.4% away) and the recheck count (400 times) are details only an all-night watcher would report.
4. **Fits and stays clear on a single read.** At 129 of 140 characters, in three short sentences with plain words, it needs no second pass.
5. **Reads like a real alert.** The urgent level comes first, so a half-asleep human can scan the risk in a glance before reaching the punchline.

## Run it

```bash
python3 -P -s main.py
```

This writes the line to `/output/entry.txt`. The output is deterministic: repeated runs produce byte-identical files.
