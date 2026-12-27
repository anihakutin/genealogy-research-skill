"""Check the fictional standalone demo in Chromium and refresh the README images."""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1] / "design"
URL = "https://demo.invalid/"
DEMO = (ROOT / "demo.html").read_text(encoding="utf-8")


def capture(page, name):
    page.screenshot(path=ROOT / "screenshots" / (name + ".jpg"), quality=92)


def check_map(page, width, height):
    page.set_viewport_size({"width": width, "height": height})
    page.goto(URL + "?view=map&year=1913")
    page.wait_for_selector("#townList")
    page.select_option("#zone", "-1")
    assert page.input_value("#yearPick") == "1913"
    head, card, clock, town = [
        page.locator("#" + node).bounding_box()
        for node in ["mapHead", "mapCard", "clockBar", "townList"]
    ]
    assert head["y"] + head["height"] < card["y"]
    assert card["y"] + card["height"] < clock["y"]
    assert town["width"] > 120 and town["height"] >= 44
    assert page.locator(".labels span").evaluate_all("""labels => labels.every(label =>
        [...document.querySelectorAll('.ticks i')].some(tick =>
          tick.style.left === label.style.left))""")
    if width in (1440, 390):
        page.select_option("#zone", "0" if width == 1440 else "-2")
        capture(page, "timeline" if width == 1440 else "map-mobile")
    page.click("#nextYear")
    assert page.input_value("#yearPick") == "1915"
    page.select_option("#townList", "0")
    page.click("#allHistory")
    page.click('button[data-year="1913"]')
    page.click("#peek")
    page.click("#runYears")
    page.click("#runYears")
    page.click("nav button:first-child")


def check_archive(page):
    for width, height in [(1440, 900), (390, 844)]:
        page.set_viewport_size({"width": width, "height": height})
        page.goto(URL + "?view=tree")
        capture(page, "fan-desktop" if width == 1440 else "fan-mobile")
        if width == 1440:
            page.locator('[aria-label="Isaac Vale"]').press("Enter")
            page.wait_for_selector("#profile[open]")
            capture(page, "person-detail")
            page.goto(URL + "?view=summary")
            capture(page, "summary")
        page.goto(URL + "?view=artifacts")
        if width == 1440:
            capture(page, "artifacts")
        page.select_option('[aria-label="Type"]', "Newspapers")
        assert page.locator(".record").count() == 2
        page.select_option('[aria-label="Place"]', "London")
        page.fill('input[type="search"]', "Isaac")
        assert page.locator(".record").count() == 1
        page.click(".record")
        assert "evening crew" in page.inner_text("#sourceCopy")
        page.keyboard.press("Escape")


if __name__ == "__main__":
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        page = browser.new_page(reduced_motion="reduce")
        page.set_default_timeout(5000)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        # Render the local demo without a web server or network access.
        page.route("**/*", lambda route: route.fulfill(
            status=200, content_type="text/html; charset=utf-8", body=DEMO
        ) if route.request.url.startswith(URL) else route.abort())
        for size in [(1440, 860), (390, 844), (320, 568), (844, 390)]:
            check_map(page, *size)
        check_archive(page)
        assert not errors, errors
        browser.close()
