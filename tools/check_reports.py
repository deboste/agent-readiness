#!/usr/bin/env python3
"""Exercise freshly rendered offline reports in Chromium (development only)."""

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/atlas-agent-readiness"
PROJECT = "private-project-8642"
EVIDENCE = "private-evidence-9137"


def render(work, lang):
    # Use Acme as input, not as the renderer under test. Full HTML drops the rubric
    # and adds presentation data that must be regenerated from the current skill.
    source = (ROOT / "docs/examples/acme" / lang / "report.html").read_text(encoding="utf-8")
    payload = re.search(r'<script id="data" type="application/json">(.*?)</script>', source, re.S)
    assert payload, f"Missing Acme input: {lang}"
    data = json.loads(payload[1])
    for key in ("d", "t", "tips", "guides", "report_kind"):
        data.pop(key, None)
    data["rubric"] = json.loads((SKILL / "criteria/model.json").read_text(encoding="utf-8"))["rubric"]
    data["repo"]["name"] = PROJECT
    data["criteria"][0]["evidence"] = EVIDENCE
    # Exercise the component reader without publishing private fixtures.
    gap = {"id": "loop-single-test", "coverage": "representative"}
    part = dict(
        role="Web <b>client</b>",
        app=data["apps"][0]["path"],
        reason="Part of one application",
        findings={
            "tests-unit": dict(status="pass", rationale="Unit checks"),
            "loop-single-test": dict(status="partial", rationale="Limited coverage", evidence=EVIDENCE),
        },
        gaps=[gap],
    )
    data["components"] = [
        dict(part, id="web", path="src/web"),
        dict(part, id="console", path="console", role="Console"),
        dict(part, id="empty", path="empty", findings={}, gaps=[]),
    ]
    data["delivery_evidence"] = dict(
        records=[dict(kind="executed", unit=".", result="yes", date="2026-01-01", revision="a" * 40)]
    )
    results = work / "results.json"
    results.write_text(json.dumps(data), encoding="utf-8")
    for kind in ("full", "summary", "share"):
        dest = work / kind
        cmd = [
            sys.executable,
            SKILL / "scripts/readiness.py",
            "render",
            "--results",
            results,
            "--out",
            dest,
            "--report",
            kind,
            "--formats",
            "html,json,md",
        ]
        if kind == "share":
            cmd.extend(["--include", "level"])
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
        for fmt in ("html", "md", "json"):
            text = (dest / ("report." + fmt)).read_text(encoding="utf-8")
            assert (PROJECT in text) == (kind != "share"), (kind, fmt, "project")
            assert (EVIDENCE in text) == (kind == "full"), (kind, fmt, "evidence")
    assert set(json.loads((work / "share/report.json").read_text(encoding="utf-8"))) == {"level"}
    return data["criteria"]


def fits(page):
    overflow = page.evaluate("""() => [...document.querySelectorAll(
        'html, dialog[open], .current .body, .current summary, .current p, .current button, dialog p, dialog summary'
    )].filter(x => x.clientWidth && x.scrollWidth > x.clientWidth + 1)
      .map(x => [x.tagName, x.className, x.scrollWidth - x.clientWidth])""")
    assert not overflow, (page.url, overflow[:5])


def position(control):
    return control.evaluate("""async x => {
        await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
        const r = x.getBoundingClientRect();
        return [r.x + r.width / 2, r.y + r.height / 2, scrollY, x.closest('dialog')?.scrollTop || 0];
    }""")


def stable(control, before):
    after = position(control)
    assert all(abs(a - b) <= 1 for a, b in zip(before, after)), (control, before, after)


def center(control):
    control.evaluate('x => x.scrollIntoView({block: "center", behavior: "instant"})')
    return position(control)


def toggle(page, selector, leave_open=False):
    details = page.locator(selector).first
    summary = details.locator(":scope > summary")
    point = center(summary)
    for opened in [True] if leave_open else [True, False]:
        # Reuse the original point: locator.click() would follow a moving target.
        page.mouse.click(*point[:2])
        expect(details).to_have_js_property("open", opened)
        stable(summary, point)
        if opened:
            fits(page)


def drawer(page, selector):
    button = page.locator(selector).first
    point = center(button)
    button.click()
    dialog = page.get_by_role("dialog")
    expect(dialog).to_be_visible()
    stable(button, point)
    fits(page)
    if selector == "#info":
        rows = dialog.locator(".record > div")
        expect(dialog.locator(".sheet-head")).not_to_have_css("border-bottom-width", "0px")
        expect(rows.first).to_have_css("border-top-width", "0px")
        expect(rows.nth(1)).not_to_have_css("border-top-width", "0px")
    cid = button.get_attribute("data-criterion")
    if cid:
        title = page.locator(f'details[data-id="{cid}"] summary .t').text_content()
        expect(dialog.get_by_role("heading").first).to_have_text(title)
        toggle(page, "dialog .study")
    page.keyboard.press("Escape")
    expect(dialog).to_be_hidden()
    expect(button).to_be_focused()
    stable(button, point)


def navigate(page, target, via="nav"):
    if via == "dialog":
        page.locator("#menu").tap()
    page.locator(f'{via} a[href="#{target}"]').click()
    expect(page).to_have_url(re.compile(f"#{target}$"))
    expect(page.locator("dialog")).to_be_hidden()
    expect(page.locator("article:visible")).to_have_id(target)
    expect(page.locator("nav [aria-current=page]")).to_have_attribute("href", "#" + target)
    fits(page)


def visible(page):
    return page.locator("details[data-id]:visible").evaluate_all("xs => xs.map(x => x.dataset.id).sort()")


def filters(page, rows, mobile):
    ids = sorted(row["id"] for row in rows)
    assert visible(page) == ids
    expect(page.locator("footer")).to_have_css("border-top-width", "0px")
    for status in ("fail", "unknown", "pass", ""):
        control = page.locator(".mobile-filter select" if mobile else f'button[data-s="{status}"]')
        before = position(control)
        if mobile:
            control.select_option(status)
        else:
            control.click()
        stable(control, before)
        expected = sorted(r["id"] for r in rows if not status or r["status"] == status)
        assert expected and visible(page) == expected, status
    row = rows[0]
    page.locator("#fp").select_option(row["pillar"])
    page.locator("#fl").select_option(str(row["level"]))
    matches = sorted(r["id"] for r in rows if r["pillar"] == row["pillar"] and r["level"] == row["level"])
    assert visible(page) == matches
    search = page.locator("#fq")
    search.fill("no-such-criterion-9147")
    assert visible(page) == []
    expect(page.locator("footer")).not_to_have_css("border-top-width", "0px")
    search.press("Escape")
    assert visible(page) == matches
    page.locator("#reset").click()
    assert visible(page) == ids
    return row["id"]


def printing(page, cid, total):
    page.locator("#fq").fill(cid)
    assert visible(page) == [cid]
    opened = page.locator("details[open]").count()
    page.emulate_media(media="print")
    page.evaluate("""() => addEventListener('beforeprint', () => {
        window.printState = ['article', 'details[data-id] .procedure'].map(selector =>
            [...document.querySelectorAll(selector)].filter(x => x.getBoundingClientRect().height > 0).length);
    }, {once: true})""")
    pdf = page.pdf(format="A4")
    assert pdf.startswith(b"%PDF-")
    assert page.evaluate("window.printState") == [page.locator("article").count(), total]
    page.emulate_media(media="screen")
    expect(page.locator("#fq")).to_have_value(cid)
    assert visible(page) == [cid]
    expect(page.locator("details[open]")).to_have_count(opened)
    expect(page.locator(f'details[data-id="{cid}"] .procedure')).to_be_visible()


def simulation(page):
    trigger = page.locator("#simulate")
    point = center(trigger)
    trigger.click()
    result = page.locator(".sim output strong")
    expect(result).to_have_text(re.compile(r"2 → 2$"))
    page.locator("#suggest").click()
    expect(result).to_have_text(re.compile(r"2 → 3$"))
    assert page.locator(".sim input:checked").count() > 0
    fits(page)
    page.locator("#clear-sim").click()
    expect(page.locator(".sim input:checked")).to_have_count(0)
    expect(result).to_have_text(re.compile(r"2 → 2$"))
    page.keyboard.press("Escape")
    expect(trigger).to_be_focused()
    stable(trigger, point)


def profile(page):
    radar = page.locator("#pillars .radar")
    expect(radar).to_be_visible()
    expect(radar.locator("[data-spoke]")).to_have_count(11)
    pillars = json.loads(page.locator("script#data").text_content())["pillars"]
    unknown = {
        p["id"]
        for p in pillars
        if p["counts"]["unknown"] and p["counts"]["unknown"] == p["criteria"] - p["counts"]["na"]
    }
    for name in unknown:
        expect(radar.locator(f'[data-spoke="{name}"] .value')).to_have_text("?")
    scored = sorted(p["id"] for p in pillars if p["rate"] is not None and p["id"] not in unknown)
    plotted = radar.locator("[data-spoke]:has(circle)").evaluate_all("xs => xs.map(x => x.dataset.spoke).sort()")
    assert plotted == scored, (page.url, plotted, scored)


def overview(page):
    # The next visible element after the level must be the decision, even on mobile.
    assert page.locator("#overview > .hero").evaluate("""hero => {
        let next = hero.nextElementSibling;
        while (next && !next.getClientRects().length) next = next.nextElementSibling;
        return !!next && next.classList.contains('decision');
    }"""), page.url
    expect(page.locator("#overview > .decision + #pillars")).to_have_count(1)
    payload = json.loads(page.locator("script#data").text_content())
    if len(payload["d"]["priorities"]) >= 2:
        expect(page.locator(".attention .reading")).to_have_count(2)
    else:
        assert page.locator(".attention .reading").count() <= 2
    version = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["version"]
    assert payload["render_version"] == version
    expect(page.locator("footer")).to_contain_text("Atlas Agent Readiness " + version)
    if payload["skill_version"] != version:
        expect(page.locator("#metadata")).to_contain_text(payload["skill_version"])
    assert "delegation_lines" not in payload
    if payload.get("delegation", {}).get("task"):
        task = payload["delegation"]["task"]
        assert task in page.locator("#method").text_content()
        assert task not in page.locator("#overview").text_content()
    for key, note in payload.get("criterion_notes", {}).items():
        assert "".join(note.split()) in "".join(
            page.locator(f'details.c[data-id="{key}"] .body').text_content().split()
        )


def component_reader(page):
    expect(page.locator("#components .part")).to_have_count(3)
    expect(page.locator("#components .part-gap")).to_have_count(1)
    expect(page.locator(".part-gap code")).to_have_text(["web", "console"])
    expect(page.locator(".part-name strong").first).to_have_text("Web <b>client</b>")
    expect(page.locator(".part-empty")).to_be_visible()
    expect(page.locator(".part-print")).not_to_be_visible()
    page.emulate_media(media="print")
    expect(page.locator(".part-print tbody tr")).to_have_count(3)
    expect(page.locator(".part-print tbody tr").first.locator("td")).to_have_text(["1", "1", "0", "0", "0"])
    expect(page.locator(".part-print")).to_be_visible()
    expect(page.locator(".part-head")).not_to_be_visible()
    page.emulate_media(media="screen")
    counts = page.locator(".part").first.locator(".part-value")
    assert counts.evaluate_all("xs => xs.map(x => x.lastChild.textContent)") == ["1", "1", "0", "0", "0"]
    toggle(page, ".part", leave_open=True)
    toggle(page, ".part-check", leave_open=True)
    expect(page.locator(".part-check .part-source").first).to_contain_text(EVIDENCE)
    page.locator(".part > summary").first.press("Enter")
    expect(page.locator(".part-check").first).not_to_be_visible()
    toggle(page, ".review")
    toggle(page, ".review:last-child")


def exercise(page, work, lang, rows, mobile):
    page.goto((ROOT / "docs/self-assessment" / lang / "report.html").as_uri())
    overview(page)
    profile(page)
    fits(page)
    data = json.loads(page.locator("script#data").text_content())
    if data["level"]["achieved"] == 5 and data["actions"]:
        top = next(row for row in data["levels"] if row["level"] == 5)
        expect(page.locator(".goal .target b")).to_have_text(re.compile(rf"^{round(top['rate'] * 100)}\s*%$"))
        expect(page.locator(".goal .bar")).to_be_visible()
        if not data["priorities"] and any(a["level"] == 5 and a["counted"] for a in data["actions"]):
            ids = {a["id"] for a in data["actions"] if a["level"] == 5}
            links = page.locator(".attention .reading").evaluate_all("xs => xs.map(x => x.dataset.criterion)")
            assert ids.intersection(links)
            if data["d"].get("risk_id"):
                risk = data["d"]["risk_id"]
                assert risk in links
                finding = next(c for c in data["criteria"] if c["id"] == risk)
                if finding.get("rationale"):
                    assert data["d"]["risk"] == finding["rationale"]
        page.locator(".goal .primary").click()
        expect(page.locator("article:visible")).to_have_id("next")
        for lead in data["d"]["rest"]:
            for action in lead["actions"]:
                key = action["id"]
                if page.locator(f'.attention [data-criterion="{key}"]').count():
                    expect(page.locator(f'#plan .grp[open] [data-criterion="{key}"]').first).to_be_visible()
        page.locator("#simulate").click()
        page.locator(".sim input").first.check()
        expect(page.locator(".sim .result")).to_contain_text(re.compile(r"%.*→.*%"))
        page.keyboard.press("Escape")
    for kind in ("share", "summary", "full"):
        page.goto((work / kind / "report.html").as_uri())
        expect(page.locator("html")).to_have_attribute("lang", lang)
        expect(page.locator("main")).to_be_visible()
        if kind == "share":
            expect(page.locator("script, a[href]")).to_have_count(0)
        else:
            expect(page.locator("#overview")).to_be_visible()
            overview(page)
            profile(page)
        if kind != "full":
            expect(page.locator("#simulate")).to_have_count(0)
        fits(page)
    component_reader(page)
    drawer(page, "#levels")
    drawer(page, "#info")
    drawer(page, "#overview button[data-criterion]")
    toggle(page, ".distribution")
    navigate(page, "next", "#overview")
    drawer(page, "#steps button[data-criterion]")
    toggle(page, ".assumption")
    toggle(page, ".scenario")
    simulation(page)
    navigate(page, "method", "dialog" if mobile else "nav")
    navigate(page, "since", "dialog" if mobile else "nav")
    plot = page.locator(".trend svg")
    page.wait_for_function("""() => {
        const svg = document.querySelector('.trend svg');
        return svg.viewBox.baseVal.width <= svg.clientWidth + 1;
    }""")
    labels = plot.locator("text")
    assert labels.evaluate_all("""xs => xs.every(x => {
        const box = x.getBoundingClientRect(), chart = x.ownerSVGElement.getBoundingClientRect();
        return box.left >= chart.left && box.right <= chart.right && box.height >= 11;
    })""")
    plot.locator(".pt").last.focus()
    expect(page.locator(".trend .tip")).to_be_visible()
    page.keyboard.press("Tab")
    toggle(page, ".vals", leave_open=True)
    expect(page.locator(".vals")).to_have_css("border-bottom-width", "0px")
    expect(page.locator(".vals tbody tr:last-child td").first).to_have_css("border-bottom-width", "0px")
    assert page.locator(".vals .tw").evaluate("x => x.scrollWidth <= x.clientWidth")
    assert page.locator(".vals tbody td").evaluate_all("""cells => cells.every(cell => {
        const range = document.createRange();
        range.selectNodeContents(cell.querySelector("code") || cell);
        return cell.scrollWidth <= cell.clientWidth && range.getClientRects().length <= 1;
    })""")
    page.locator(".vals > summary").click()
    drawer(page, "#since button[data-criterion]")
    navigate(page, "criteria")
    page.reload()
    expect(page.locator("#criteria")).to_be_visible()
    cid = filters(page, rows, mobile)
    card = f'details[data-id="{cid}"]'
    toggle(page, card)
    toggle(page, card, leave_open=True)
    toggle(page, card + " .study", leave_open=True)
    expect(page.locator(card + " .procedure")).to_be_visible()
    if not mobile:
        printing(page, cid, len(rows))
        page.locator("#fq").fill("")
    page.locator("#criteria details").evaluate_all("xs => xs.forEach(x => x.open = true)")
    fits(page)


def main():
    if not __debug__:
        sys.exit("Browser checks require Python assertions. Remove -O or PYTHONOPTIMIZE.")
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        with pw.chromium.launch(ignore_default_args=["--hide-scrollbars"]) as browser:
            for lang in ("fr", "en"):
                work = Path(tmp) / lang
                work.mkdir()
                rows = render(work, lang)
                for width, height in ((1440, 900), (320, 640), (360, 740), (390, 844)):
                    print(lang, width, flush=True)
                    mobile = width < 760
                    errors = []
                    with browser.new_page(
                        viewport=dict(width=width, height=height),
                        offline=True,
                        is_mobile=mobile,
                        has_touch=mobile,
                        locale=lang,
                    ) as page:
                        page.set_default_timeout(5000)
                        page.on("pageerror", lambda e: errors.append(str(e)))
                        page.on("requestfailed", lambda r: errors.append(r.failure))
                        page.on("console", lambda m: errors.append(m.text) if m.type in ("warning", "error") else None)
                        exercise(page, work, lang, rows, mobile)
                    assert not errors, errors[:3]


if __name__ == "__main__":
    main()
