# 🌅 Python Morning Briefing

**Automate your entire morning routine in 12 seconds.** No API keys. No registration. No paid services.

## What It Does

One script replaces 45 minutes of manual checking:

| Check | Source | API Key? |
|-------|--------|----------|
| Weather | Open-Meteo | ❌ Free |
| News | Hacker News | ❌ Free |
| Stocks | Yahoo Finance | ❌ Free |
| GitHub | GitHub API | ❌ Free |

## Quick Start

```bash
pip install requests
python morning_briefing.py
```

## Customize

Edit `morning_briefing.py` to:
- Change your city coordinates (default: Moscow)
- Add/remove stock tickers
- Change number of news stories
- Set your GitHub username

## Sample Output

```
==================================================
☀️  MORNING BRIEFING
==================================================

🌤  WEATHER
   Now: 8.2°C | Wind: 12.3 km/h
   Today: 3° — 11°

📰 TOP 5 HN STORIES
   1. [542⬆ 234💬] Show HN: I built an open-source...
   2. [398⬆ 156💬] The hidden cost of microservices...

📈 PORTFOLIO
   🟢 AAPL: $178.32 (+1.24%)
   🔴 TSLA: $164.89 (-2.31%)

🐙 GITHUB
   ⭐ 3 new stars
   🍴 1 fork

⏱ Completed in 4.2 seconds
==================================================
```

## Add to Cron

Run automatically every morning at 7:00:

```bash
crontab -e
# Add: 0 7 * * * cd /path/to/repo && python morning_briefing.py >> ~/morning.log
```

## Part of the Free API Toolkit

- [awesome-no-auth-apis](https://github.com/spinov001-art/awesome-no-auth-apis) — 200+ APIs that need no key
- [python-hn-api](https://github.com/spinov001-art/python-hn-api) — HN API wrapper
- [build-weather-bot](https://github.com/spinov001-art/build-weather-bot) — Telegram weather bot

## License

MIT
