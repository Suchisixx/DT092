"""
================================================================================
TỆP: scripts/03_final_real_world_hybrid/annotate_baibao_pdfs.py
MỤC ĐÍCH:
  - Highlight các đoạn trọng tâm (Mục tiêu, Phương pháp và Dữ liệu, Kết quả chính,
    Hạn chế và Khoảng trống) và gắn Bookmark tiếng Việt ngắn gọn cho 5 bài báo
    trong D:\\BaoMat\\DoAnHocPhan\\BaiBao.
================================================================================
"""

from __future__ import annotations

import os
from pathlib import Path
import sys
from typing import Dict, List, Tuple

import pymupdf

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

BAIBAO_DIR = Path(r"D:\BaoMat\DoAnHocPhan\BaiBao")

# Colors (RGB 0..1)
COL_AIM = (1.00, 0.92, 0.23)     # Vàng nhạt: Mục tiêu
COL_METH = (0.55, 0.92, 0.60)    # Xanh lá nhạt: Phương pháp & Dữ liệu
COL_RES = (0.55, 0.82, 1.00)     # Xanh dương nhạt: Kết quả chính
COL_LIM = (1.00, 0.70, 0.48)     # Cam nhạt: Hạn chế & Khoảng trống

# Spec per PDF:
# (filename, [(bookmark_title, page_1based, color, [phrases_to_highlight]), ...])
SPECS: List[Tuple[str, List[Tuple[str, int, Tuple[float, float, float], List[str]]]]] = [
    (
        "Information security culture and phishing-reporting model structural equivalence across Germany, UK, and USA.pdf",
        [
            ("1. Mục tiêu nghiên cứu", 2, COL_AIM, [
                "This study aims to investigate",
                "This study addresses this gap by investigating the role of ISC in phishing reporting.",
                "Building on the ISCB framework, this study aims to examine",
            ]),
            ("2. Phương pháp và Dữ liệu", 6, COL_METH, [
                "Data collection and sample",
                "lavaan in R) was used for this purpose",
                "A structural equation modelling (SEM) approach was employed",
            ]),
            ("3. Kết quả chính", 11, COL_RES, [
                "Initial structural equation model assessment",
                "Principal findings",
                "effective communication may also result in a boomerang",
            ]),
            ("4. Hạn chế và Khoảng trống", 14, COL_LIM, [
                "This study has several limitations that should be acknowledged",
                "limitations found in other studies",
            ]),
        ],
    ),
    (
        "jmir-2020-1-e16775.pdf",
        [
            ("1. Mục tiêu nghiên cứu", 1, COL_AIM, [
                "Objective: This study aimed to investigate why hospital employees decide to click on phishing emails",
            ]),
            ("2. Phương pháp và Dữ liệu", 5, COL_METH, [
                "Methods: We first gauged the factors that influence clicking behavior using the theory of planned behavior",
                "final sample of 397",
                "partial least squared structural equation modeling",
            ]),
            ("3. Kết quả chính", 10, COL_RES, [
                "Results: Our analysis (N=397) reveals that TPB factors",
                "Principal Findings",
                "relationship between workload and noncompliance behaviors",
            ]),
            ("4. Hạn chế và Khoảng trống", 11, COL_LIM, [
                "to some limitations. First, the low response rate",
                "generalizability of our results",
            ]),
        ],
    ),
    (
        "s41599-024-04083-1.pdf",
        [
            ("1. Mục tiêu nghiên cứu", 3, COL_AIM, [
                "Given the current study’s primary objective",
                "This study aims to address this theoretical gap",
            ]),
            ("2. Phương pháp và Dữ liệu", 8, COL_METH, [
                "Participants and data collection.",
                "Purposive sampling",
            ]),
            ("3. Kết quả chính", 10, COL_RES, [
                "common method bias is not an issue",
                "HTMT results provided",
                "Table 6 Bootstrapping Results.",
            ]),
            ("4. Hạn chế và Khoảng trống", 14, COL_LIM, [
                "Limitations and suggestions for future research",
                "Future research could extend this framework",
            ]),
        ],
    ),
    (
        "C&S-2026-Susceptibility to phishing attacks.pdf",
        [
            ("1. Mục tiêu nghiên cứu", 4, COL_AIM, [
                "three research questions (RQs):",
                "grounded in the gaps identified.",
            ]),
            ("2. Phương pháp và Dữ liệu", 5, COL_METH, [
                "2 Research method",
                "145 papers being excluded leaving 36 papers",
                "2.8 Synthesis method and approach",
            ]),
            ("3. Kết quả chính", 27, COL_RES, [
                "4.1 The intention-behaviour gap as the central failure mode",
                "Intention– behaviour gap",
            ]),
            ("4. Hạn chế và Khoảng trống", 35, COL_LIM, [
                "4.6 Future research agenda",
                "4.7 Limitations",
            ]),
        ],
    ),
    (
        "Phishing reporting in organizations.pdf",
        [
            ("1. Mục tiêu nghiên cứu", 5, COL_AIM, [
                "Research gap and contribution",
            ]),
            ("2. Phương pháp và Dữ liệu", 6, COL_METH, [
                "Data collection & analysis",
                "Figure 1: Methodology overview.",
                "Recruitment of participants",
            ]),
            ("3. Kết quả chính", 15, COL_RES, [
                "Our results for Q1 suggest",
                "Across all emails, participants frequently relied on",
            ]),
            ("4. Hạn chế và Khoảng trống", 18, COL_LIM, [
                "Limitations/Threats to validity",
            ]),
        ],
    ),
]


def highlight_phrases(doc: pymupdf.Document, phrases: List[str], color: Tuple[float, float, float], hint_page: int) -> Tuple[int, int]:
    """Search phrases across document (prioritizing hint_page neighborhood) and add highlight annots."""
    hits = 0
    first_hit_page = hint_page
    n_pages = len(doc)
    # Order pages starting near hint_page
    order = [hint_page] + [p for p in range(1, n_pages + 1) if p != hint_page]
    for phrase in phrases:
        found_this = False
        for pno in order:
            page = doc[pno - 1]
            quads = page.search_for(phrase, quads=True)
            if quads:
                annot = page.add_highlight_annot(quads)
                annot.set_colors(stroke=color)
                annot.set_info(content="DT092 Highlight")
                annot.update()
                hits += 1
                if not found_this:
                    if hits == 1:
                        first_hit_page = pno
                    found_this = True
                break
    return hits, first_hit_page


def annotate_one(pdf_path: Path, sections: List[Tuple[str, int, Tuple[float, float, float], List[str]]]) -> Dict[str, object]:
    doc = pymupdf.open(pdf_path)

    # Remove previous DT092 highlight annotations for idempotency
    for page in doc:
        for annot in list(page.annots() or []):
            if annot.info.get("content") == "DT092 Highlight":
                page.delete_annot(annot)

    old_toc = doc.get_toc()
    new_toc: List[List[object]] = []
    total_hits = 0

    for bm_title, hint_page, color, phrases in sections:
        hits, actual_page = highlight_phrases(doc, phrases, color, hint_page)
        total_hits += hits
        new_toc.append([1, bm_title, actual_page])

    # Preserve original publisher TOC under a collapsed folder if it existed and wasn't already our Vietnamese TOC
    clean_old = [row for row in old_toc if not str(row[1]).startswith(("1. Mục tiêu", "2. Phương pháp", "3. Kết quả", "4. Hạn chế", "Mục lục gốc"))]
    if clean_old:
        base_lvl = min(row[0] for row in clean_old)
        new_toc.append([1, "Mục lục gốc (Tiếng Anh)", clean_old[0][2]])
        prev_lvl = 1
        for lvl, title, pg in clean_old:
            adj = min(max(2, (lvl - base_lvl) + 2), prev_lvl + 1, 6)
            new_toc.append([adj, title, pg])
            prev_lvl = adj

    doc.set_toc(new_toc)

    tmp_path = pdf_path.with_suffix(".tmp.pdf")
    doc.save(str(tmp_path), garbage=3, deflate=True)
    doc.close()
    saved_name = pdf_path.name
    try:
        os.replace(str(tmp_path), str(pdf_path))
    except PermissionError:
        alt_path = pdf_path.with_name(f"{pdf_path.stem}_DT092.pdf")
        os.replace(str(tmp_path), str(alt_path))
        saved_name = f"{alt_path.name} (file gốc đang mở nên lưu bản mới)"
    return {"file": saved_name, "highlights": total_hits, "bookmarks_top": 4, "total_toc": len(new_toc)}


def main() -> None:
    print("Annotating 5 PDFs in", BAIBAO_DIR)
    for fname, sections in SPECS:
        p = BAIBAO_DIR / fname
        if not p.exists():
            print("MISSING:", p)
            continue
        res = annotate_one(p, sections)
        print(f"  [OK] {res['file']}: highlights={res['highlights']}, top_bookmarks={res['bookmarks_top']}, total_toc={res['total_toc']}")


if __name__ == "__main__":
    main()
