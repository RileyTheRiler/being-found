"""Overlay painting, owned timers and accessible hotspot targets.

1. Chapter cards: the focused Begin/Continue control must be the element
   painted at its own centre (not covered by the scene fade), in normal and
   reduced motion. Catches the black chapter-card class of bug.
2. Hotspots: activating each accessible hotspot button at its centre must
   resolve, through canvas picking, to the same object. Catches the
   Kettle/Painting and June/Walt mismatches (voice control, switch access).
3. Owned timers: a phone closed and immediately reopened keeps its content
   after the old close animation's cleanup delay.

Uses rendered controls to advance; reads BF state only to synchronise and
assert, as the other Story suites do. `?chapter=` entry is a test entry.
"""
import os
import time
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError, sync_playwright
from qa_doorstep import URL

CHAPTERS = ["noor", "door", "leena", "dele", "walt", "outside"]
SETTINGS = """localStorage.setItem('beingfound.story.settings.v1', JSON.stringify({
    textSpeed:3,music:0,ambience:0,effects:0,notebookPrompts:false,reducedMotion:%s
}));"""

# elementFromPoint skips pointer-events:none layers such as the scene fade, so
# probe with every element hit-testable, stepping past layers that are fully
# transparent or hidden, until the first visibly painted element is found.
PAINTED = """(sel) => {
  const el = document.querySelector(sel); if (!el) return 'missing';
  const r = el.getBoundingClientRect(); if (!r.width || !r.height) return 'zero-size';
  const x = r.left + r.width / 2, y = r.top + r.height / 2;
  const probe = document.createElement('style'); probe.textContent = '*{pointer-events:auto!important}';
  document.head.appendChild(probe);
  const skipped = []; let verdict = 'nothing painted';
  const seen = e => { for (let n = e; n && n.nodeType === 1; n = n.parentElement) { const cs = getComputedStyle(n); if (+cs.opacity < 0.05 || cs.visibility === 'hidden' || cs.display === 'none') return false; } return true; };
  try {
    for (let i = 0; i < 12; i++) {
      const top = document.elementFromPoint(x, y); if (!top) break;
      if (top === el || el.contains(top)) { verdict = 'ok'; break; }
      if (seen(top)) { verdict = 'covered by ' + (top.id || top.className || top.tagName); break; }
      skipped.push([top, top.style.pointerEvents]); top.style.setProperty('pointer-events', 'none', 'important');
    }
  } finally {
    skipped.forEach(([e, v]) => { e.style.pointerEvents = v; }); probe.remove();
  }
  return verdict;
}"""

HOTSPOTS = """() => {
  const W = BF.world, out = [];
  document.querySelectorAll('#hotspots button.hs').forEach(b => {
    if (b.hidden) return;
    const r = b.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
    if (x < 0 || y < 0 || x > innerWidth || y > innerHeight) return;  // off-screen: not centre-activatable
    const own = Object.values(W.objects).find(k => k.name === b.getAttribute('aria-label'));
    const a = own && own.actor && W.actors[own.actor];
    if (a && a.path && a.path.length) return;  // a walking person: target refreshes on a 150 ms throttle
    const o = W.pick(x, y);
    if (!o || o.name !== b.getAttribute('aria-label')) out.push(b.getAttribute('aria-label') + ' -> ' + (o ? o.name : 'nothing'));
  });
  return out;
}"""


def card_case(browser, chapter, reduced):
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    page.add_init_script(SETTINGS % ("true" if reduced else "false"))
    page.goto(URL + f"?chapter={chapter}&fast=6")
    go = page.locator("#card.show .card-go")
    go.wait_for(state="visible", timeout=20000)
    page.wait_for_timeout(1200)  # let the card's own entrance settle
    verdict = page.evaluate(PAINTED, "#card.show .card-go")
    assert verdict == "ok", f"{chapter} card ({'reduced' if reduced else 'normal'} motion): {verdict}"
    page.close()


def explore(page, chapter, seconds=90):
    """Advance with rendered controls until free exploration begins."""
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        if page.evaluate("(ch) => BF.state.chapter === ch && !!BF.story.exploring && !BF.story.locked", chapter):
            return True
        card = page.locator("#card.show .card-go")
        nxt = page.locator("#dialogue.show #dlgNext:not([hidden])")
        first_choice = page.locator("#dialogue.show #dlgChoices button").first
        try:
            if card.is_visible():
                card.click(timeout=2500)
            elif first_choice.is_visible():
                first_choice.click(timeout=2500)
            elif nxt.is_visible():
                nxt.click(timeout=2500)
            else:
                page.wait_for_timeout(100)
        except PlaywrightTimeoutError:
            page.wait_for_timeout(100)  # the control moved or closed; look again
    return False


def hotspot_case(browser, chapter):
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    page.add_init_script(SETTINGS % "true")
    page.goto(URL + f"?chapter={chapter}&fast=6")
    assert explore(page, chapter), f"{chapter}: never reached free exploration"
    page.wait_for_timeout(600)  # allow the throttled hotspot layout to settle
    bad = page.evaluate(HOTSPOTS)
    assert not bad, f"{chapter}: hotspot centres open other objects: {bad}"
    page.close()


def phone_owner_case(browser):
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    page.add_init_script(SETTINGS % "true")
    page.goto(URL + "?chapter=noor&fast=6")
    assert explore(page, "noor")
    # Open, close, and reopen within the 400 ms close animation, as a fast
    # player can. The first close's cleanup must not blank the second phone.
    page.evaluate("""() => { const u = BF.ui;
      u.phone({owner:'Noor', contact:'Test', messages:[{text:'one'}], replies:[{id:'a', label:'Reply A'}]});
    }""")
    page.locator("#phone.show .ph-rep").first.click()
    page.evaluate("""() => { BF.ui.phone({owner:'Noor', contact:'Test', messages:[{text:'two'}], replies:[{id:'b', label:'Reply B'}]}); }""")
    page.wait_for_timeout(700)
    text = page.locator("#phone").inner_text()
    assert "two" in text and "Reply B" in text, f"reopened phone was blanked by an old close: {text!r}"
    page.close()


if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv("BF_CHROME"))
        for ch in ["door", "leena", "dele", "walt", "outside"]:
            for reduced in (False, True):
                card_case(browser, ch, reduced)
            print(f"PASS overlays: {ch} card painted in normal and reduced motion")
        for ch in CHAPTERS:
            hotspot_case(browser, ch)
            print(f"PASS overlays: {ch} hotspot centres resolve to their own objects")
        phone_owner_case(browser)
        print("PASS overlays: reopened phone survives the previous close's cleanup")
        browser.close()
