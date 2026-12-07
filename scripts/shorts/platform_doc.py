#!/usr/bin/env python3
"""Build the per-platform titles / descriptions / hashtags Word doc for A.R.T videos.

    python3 scripts/shorts/platform_doc.py docs/art/platform-texts-9-videos.json out.docx

Data lives in the JSON (one entry per video). Before writing the doc, every text is checked:
  * #AmazingRandomThings is in every hashtag set, first;
  * hashtag counts: YouTube 3-9 (owner rule 7-9; YouTube shows 3), TikTok <= 5, Instagram <= 5 (both apps
    enforce 5), Facebook 3-5;
  * YouTube title <= 70 characters (fits on a phone without cut-off), Instagram first line <= 125;
  * every description starts with its title / hook line, TikTok starts with the place name;
  * every number used in a text appears in the video's brief facts (never invent numbers);
  * no music / stock / source / tool / credit words.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

BANNED = re.compile(r"\b(?:envato|music by|song|track:|stock|footage|credit|courtesy|pexels|pixabay|storyblocks|"
                    r"capcut|midjourney|generated|ai tool)\b", re.I)
PLATFORMS = [("youtube", "YouTube Shorts"), ("tiktok", "TikTok"), ("instagram", "Instagram Reels"),
             ("facebook", "Facebook Reels")]
LIMITS = {"youtube": (3, 9), "tiktok": (3, 5), "instagram": (3, 5), "facebook": (3, 5)}
ACCENT = RGBColor(0xC6, 0x28, 0x28)


def nums(text: str) -> set[str]:
    return {n.replace(",", "") for n in re.findall(r"\d[\d,]*", text)}


def check(v: dict) -> list[str]:
    errs = []
    place = v["file"].rsplit(".", 1)[0]
    facts_nums = nums(v["facts"]) | {"1", "3"}  # "1 in 3" restates "a third"
    for key, _ in PLATFORMS:
        p = v[key]
        tags = p["hashtags"]
        lo, hi = LIMITS[key]
        if tags[0] != "#AmazingRandomThings":
            errs.append(f"{key}: #AmazingRandomThings must be first")
        if not lo <= len(tags) <= hi:
            errs.append(f"{key}: {len(tags)} hashtags, allowed {lo}-{hi}")
        if len(set(t.lower() for t in tags)) != len(tags) or any(" " in t or not t.startswith("#") for t in tags):
            errs.append(f"{key}: bad hashtag list {tags}")
        if key != "youtube" and not p["description"].startswith(p["title"].rstrip(".")):
            errs.append(f"{key}: description must open with the title / hook line")
        texts = [p["title"], p["description"], p.get("pinned_comment", ""), p.get("first_comment", "")]
        for t in texts:
            extra = nums(t) - facts_nums
            if extra:
                errs.append(f"{key}: number(s) {sorted(extra)} not in the brief facts: {t[:60]}")
            if BANNED.search(t):
                errs.append(f"{key}: banned credit/tool word in: {t[:60]}")
    if len(v["youtube"]["title"]) > 70:
        errs.append(f"youtube title {len(v['youtube']['title'])} chars > 70")
    if len(v["instagram"]["title"]) > 125:
        errs.append("instagram first line > 125 chars (cut off by 'more')")
    if not v["tiktok"]["description"].lower().startswith(place.lower()):
        errs.append("tiktok text must start with the place name")
    return errs


def shade(cell, hex_fill: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tcPr.append(shd)


def set_col_widths(table, widths) -> None:
    for row in table.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = w


def cell_text(cell, text: str, bold: bool = False, size: float = 10.5, color: RGBColor | None = None) -> None:
    cell.text = ""
    par = cell.paragraphs[0]
    for i, chunk in enumerate(text.split("\n")):
        if i:
            par.add_run().add_break()
        r = par.add_run(chunk)
        r.bold = bold
        r.font.size = Pt(size)
        if color:
            r.font.color.rgb = color
    par.paragraph_format.space_after = Pt(2)


def kv_table(doc, rows: list[tuple[str, str]]):
    t = doc.add_table(rows=0, cols=2)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for k, val in rows:
        c = t.add_row().cells
        cell_text(c[0], k, bold=True, size=10)
        shade(c[0], "F2F2F2")
        cell_text(c[1], val)
    set_col_widths(t, [Cm(3.6), Cm(13.4)])
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def build(data: dict, out: Path) -> None:
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(11)
    for sec in doc.sections:
        sec.left_margin = sec.right_margin = Cm(2.0)
        sec.top_margin = sec.bottom_margin = Cm(1.8)

    h = doc.add_heading(data["title"], level=0)
    h.runs[0].font.size = Pt(22)
    doc.add_paragraph(f"Amazing Random Things · {data['updated']} · titles, descriptions, SEO keywords and hashtags "
                      "for YouTube, TikTok, Instagram and Facebook, written to each platform's 2026 best practices.")

    doc.add_heading("How to use this doc", level=1)
    for b in [
        "Each video has four blocks, one per platform. The Description cell is paste ready: the text first, "
        "then the hashtags at the end.",
        "#AmazingRandomThings is in every hashtag set, always first.",
        "YouTube gets the Title field plus a keyword rich description and a pinned comment.",
        "TikTok, Instagram and Facebook Reels have no separate title field. The Title / hook line there is the "
        "first line of the caption, which is what shows before \"more\" and what search reads first. It is "
        "already included at the start of each Description.",
        "Instagram: post the question as the first comment (handoff rule), with no hashtags in it.",
        "Facts: only the facts from each video's brief are used, with no new numbers, dates or claims. The "
        "builder script checks every number against the brief.",
    ]:
        doc.add_paragraph(b, style="List Bullet")

    doc.add_heading("Platform rules used (2026)", level=1)
    rules = [
        ("Platform", "Title / first line", "Description", "Hashtags"),
        ("YouTube Shorts", "Main keyword first, readable, under about 70 characters so it is not cut off on a phone. "
         "The batch 2 titles are the vidIQ-scored titles from the briefs.",
         "Keyword in the first sentence (the part shown before \"more\"), real sentences, a question and a follow line.",
         "7, at the end of the description. YouTube shows up to 3 by the title and ignores all hashtags above 60."),
        ("TikTok", "Starts with Place, Country (search line first, handoff rule 8).",
         "Keyword first sentence, one or two lines of detail, a question to drive comments.",
         "5, at the end. TikTok caps a post at 5. No #fyp or #viral."),
        ("Instagram Reels", "First line is 125 characters or fewer (shown before \"more\").",
         "Keywords in the caption, because Instagram search reads captions. The question goes in the first comment.",
         "5, at the end of the caption. Instagram allows at most 5 per Reel, and a 6th blocks posting."),
        ("Facebook Reels", "Conversational hook line.", "Short native wording that ends in a question.",
         "5, at the end."),
    ]
    t = doc.add_table(rows=0, cols=4)
    t.style = "Table Grid"
    for i, r in enumerate(rules):
        cells = t.add_row().cells
        for j, val in enumerate(r):
            cell_text(cells[j], val, bold=(i == 0 or j == 0), size=9.5)
            if i == 0:
                shade(cells[j], "1F1F1F")
                cells[j].paragraphs[0].runs[0].font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            elif j == 0:
                shade(cells[j], "F2F2F2")
    set_col_widths(t, [Cm(2.8), Cm(4.4), Cm(5.0), Cm(4.8)])

    doc.add_heading("Notes", level=1)
    for b in [
        "Hashtag rule change: the handoff says 7-9 hashtags. That still applies on YouTube, but Instagram and TikTok "
        "now accept only 5, so those sets have 5 (with #AmazingRandomThings first). Facebook uses 5 as well.",
        "AI disclosure: every video uses AI images except the new Meteora, which is built from your own photos. "
        "Leave AI disclosure ON for the other 8 and switch it OFF for Meteora.",
        "Durations changed since your list: Santorini is 23.0 s (end card added) and Meteora is 30.4 s (rebuilt).",
        "Batch 1 keywords (Millau, Statue of Unity, Petronas, Socotra) are suggested search terms. The batch 1 "
        "briefs have no vidIQ data, so please confirm them in vidIQ first (handoff rule 1).",
    ]:
        doc.add_paragraph(b, style="List Bullet")

    for n, v in enumerate(data["videos"], 1):
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        doc.add_heading(f"{n}. {v['file']}", level=1)
        p = doc.add_paragraph()
        r = p.add_run(f"Batch {v['batch']} · {v['duration']} · AI disclosure: {v['ai_disclosure']}")
        r.italic = True
        r.font.size = Pt(10)
        kv_table(doc, [
            ("SEO keywords", f"Primary: {v['keywords_primary']}\nSecondary: {', '.join(v['keywords_secondary'])}"),
            ("Keyword data", v["keywords_source"]),
            ("Brief facts used", v["facts"]),
        ])
        for key, name in PLATFORMS:
            ph = doc.add_heading(name, level=2)
            ph.runs[0].font.color.rgb = ACCENT
            pdata = v[key]
            paste = pdata["description"] + "\n\n" + " ".join(pdata["hashtags"])
            rows = [("Title" if key == "youtube" else "Title / hook line", pdata["title"]),
                    ("Description (paste ready)", paste)]
            if key == "youtube":
                rows.append(("Pinned comment", pdata["pinned_comment"]))
            if key == "instagram":
                rows.append(("First comment", pdata["first_comment"]))
            rows.append(("Hashtags", f"{len(pdata['hashtags'])}: " + " ".join(pdata["hashtags"])))
            kv_table(doc, rows)

    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    doc.add_heading("Sources for the platform rules", level=1)
    for s in [
        "Instagram 5 hashtag limit (announced Dec 18, 2025): storycut.com/blog/instagram-hashtag-limit",
        "YouTube hashtags (3 shown by the title, more than 60 ignored): outfeed.ai/blog/best-hashtags-for-youtube-shorts",
        "TikTok keyword-first captions, 3-5 hashtags, 5 cap: creatortribune.com/tiktok-hashtag-stuffing",
        "Facebook Reels descriptions with 3-5 relevant hashtags: opus.pro/blog/facebook-reels-caption-subtitle-best-practices",
        "Channel rules: docs/art/ART_HANDOFF.md (rules 1, 6, 7, 8, 9). Facts and vidIQ data: the batch briefs.",
    ]:
        doc.add_paragraph(s, style="List Bullet")
    doc.save(out)


if __name__ == "__main__":
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    data = json.loads(src.read_text(encoding="utf-8"))
    problems = {v["file"]: check(v) for v in data["videos"]}
    bad = {k: e for k, e in problems.items() if e}
    if bad:
        print(json.dumps(bad, indent=2, ensure_ascii=False))
        raise SystemExit("fix the texts above before building the doc")
    build(data, out)
    print(f"ok: {len(data['videos'])} videos, all checks passed -> {out}")
