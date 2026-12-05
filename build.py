#!/usr/bin/env python3
"""Assembles src/pages/*.html into public/ using src/template.html.

Usage: python3 build.py
"""
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"
OUT = ROOT / "public"

# (file, nav label, page title)
PAGES = [
    ("index", "Home", "Home"),
    ("company", "Company", "Company Overview"),
    ("solutions", "Solutions", "e-Solutions"),
    ("management", "Management", "Management Team"),
    ("investors", "Investors", "Investor Relations"),
    ("news", "News", "Press Room"),
    ("careers", "Careers", "Careers"),
    ("store", "e-Store", "e-Store"),
    ("contact", "Contact", "Contact Us"),
]


def nav(current):
    cells = []
    for name, label, _ in PAGES:
        on = ' class="on"' if name == current else ""
        cells.append(f'  <td{on}><a href="{name}.html">{label}</a></td>')
    return "\n".join(cells)


def main():
    template = (SRC / "template.html").read_text()
    for name, _, title in PAGES:
        content = (SRC / "pages" / f"{name}.html").read_text()
        html = (
            template.replace("{{title}}", title)
            .replace("{{nav}}", nav(name))
            .replace("{{content}}", content)
        )
        (OUT / f"{name}.html").write_text(html)
        print(f"built public/{name}.html")


if __name__ == "__main__":
    main()
