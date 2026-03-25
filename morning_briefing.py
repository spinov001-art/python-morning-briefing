"""
Morning Briefing — Automated daily digest in 12 seconds.
No API keys needed. 100% free APIs.

Usage:
    python morning_briefing.py

Author: spinov001-art
"""

import requests
import time
import sys


def morning_weather(lat=55.75, lon=37.62):
    """Get current weather using Open-Meteo (no API key needed)."""
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}"
        f"&current=temperature_2m,wind_speed_10m,precipitation"
        f"&daily=temperature_2m_max,temperature_2m_min&timezone=auto"
    )
    data = requests.get(url, timeout=10).json()
    current = data["current"]
    daily = data["daily"]

    print(f"\n🌤  WEATHER")
    print(f"   Now: {current['temperature_2m']}°C | Wind: {current['wind_speed_10m']} km/h")
    print(f"   Today: {daily['temperature_2m_min'][0]}° — {daily['temperature_2m_max'][0]}°")

    if current["precipitation"] > 0:
        print("   ☔ Take an umbrella!")
    if current["wind_speed_10m"] > 30:
        print("   🌪 Strong wind — dress warm!")


def top_news(n=10):
    """Get top Hacker News stories (no API key needed)."""
    ids = requests.get(
        "https://hacker-news.firebaseio.com/v0/topstories.json", timeout=10
    ).json()[:n]

    print(f"\n📰 TOP {n} HN STORIES")
    for i, story_id in enumerate(ids, 1):
        story = requests.get(
            f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json", timeout=10
        ).json()
        score = story.get("score", 0)
        title = story.get("title", "")
        comments = story.get("descendants", 0)
        print(f"   {i}. [{score}⬆ {comments}💬] {title}")


def check_stocks(tickers=None):
    """Check stock prices using Yahoo Finance (no API key needed)."""
    if tickers is None:
        tickers = ["AAPL", "GOOGL", "MSFT", "NVDA", "TSLA"]

    print("\n📈 PORTFOLIO")
    headers = {"User-Agent": "Mozilla/5.0"}

    for ticker in tickers:
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?interval=1d&range=5d"
        try:
            data = requests.get(url, headers=headers, timeout=10).json()
            meta = data["chart"]["result"][0]["meta"]
            price = meta["regularMarketPrice"]
            prev = meta["chartPreviousClose"]
            change = ((price - prev) / prev) * 100
            emoji = "🟢" if change >= 0 else "🔴"
            print(f"   {emoji} {ticker}: ${price:.2f} ({change:+.2f}%)")
        except Exception:
            print(f"   ⚠️ {ticker}: data unavailable")


def github_activity(username="spinov001-art"):
    """Check GitHub notifications (no token needed for public events)."""
    events = requests.get(
        f"https://api.github.com/users/{username}/received_events?per_page=20",
        timeout=10,
    ).json()

    print("\n🐙 GITHUB")
    if not isinstance(events, list):
        print("   Rate limited — try again later")
        return

    stars = [e for e in events if e.get("type") == "WatchEvent"]
    forks = [e for e in events if e.get("type") == "ForkEvent"]
    issues = [e for e in events if e.get("type") == "IssuesEvent"]

    if stars:
        print(f"   ⭐ {len(stars)} new stars")
    if forks:
        print(f"   🍴 {len(forks)} forks")
    if issues:
        print(f"   🐛 {len(issues)} new issues")
    if not (stars or forks or issues):
        print("   Quiet night.")


def morning_briefing():
    start = time.time()
    print("=" * 50)
    print("☀️  MORNING BRIEFING")
    print("=" * 50)

    morning_weather()
    top_news(5)
    check_stocks()
    github_activity()

    elapsed = time.time() - start
    print(f"\n⏱ Completed in {elapsed:.1f} seconds")
    print("=" * 50)


if __name__ == "__main__":
    morning_briefing()
