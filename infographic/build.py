"""Render the LinkedIn carousel cards to a multi-page PDF.

Each .card section in cards.html is 1080x1350 px (LinkedIn-native portrait).
CSS `page-break-after: always` on .card splits the export into one PDF
page per card. Playwright + headless Chromium produces a fixed-layout PDF
that LinkedIn renders as a swipeable carousel when uploaded as a document.

Usage (from the infographic/ directory):
    python build.py

Requires: playwright (`pip install playwright && playwright install chromium`).
"""
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = Path(__file__).resolve().parent
SOURCE = BASE / "source" / "cards.html"
OUT = BASE / "carousel.pdf"


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(viewport={"width": 1080, "height": 1350})
        page = context.new_page()
        page.goto(SOURCE.as_uri(), wait_until="networkidle")
        page.emulate_media(media="print")
        page.evaluate("document.fonts.ready")
        page.pdf(
            path=str(OUT),
            width="1080px",
            height="1350px",
            print_background=True,
            prefer_css_page_size=False,
            margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
        )
        browser.close()
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
