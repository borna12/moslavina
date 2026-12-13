#!/usr/bin/env python3
"""Generira Word dokument s pitanjima, odgovorima i objašnjenjima kvizova."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
JS_PATH = ROOT / "assets" / "js" / "data" / "kvizovi.js"
OUT = ROOT / "kvizovi-moslavina-pitanja-odgovori.docx"

GREEN = RGBColor(0x1B, 0x3A, 0x2D)
MOSS = RGBColor(0x4A, 0x72, 0x59)
CLAY = RGBColor(0xB3, 0x54, 0x2F)
GREY = RGBColor(0x5D, 0x74, 0x67)
LIGHT = RGBColor(0x8F, 0xB0, 0x9A)

LETTERS = ["A", "B", "C", "D"]

IMAGE_DIR = ROOT / "_skripte" / "slike" / "kviz"
IMAGES = {
    ("stijene", 3): {
        "file": "gnajs.jpg",
        "caption": "Gnajs s očima (augen gnajs). Foto: Darla Sondrol / Wikimedia Commons, CC0.",
        "url": "https://commons.wikimedia.org/wiki/File:Augen_gneiss_(GeoDIL_number_-_338).jpg",
        "author": "Darla Sondrol",
        "license": "CC0",
    },
    ("stijene", 4): {
        "file": "gabro.jpg",
        "caption": "Gabro. Foto: Wilson44691 (Mark A. Wilson) / Wikimedia Commons, javno dobro.",
        "url": "https://commons.wikimedia.org/wiki/File:GabbroRockCreek1.jpg",
        "author": "Wilson44691 (Mark A. Wilson)",
        "license": "javno dobro",
    },
    ("stijene", 5): {
        "file": "andaluzit.jpg",
        "caption": "Andaluzit (hijastolit), presjek kristala. Foto: Vassil / Wikimedia Commons, javno dobro.",
        "url": "https://commons.wikimedia.org/wiki/File:Chiastolite_2581.jpg",
        "author": "Vassil",
        "license": "javno dobro",
    },
    ("stijene", 8): {
        "file": "kalkarenit.jpg",
        "caption": "Kalkarenit, Anderson Road, otok Lord Howe. Foto: Granitethighs / Wikimedia Commons, CC BY-SA 3.0.",
        "url": "https://commons.wikimedia.org/wiki/File:Calcarenite_AndersonSt2_LordHoweIsland_5June2011.jpg",
        "author": "Granitethighs",
        "license": "CC BY-SA 3.0",
    },
}


def load_quizzes() -> dict:
    node_code = (
        "const fs=require('fs'),vm=require('vm');"
        "const src=fs.readFileSync(process.argv[1],'utf8');"
        "const ctx={window:{}};vm.createContext(ctx);vm.runInContext(src,ctx);"
        "process.stdout.write(JSON.stringify(ctx.window.KVIZOVI));"
    )
    raw = subprocess.check_output(["node", "-e", node_code, str(JS_PATH)])
    return json.loads(raw.decode("utf-8"))


def set_cell_shading(cell, fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def add_page_field(paragraph) -> None:
    run = paragraph.add_run()
    fld_char1 = OxmlElement("w:fldChar")
    fld_char1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    fld_char2 = OxmlElement("w:fldChar")
    fld_char2.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char1)
    run._r.append(instr)
    run._r.append(fld_char2)


def add_hyperlink(paragraph, url: str, text: str) -> None:
    part = paragraph.part
    r_id = part.relate_to(url, RT.HYPERLINK, is_external=True)
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "1B3A2D")
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    r_pr.append(color)
    r_pr.append(underline)
    new_run.append(r_pr)
    text_el = OxmlElement("w:t")
    text_el.text = text
    new_run.append(text_el)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)


def add_bottom_rule(paragraph, color: str = "D9EFE4") -> None:
    p_pr = paragraph._p.get_or_add_pPr()
    p_bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "8")
    bottom.set(qn("w:color"), color)
    p_bdr.append(bottom)
    p_pr.append(p_bdr)


def style_document(doc: Document) -> None:
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(0x12, 0x26, 0x1E)
    normal.paragraph_format.space_after = Pt(4)
    normal.paragraph_format.line_spacing = 1.12

    for name, size, color in [
        ("Title", 28, GREEN),
        ("Heading 1", 21, GREEN),
        ("Heading 2", 13, GREEN),
    ]:
        style = doc.styles[name]
        style.font.name = "Georgia"
        style.font.size = Pt(size)
        style.font.color.rgb = color
        style.font.bold = False if name != "Heading 2" else True
        style.paragraph_format.space_before = Pt(0 if name == "Title" else 12)
        style.paragraph_format.space_after = Pt(6 if name == "Title" else 8)
        style.paragraph_format.keep_with_next = True

    # The built-in Word Title style has a blue accent border; use the portal green.
    title_p_pr = doc.styles["Title"].element.get_or_add_pPr()
    for p_bdr in title_p_pr.findall(qn("w:pBdr")):
        for bottom in p_bdr.findall(qn("w:bottom")):
            bottom.set(qn("w:color"), "1B3A2D")
            if qn("w:themeColor") in bottom.attrib:
                del bottom.attrib[qn("w:themeColor")]


def add_cover(doc: Document, quizzes: dict) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(50)
    run = p.add_run("MOSLAVINA · EDUKATIVNI PORTAL")
    run.font.name = "Calibri"
    run.font.size = Pt(9)
    run.font.bold = True
    run.font.color.rgb = MOSS

    title = doc.add_paragraph(style="Title")
    title.add_run("Kvizovi o Moslavačkoj gori")
    title_pr = title._p.get_or_add_pPr()
    for border in title_pr.findall(qn("w:pBdr")):
        title_pr.remove(border)

    subtitle = doc.add_paragraph()
    subtitle.paragraph_format.space_after = Pt(18)
    run = subtitle.add_run("Pitanja, točni odgovori i objašnjenja")
    run.font.name = "Georgia"
    run.font.size = Pt(15)
    run.font.italic = True
    run.font.color.rgb = CLAY

    intro = doc.add_paragraph()
    intro.paragraph_format.space_after = Pt(10)
    intro.add_run(
        "Dokument okuplja sva pitanja iz četiriju kvizova na portalu Moslavina. "
        "Uz svako pitanje navedeni su ponuđeni odgovori, točan odgovor i kratko objašnjenje. "
        "Točni odgovori označeni su zelenom bojom."
    )

    table = doc.add_table(rows=1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    hdr = table.rows[0].cells
    for cell, text in zip(hdr, ["Kviz", "Pitanja", "Format"]):
        cell.text = ""
        p = cell.paragraphs[0]
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_shading(cell, "1B3A2D")

    for quiz in quizzes.values():
        row = table.add_row().cells
        row[0].text = quiz["naslov"]
        row[1].text = str(len(quiz["pitanja"]))
        row[2].text = "Da / Ne" if quiz.get("mode") == "truefalse" else "Višestruki izbor"
        for cell in row:
            for p in cell.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(9)

    note = doc.add_paragraph()
    note.paragraph_format.space_before = Pt(12)
    run = note.add_run(
        "Pitanja su preuzeta iz kvizova na portalu. Objašnjenja su dio istih sadržaja "
        "i mogu se koristiti za ponavljanje, nastavu ili provjeru znanja."
    )
    run.font.size = Pt(9)
    run.font.color.rgb = GREY


def add_quiz(doc: Document, index: int, key: str, quiz: dict) -> None:
    doc.add_page_break()
    h = doc.add_heading(level=1)
    h.add_run(f"{index}. {quiz['naslov']}")

    meta = doc.add_paragraph()
    meta.paragraph_format.space_after = Pt(2)
    run = meta.add_run(
        f"{len(quiz['pitanja'])} pitanja · "
        + ("točno / netočno" if quiz.get("mode") == "truefalse" else "višestruki izbor")
    )
    run.font.size = Pt(9)
    run.font.bold = True
    run.font.color.rgb = MOSS

    desc = doc.add_paragraph()
    desc.paragraph_format.space_after = Pt(12)
    run = desc.add_run(quiz.get("opis") or quiz.get("kratko") or "")
    run.font.size = Pt(10)
    run.font.color.rgb = GREY

    for n, q in enumerate(quiz["pitanja"], start=1):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_together = True
        p.paragraph_format.keep_with_next = True
        run = p.add_run(f"{n}. ")
        run.bold = True
        run.font.color.rgb = CLAY
        run = p.add_run(q["q"])
        run.bold = True

        mode = quiz.get("mode")
        correct_idx = q["a"]
        if mode == "truefalse":
            options = ["Da", "Ne"]
            labels = ["", ""]
        else:
            options = q.get("o", [])
            labels = LETTERS[: len(options)]

        for i, (label, option) in enumerate(zip(labels, options)):
            op = doc.add_paragraph()
            op.paragraph_format.left_indent = Cm(0.65)
            op.paragraph_format.space_after = Pt(1)
            op.paragraph_format.keep_together = True
            op.paragraph_format.keep_with_next = True
            if label:
                lab = op.add_run(f"{label}) ")
                lab.bold = True
            run = op.add_run(option)
            if i == correct_idx:
                if label:
                    lab.font.color.rgb = GREEN
                run.font.color.rgb = GREEN
                run.bold = True

        ans = doc.add_paragraph()
        ans.paragraph_format.left_indent = Cm(0.65)
        ans.paragraph_format.space_before = Pt(4)
        ans.paragraph_format.space_after = Pt(2)
        ans.paragraph_format.keep_together = True
        ans.paragraph_format.keep_with_next = True
        run = ans.add_run("Točan odgovor: ")
        run.bold = True
        run.font.color.rgb = GREEN
        if mode == "truefalse":
            answer = options[correct_idx]
        else:
            answer = f"{labels[correct_idx]}) {options[correct_idx]}"
        run = ans.add_run(answer)
        run.bold = True
        run.font.color.rgb = GREEN

        exp = doc.add_paragraph()
        exp.paragraph_format.left_indent = Cm(0.65)
        exp.paragraph_format.space_after = Pt(8)
        exp.paragraph_format.keep_together = True
        exp.paragraph_format.keep_with_next = True
        run = exp.add_run("Objašnjenje: ")
        run.bold = True
        run.font.size = Pt(9.5)
        run.font.color.rgb = MOSS
        run = exp.add_run(q.get("e", ""))
        run.font.size = Pt(9.5)
        run.font.color.rgb = GREY

        image = IMAGES.get((key, n))
        if image:
            image_path = IMAGE_DIR / image["file"]
            if image_path.exists():
                pic = doc.add_paragraph()
                pic.alignment = WD_ALIGN_PARAGRAPH.CENTER
                pic.paragraph_format.space_before = Pt(4)
                pic.paragraph_format.space_after = Pt(2)
                pic.paragraph_format.keep_together = True
                pic.paragraph_format.keep_with_next = True
                pic.add_run().add_picture(str(image_path), width=Cm(7.2))
                cap = doc.add_paragraph()
                cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                cap.paragraph_format.space_after = Pt(8)
                cap.paragraph_format.keep_together = True
                cap.paragraph_format.keep_with_next = True
                run = cap.add_run(image["caption"])
                run.font.size = Pt(8)
                run.font.italic = True
                run.font.color.rgb = GREY

        add_bottom_rule(exp)


def answer_text(quiz: dict) -> list[str]:
    out = []
    for q in quiz["pitanja"]:
        if quiz.get("mode") == "truefalse":
            out.append("Da" if q["a"] == 0 else "Ne")
        else:
            out.append(LETTERS[q["a"]])
    return out


def add_answer_key(doc: Document, quizzes: dict) -> None:
    doc.add_page_break()
    doc.add_heading("Ključ odgovora", level=1)
    p = doc.add_paragraph()
    run = p.add_run("Brza provjera bez objašnjenja, za nastavnike ili samostalno označavanje.")
    run.font.size = Pt(10)
    run.font.color.rgb = GREY

    table = doc.add_table(rows=1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = table.rows[0].cells
    for cell, text in zip(hdr, ["Kviz", "Pitanja 1–6", "Pitanja 7–12"]):
        cell.text = ""
        p = cell.paragraphs[0]
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_shading(cell, "1B3A2D")

    for quiz in quizzes.values():
        answers = answer_text(quiz)
        row = table.add_row().cells
        row[0].text = quiz["naslov"]
        row[1].text = " · ".join(f"{i + 1} {a}" for i, a in enumerate(answers[:6]))
        row[2].text = " · ".join(f"{i + 7} {a}" for i, a in enumerate(answers[6:]))
        for cell in row:
            for p in cell.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(8.5)

    note = doc.add_paragraph()
    note.paragraph_format.space_before = Pt(14)
    run = note.add_run(
        "Izvor pitanja i objašnjenja: edukativni portal Moslavina, kvizovi o Moslavačkoj gori. "
        "Za sadržaj provjeri i primarne izvore navedene na stranici Izvori."
    )
    run.font.size = Pt(8.5)
    run.font.italic = True
    run.font.color.rgb = GREY


def add_image_sources(doc: Document) -> None:
    doc.add_page_break()
    doc.add_heading("Izvori slika", level=1)
    p = doc.add_paragraph()
    run = p.add_run(
        "Slike u dokumentu preuzete su s Wikimedia Commonsa. Licenca je navedena uz svaku sliku; "
        "za daljnju upotrebu provjeri uvjete pojedine licence."
    )
    run.font.size = Pt(9.5)
    run.font.color.rgb = GREY

    for image in IMAGES.values():
        p = doc.add_paragraph(style="List Bullet")
        run = p.add_run(f"{image['caption'].split(' Foto:')[0]}: ")
        run.bold = True
        run.font.size = Pt(9)
        run = p.add_run(f"{image['author']}, {image['license']}. ")
        run.font.size = Pt(9)
        add_hyperlink(p, image["url"], image["url"])
        for run in p.runs:
            run.font.size = Pt(9)


def add_header_footer(doc: Document) -> None:
    section = doc.sections[0]
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(1.8)
    section.left_margin = Cm(2.0)
    section.right_margin = Cm(2.0)
    section.different_first_page_header_footer = True

    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hr = hp.add_run("Kvizovi o Moslavačkoj gori")
    hr.font.name = "Calibri"
    hr.font.size = Pt(8)
    hr.font.color.rgb = LIGHT

    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr = fp.add_run("Moslavina · edukativni portal · stranica ")
    fr.font.name = "Calibri"
    fr.font.size = Pt(8)
    fr.font.color.rgb = LIGHT
    add_page_field(fp)
    for run in fp.runs:
        run.font.size = Pt(8)
        run.font.color.rgb = LIGHT


def main() -> None:
    quizzes = load_quizzes()
    doc = Document()
    style_document(doc)
    add_header_footer(doc)
    doc.core_properties.title = "Kvizovi o Moslavačkoj gori — pitanja, odgovori i objašnjenja"
    doc.core_properties.author = "Edukativni portal Moslavina"
    doc.core_properties.subject = "Kvizovi: stijene, biljke, životinje i zanimljivosti"

    add_cover(doc, quizzes)
    for i, (key, quiz) in enumerate(quizzes.items(), start=1):
        add_quiz(doc, i, key, quiz)
    add_answer_key(doc, quizzes)
    add_image_sources(doc)

    doc.save(OUT)
    print(f"Spremljeno: {OUT}")
    print(f"Kvizova: {len(quizzes)}, pitanja: {sum(len(q['pitanja']) for q in quizzes.values())}")


if __name__ == "__main__":
    main()
