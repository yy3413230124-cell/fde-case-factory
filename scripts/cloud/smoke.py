"""Exercise Chromium and Factory on a disposable SVG/PNG article, never historical cases."""
import sys
from pathlib import Path

import fitz
from PIL import Image
from playwright.sync_api import sync_playwright

from fdecase.publishing.renderer import render_html, render_pdf
from fdecase.workspace import create_workspace


def main() -> None:
    root = Path(sys.argv[1])
    ws = create_workspace(root / "factory", "cloud-smoke", "Cloud smoke", "technical")
    assets = ws / "assets" / "diagrams"
    assets.mkdir(parents=True, exist_ok=True)
    (assets / "check.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="96" height="40">'
        '<rect width="96" height="40" fill="#627e6d"/></svg>', encoding="utf-8"
    )
    Image.new("RGB", (96, 40), "#dce3df").save(assets / "check.png")
    (ws / "article.md").write_text(
        "# Factory cloud smoke\n\nFresh test page. 中文出版。\n\n"
        "![Vector](assets/diagrams/check.svg)\n\n![Raster](assets/diagrams/check.png)\n",
        encoding="utf-8",
    )
    html = render_html(ws)
    pdf = render_pdf(ws)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        print(f"Chromium {browser.version}")
        page = browser.new_page()
        page.set_default_timeout(8000)
        page.set_content('<button onclick="this.textContent=\'Clicked\'">Verify</button>')
        page.get_by_role("button", name="Verify").click()
        assert page.get_by_role("button", name="Clicked").count() == 1
        for width in (1440, 390):
            page.set_viewport_size({"width": width, "height": 900})
            page.goto(html.as_uri())
            for image in page.locator(".article-figure img").all():
                image.scroll_into_view_if_needed()
            page.wait_for_function(
                "[...document.querySelectorAll('.article-figure img')]"
                ".filter(i => i.complete && i.naturalWidth > 0).length === 2"
            )
        browser.close()
    with fitz.open(pdf) as document:
        assert len(document) >= 1
        assert "Factory cloud smoke" in "".join(page.get_text() for page in document)
        assert "中文出版" in "".join(page.get_text() for page in document)
        assert document[0].get_pixmap().width > 0
    print(f"HTML {html.stat().st_size} bytes; PDF {pdf.stat().st_size} bytes; SVG + PNG decoded")


if __name__ == "__main__":
    main()
