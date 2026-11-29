"""Draft prototype: rendered controls only, state reads for assertions.
Run against served branch build: python3 editions/story/test/qa_dele_prototype.py
"""
import os
from playwright.sync_api import sync_playwright, expect
from qa_doorstep import URL, action, choice, hotspot, until
from qa_overlays import SETTINGS

def run_case(browser, route, reduced, viewport):
    page = browser.new_page(viewport=viewport)
    page.add_init_script(SETTINGS % ("true" if reduced else "false"))
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(URL + "?chapter=dele&fast=6")
    hotspot(page, "dele", "Practice board")
    if route != "untouched":
        action(page, "dele", "Practice board", "Paint one line on scrap card")
        hotspot(page, "dele", "Practice board")
        assert page.evaluate("BF.state.flags.deleTracePainted === true && BF.world.state.board.sample === true")
        if route == "share":
            action(page, "dele", "Front door", "Decide what to do with the painted card")
            choice(page, "Slip it under Noor’s door")
            hotspot(page, "dele", "Sofa")
            assert page.evaluate("BF.state.flags.deleTraceShared === true && BF.world.state.board.sample === false")
        else:
            action(page, "dele", "Front door", "Decide what to do with the painted card")
            choice(page, "Keep it here")
            hotspot(page, "dele", "Sofa")
            assert page.evaluate("BF.state.flags.deleTraceShared === false && BF.world.state.board.sample === true")
    assert not page.evaluate("BF.state.flags.readPhone")
    action(page, "dele", "Sofa", "Lie down for the night")
    walt_card = page.locator("#card.show").filter(has=page.get_by_role("heading", name="The Words Between Us", exact=True))
    note = walt_card.get_by_role("button", name="Content note", exact=True)
    # Rest advances on its own, so the dialogue driver could click Begin.
    expect(note).to_be_visible(timeout=60_000)
    note.click()
    page.get_by_role("button", name="Skip this chapter", exact=True).click()
    hotspot(page, "outside", "Front door")
    assert page.evaluate("BF.world.state.deleTrace.here") == (route == "share")
    if route == "share":
        action(page, "outside", "Table", "Look at the painted card")
        until(page, lambda: "single gold line" in page.locator("#dlgText").inner_text(), "Noor observes trace")
        assert "single gold line" in page.locator("#dlgText").inner_text()
    else:
        assert page.locator('#hotspots button[aria-label="Table"]').count() == 0
    assert not errors, errors
    page.close()

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv("BF_CHROME"))
        for route in ("untouched", "keep", "share"):
            for reduced, viewport in ((True, {"width": 390, "height": 844}), (False, {"width": 1440, "height": 900})):
                run_case(browser, route, reduced, viewport)
                print("PASS Dele prototype", route, reduced, viewport)
        browser.close()
