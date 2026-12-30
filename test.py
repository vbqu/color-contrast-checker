"""Offline integration checks for TintTuner by vbqu."""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))
    p = browser.new_page(offline=True, timezone_id="Europe/Prague",
                         viewport={"width": 1180, "height": 830})
    errors = []
    p.on("pageerror", lambda e: errors.append(str(e)))
    p.set_default_timeout(4000)
    p.goto(Path(__file__).resolve().with_name("index.html").as_uri())
    assert not errors, errors
    if os.getenv("SCREENSHOT"):
        p.screenshot(path="preview.png", full_page=True)
    p.set_viewport_size({"width": 360, "height": 800})
    assert p.evaluate("document.body.scrollWidth <= innerWidth")
    def out():
        return p.input_value("#out")

    p.fill('#fg','#000000')
    p.fill('#bg','#FFFFFF')
    assert p.inner_text('#ratio')=='21.00 : 1'
    p.fill('#fg','#888888')
    assert p.is_visible('#fix')
    p.click('#fix')
    assert p.is_hidden('#fix')
    assert p.inner_text('#checks').count('Pass')>=2
    p.fill('#bg','#abc')
    assert not out()
    p.fill('#bg','#121212')
    p.click('#swap')
    assert '--text: #121212' in out()

    with p.expect_download() as save:
        p.click('#save')
    assert save.value.path().read_text(encoding="utf-8")==out()

    assert not errors, errors
    browser.close()
    print("TintTuner passed")
