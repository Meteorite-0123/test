import html
import re
import requests

CHANNELS = [
    ("NOW TV", "https://ornek-kaynak-sayfa.com/nowtv"),
]

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://google.com/"
}

lines = ["#EXTM3U"]

for name, url in CHANNELS:
    try:
        r = requests.get(url, headers=HEADERS, timeout=15)
        text = html.unescape(r.text).replace("\\/", "/")
        match = re.search(r'https?://[^\s"\'<>]+\.m3u8(?:\?[^\s"\'<>]*)?', text)
        if match:
            m3u8_url = match.group(0).rstrip("\\")
            lines.append(f'#EXTINF:-1,{name}')
            lines.append(m3u8_url)
    except Exception:
        pass

with open("playlist.m3u8", "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
