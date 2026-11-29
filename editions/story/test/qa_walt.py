"""Walt visit agency, chronology, skip paths and legacy uncertainty.

Advance using rendered buttons only. State is read for synchronization and
assertions. The legacy fixture is explicitly a v1 save, not played evidence.
"""
import os
from functools import partial
from pathlib import Path
from playwright.sync_api import expect, sync_playwright
from qa_doorstep import URL, SAVE, action as base_action, choice as base_choice, until as base_until

# Normal-motion mobile dialogue moves while appearing. Wait for actual
# Playwright actionability, rather than force-clicking or disabling motion;
# prior doorway tests keep their existing one-second limit.
until = partial(base_until, click_timeout=5000)
choice = partial(base_choice, click_timeout=5000)
action = partial(base_action, click_timeout=5000)

ART = Path(os.getenv("BF_TEST_ARTIFACTS", "qa-artifacts"))
SETTINGS = """localStorage.setItem('beingfound.story.settings.v1', JSON.stringify({
    textSpeed:3,reducedMotion:true,music:0,ambience:0,effects:0,notebookPrompts:false
}));"""
OLD = 'Gave his toast at Rosie’s birthday. Twice.'
EXPECTED = {
    "completed": "On Saturday, told Mara he had the card and might read it on Sunday.",
    "declined": "On Saturday, said he had no card and would decide what to do on Sunday.",
    "incomplete": "On Saturday, said he would see what happens on Sunday.",
    "skipped": "Met Walt and June at Ferro’s on Saturday. They were preparing for Rosie’s birthday the next day.",
    "unknown": "Met Walt and June at Ferro’s on Saturday. They were preparing for Rosie’s birthday the next day.",
}
VIEWPORTS = [(360, 640), (390, 844), (820, 1180), (1180, 820),
             (1280, 800), (1440, 900), (1920, 1080)]


def state(page):
    return page.evaluate("BF.state.snapshot()")


def ready(page, chapter):
    until(page, lambda: page.evaluate("(ch)=>BF.state.chapter===ch && !!BF.story.exploring && !BF.story.locked", chapter), chapter)


def named(page, name):
    return page.locator("#screen.show").get_by_role("button", name=name, exact=True)


def begin_visit(page):
    choice(page, "Thanks for telling me. I’ll ask him about it.")
    ready(page, "walt")
    expect(page.locator("#hudTime")).to_contain_text("Tuesday")
    expect(page.locator("#hotspots").get_by_role("button", name="Front door", exact=True)).to_be_attached()


def prepare(page, decision):
    action(page, "walt", "Walt", "Sit down with Walt")
    choice(page, "Ask: “Is it something you’re making?”")
    choice(page, "Mortise and tenon?")
    choice(page, "I’ll watch, if that’s okay.")
    choice(page, "What would you want to say to her?")
    choice(page, decision)


def exit_visit(page, outcome, suffix):
    ready(page, "walt")
    page.screenshot(path=str(ART / f"walt-{suffix}-before-exit.png"))
    if suffix == "early":
        # The front door's semantic hotspot is keyboard reachable; its action
        # is also a real touch target on this emulated phone.
        page.locator("#hotspots").get_by_role("button", name="Front door", exact=True).press("Enter")
        page.locator("#actions.show").get_by_role("button", name="Leave", exact=True).tap()
    else:
        action(page, "walt", "Front door", "Leave")
    ready(page, "outside")
    flags = state(page)["flags"]
    assert flags["waltVisitOutcome"] == outcome, flags


def epilogue(page, outcome, suffix):
    ready(page, "outside")
    expect(page.locator("#hudTime")).to_contain_text("Saturday")
    assert state(page)["flags"].get("waltVisitOutcome", "unknown") == outcome
    action(page, "outside", "Front door", "Head out")
    until(page, lambda: "We’re picking up bread for tomorrow." in page.locator("#dlgText").inner_text(), "Sunday is tomorrow")
    epilogue_line = {
        "completed": "Maybe read it tomorrow.",
        "declined": "No card. I’ll see.",
        "incomplete": "See what happens.",
        "skipped": "Big cake.",
        "unknown": "Big cake.",
    }[outcome]
    until(page, lambda: epilogue_line in page.locator("#dlgText").inner_text(), "outcome-specific dialogue")
    page.screenshot(path=str(ART / f"walt-{suffix}-epilogue.png"))
    ready(page, "outside")
    snap = state(page)
    assert EXPECTED[outcome] in snap["flags"].get("know_walt", []), snap["flags"]
    assert OLD not in snap["flags"].get("know_walt", []) or outcome == "unknown"
    assert not any("He did it, you know" in l["text"] or "Twice counts double" in l["text"] for l in snap["log"])
    page.locator("#btnNotebook").click()
    expect(page.locator("#screen.show")).to_contain_text(EXPECTED[outcome])
    expect(page.locator("#screen.show")).not_to_contain_text(OLD)
    page.wait_for_function("getComputedStyle(document.querySelector('#screen')).opacity === '1'")
    page.screenshot(path=str(ART / f"walt-{suffix}-notebook.png"))
    named(page, "Close").click()
    assert page.evaluate("localStorage.getItem('lifeworld.v1')") == "classroom-rooms"
    assert page.evaluate("sessionStorage.getItem('lifeworld.v1')") == "classroom-guided"


def case(browser, route, viewport):
    context = browser.new_context(viewport=dict(zip(("width", "height"), viewport)), reduced_motion="reduce",
                                  has_touch=viewport[0] < 600)
    errors = []
    try:
        context.add_init_script(SETTINGS.replace("reducedMotion:true", "reducedMotion:false") if route == "completed" else SETTINGS)
        page = context.new_page()
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" and not m.text.startswith("Failed to load resource") else None)
        page.goto(URL)
        page.evaluate("""() => {
            localStorage.setItem('lifeworld.v1', 'classroom-rooms');
            sessionStorage.setItem('lifeworld.v1', 'classroom-guided');
        }""")
        if route == "legacy":
            page.evaluate("([key,data])=>localStorage.setItem(key, JSON.stringify(data))", [SAVE, {
                "version": 1, "chapter": "outside", "from": None, "state": {
                    "flags": {"toastDone": True, "know_walt": [OLD]},
                    "completed": ["walt"], "notebook": ["about"], "log": []}}])
            page.reload()
            page.locator("#screen.show").get_by_role("button", name="Continue").press("Enter")
            epilogue(page, "unknown", route)
            return
        if route == "protected-door":
            page.goto(URL + "?chapter=door&fast=8")
            ready(page, "door")
            page.keyboard.press("Escape")
            expect(named(page, "Resume")).to_be_visible()
            assert named(page, "Skip this chapter").count() == 0
            named(page, "Chapters").click()
            assert named(page, "Skip this chapter").count() == 0
            return
        page.goto(URL + "?chapter=walt&fast=8")
        if route in ("notice-skip", "notice-reload"):
            note = page.locator("#card.show").get_by_role("button", name="Content note")
            expect(note).to_be_visible()
            assert page.locator("#card.show").evaluate("el => +getComputedStyle(el).zIndex > +getComputedStyle(document.querySelector('#fade')).zIndex")
            page.wait_for_function("getComputedStyle(document.querySelector('#card')).opacity === '1'")
            page.screenshot(path=str(ART / "walt-notice-card.png"))
            note.press("Enter")
            expect(page.get_by_role("dialog", name="About this chapter")).to_be_visible()
            assert page.locator("#screen.show").evaluate("el => +getComputedStyle(el).zIndex > +getComputedStyle(document.querySelector('#card')).zIndex")
            page.wait_for_function("getComputedStyle(document.querySelector('#screen')).opacity === '1'")
            page.screenshot(path=str(ART / "walt-notice-dialog.png"))
            page.keyboard.press("Escape")
            expect(note).to_be_focused()
            note.press("Enter")
            named(page, "Back to the story").press("Enter")
            expect(note).to_be_focused()
            note.press("Enter")
            named(page, "Skip this chapter").press("Enter")
            saved = page.evaluate("key=>JSON.parse(localStorage.getItem(key))", SAVE)
            assert saved["chapter"] == "outside"
            assert saved["state"]["flags"]["waltVisitOutcome"] == "skipped"
            assert saved["state"]["completed"].count("walt") == 1
            if route == "notice-reload":
                # Public title/Continue resumes the synchronously persisted skip.
                page.goto(URL + "?fast=8")
                page.locator("#screen.show").get_by_role("button", name="Continue").press("Enter")
            else:
                page.keyboard.press("Enter")
            epilogue(page, "skipped", route)
            return
        if route == "resume-skip-race":
            begin_visit(page)
            page.locator("#btnPause").press("Enter")
            named(page, "Save and return to title").press("Enter")
            # Freeze browser timers, not game state, to make the competing
            # resume/skip fades deterministic even on a loaded runner.
            page.clock.install()
            page.clock.pause_at(page.evaluate("Date.now() + 100"))
            page.locator("#screen.show [data-x=cont]").press("Enter")
            page.keyboard.press("Escape")
            named(page, "Skip this chapter").press("Enter")
            saved = page.evaluate("key=>JSON.parse(localStorage.getItem(key))", SAVE)
            assert saved["chapter"] == "outside"
            assert saved["state"]["flags"]["waltVisitOutcome"] == "skipped"
            page.clock.resume()
            epilogue(page, "skipped", route)
            saved = page.evaluate("key=>JSON.parse(localStorage.getItem(key))", SAVE)
            assert saved["chapter"] == "outside"
            assert saved["state"]["completed"].count("walt") == 1
            return
        if route == "title-skip":
            # Reach the real checkpoint, return to title, use Chapters.
            begin_visit(page)
            page.locator("#btnPause").press("Enter")
            named(page, "Save and return to title").press("Enter")
            named(page, "Chapters").press("Enter")
            named(page, "Skip this chapter").press("Enter")
            epilogue(page, "skipped", route)
            return
        if route == "completed":
            # The normal-motion cue may move, but its button must stay stable.
            until(page, lambda: page.locator("#dialogue.show #dlgNext:not([hidden])").is_visible()
                  and not page.locator("#card.show").is_visible(), "normal-motion Continue")
            control = page.locator("#dialogue.show #dlgNext")
            assert control.evaluate("el => getComputedStyle(el).animationName") == "none"
            assert control.locator("svg").evaluate("el => getComputedStyle(el).animationName") == "nudge"
        begin_visit(page)
        if route == "early":
            exit_visit(page, "incomplete", route)
            epilogue(page, "incomplete", route)
            return
        if route == "declined":
            prepare(page, "Would you rather not make a card?")
            ready(page, "walt")
            # Revisiting Walt is social, not another unsolicited card prompt.
            action(page, "walt", "Walt", "Sit back down with Walt")
            ready(page, "walt")
            assert state(page)["flags"]["waltCardStatus"] == "declined"
            exit_visit(page, "declined", route)
            epilogue(page, "declined", route)
            return
        if route == "postponed":
            prepare(page, "Would you rather leave it for another day?")
            ready(page, "walt")
            assert state(page)["flags"]["waltCardStatus"] == "postponed"
            exit_visit(page, "incomplete", route)
            epilogue(page, "incomplete", route)
            return
        prepare(page, "Would you like to make a card together now?")
        if route == "stopped":
            choice(page, "Would you like to stop here?")
            ready(page, "walt")
            assert state(page)["flags"]["waltCardStatus"] == "incomplete"
            exit_visit(page, "incomplete", route)
            epilogue(page, "incomplete", route)
            return
        if route == "pause-skip":
            until(page, page.locator("#dialogue.show").get_by_role("button", name="Would you like to stop here?").is_visible, "card in progress")
            page.keyboard.press("Escape")
            named(page, "Skip this chapter").press("Enter")
            epilogue(page, "skipped", route)
            return
        choice(page, "Offer a word: “One year?”")
        choice(page, "Ask: “Is it a feeling?”")
        if route == "stopped-late":
            choice(page, "Would you like to stop here?")
            exit_visit(page, "incomplete", route)
            epilogue(page, "incomplete", route)
            return
        choice(page, "“Let’s give Walt a moment.”")
        if route == "put-aside":
            choice(page, "Would you like to put it aside?")
            exit_visit(page, "incomplete", route)
            epilogue(page, "incomplete", route)
            return
        choice(page, "Would you like to keep this card?")
        choice(page, "Shall we leave it there?")
        exit_visit(page, "completed", route)
        epilogue(page, "completed", route)
        # Replaying Walt must not carry the completed visit or card.
        page.locator("#btnPause").click()
        named(page, "Chapters").click()
        page.locator("#screen.show [data-x=go][data-id=walt]").click()
        begin_visit(page)
        assert "waltVisitOutcome" not in state(page)["flags"]
        assert "waltCardStatus" not in state(page)["flags"]
        exit_visit(page, "incomplete", "replay")
        epilogue(page, "incomplete", "replay")
    except Exception:
        page.screenshot(path=str(ART / f"walt-{route}-FAIL.png"))
        print(f"FAIL {route}: {page.locator('#dlgText').inner_text()!r}; state={state(page)}")
        raise
    finally:
        context.close()
        assert not errors, errors


if __name__ == "__main__":
    ART.mkdir(parents=True, exist_ok=True)
    routes = ["early", "declined", "postponed", "stopped", "notice-skip", "title-skip", "pause-skip", "completed", "legacy", "stopped-late", "put-aside", "notice-reload", "protected-door", "resume-skip-race"]
    selected = os.getenv("BF_WALT_CASE")
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv("BF_CHROME"))
        for index, route in enumerate(routes):
            if not selected or selected == route:
                viewport = VIEWPORTS[index % len(VIEWPORTS)]
                case(browser, route, viewport)
                print(f"PASS Walt: {route} at {viewport[0]}x{viewport[1]}")
        browser.close()
