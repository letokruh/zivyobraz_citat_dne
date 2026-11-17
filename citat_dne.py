"""Bible verse of the day from vira.cz -> zivyObraz (bible_verse, bible_ref).

Standard library only: runs from a systemd user timer (citat-dne.timer), no
Docker, no requests/BeautifulSoup. The import key is ZIVYOBRAZ_API_IMPORT_KEY
in .env next to this file.
"""

import html
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

SOURCE = "https://www.vira.cz/biblicky-citat.php"
TARGET = "https://in.zivyobraz.eu"


def env(name: str) -> str:
    for line in (Path(__file__).with_name(".env")).read_text().splitlines():
        if line.startswith(name + "="):
            return line.split("=", 1)[1].strip().strip("'\"")
    raise SystemExit(f"{name} missing from .env")


def span(page: str, span_id: str) -> str:
    m = re.search(rf'<span[^>]*id="{span_id}"[^>]*>(.*?)</span>', page, re.S)
    if not m:
        raise SystemExit(f"vira.cz changed its page: no span#{span_id}")
    return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()


def main() -> None:
    with urllib.request.urlopen(SOURCE, timeout=30) as r:
        page = r.read().decode("utf-8")
    text, ref = span(page, "biblicky-citat-text"), span(page, "biblicky-citat-citace")
    print(f"{time.ctime()}  {text} {ref}")
    query = urllib.parse.urlencode({"import_key": env("ZIVYOBRAZ_API_IMPORT_KEY"),
                                    "bible_verse": text, "bible_ref": ref})
    with urllib.request.urlopen(f"{TARGET}?{query}", timeout=30) as r:
        print("zivyObraz", r.status)


if __name__ == "__main__":
    main()
