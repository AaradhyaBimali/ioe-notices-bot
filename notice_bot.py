import json, os, pathlib, time
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup

URLS = [
    "https://exam.ioe.tu.edu.np/notices",  # results, exam routines, forms
    "https://ioe.tu.edu.np/notices",       # general IOE notices
]
SELECTOR = 'a[href*="/notices/"]'

SEEN = pathlib.Path("seen.json")
WEBHOOK = os.environ["DISCORD_WEBHOOK"]

notices = {}
for url in URLS:
    page = requests.get(url, timeout=30, headers={"User-Agent": "student-notice-bot"})
    page.raise_for_status()
    links = BeautifulSoup(page.text, "html.parser").select(SELECTOR)
    if not links:
        raise SystemExit(f"No notices found on {url}")
    for a in links:
        notices[urljoin(url, a["href"])] = a.get_text(" ", strip=True)

first_run = not SEEN.exists()
seen = [] if first_run else json.loads(SEEN.read_text())

# reversed: most sites list newest first, so this posts oldest first
for link, title in reversed(list(notices.items())):
    if link in seen:
        continue
    if not first_run:   # first run only records, so the channel isn't flooded
        is_result = title.lower().startswith("result") or "नतिजा" in title
        r = requests.post(WEBHOOK, timeout=30, json={
            "content": f"{'@everyone ' if is_result else ''}📢 **{title[:300]}**\n{link}",
            "allowed_mentions": {"parse": ["everyone"] if is_result else []},
        })
        r.raise_for_status()
        time.sleep(2)
    seen.append(link)
    SEEN.write_text(json.dumps(seen))
