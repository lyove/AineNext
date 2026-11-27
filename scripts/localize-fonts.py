#!/usr/bin/env python3
"""下载 app-fonts 中所有在线字体（仅 latin 子集）到 public/fonts，并生成 fonts.css。"""
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = str(Path(__file__).resolve().parent.parent)
OUT = os.path.join(ROOT, "public/fonts")
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")

FAMILIES = [
    ("instrument-sans", "Instrument Sans", "bunny",
     "https://fonts.bunny.net/css?family=instrument-sans:400,500,600"),
    ("geist", "Geist", "google",
     "https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&display=swap"),
    ("inter", "Inter", "google",
     "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap"),
    ("manrope", "Manrope", "google",
     "https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600&display=swap"),
    ("plus-jakarta-sans", "Plus Jakarta Sans", "google",
     "https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600&display=swap"),
    ("outfit", "Outfit", "google",
     "https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600&display=swap"),
    ("sora", "Sora", "google",
     "https://fonts.googleapis.com/css2?family=Sora:wght@400;500;600&display=swap"),
    ("urbanist", "Urbanist", "google",
     "https://fonts.googleapis.com/css2?family=Urbanist:wght@400;500;600&display=swap"),
    ("nunito-sans", "Nunito Sans", "google",
     "https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;500;600&display=swap"),
    ("ibm-plex-sans", "IBM Plex Sans", "google",
     "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&display=swap"),
]

# google/fonts 仓库里的目录名
LICENSE_SLUG = {
    "instrument-sans": "instrumentsans",
    "plus-jakarta-sans": "plusjakartasans",
    "nunito-sans": "nunitosans",
    "ibm-plex-sans": "ibmplexsans",
}

LATIN_RANGE = "U+0000-00FF"


def fetch_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8")


def download(url, dest):
    subprocess.run(["curl", "-sSL", "-A", UA, "-o", dest, url], check=True)
    return os.path.getsize(dest)


def parse_blocks(css):
    out = []
    for block in css.split("@font-face")[1:]:
        block = block.split("}")[0]
        urls = re.findall(r"url\((https://[^)]+)\)", block)
        if not urls:
            continue
        woff2 = [u for u in urls if u.split("?")[0].endswith(".woff2")] or urls
        weight = re.search(r"font-weight:\s*([0-9]+)", block)
        rng = re.search(r"unicode-range:\s*([^;]+);", block)
        stretch = re.search(r"font-stretch:\s*([^;]+);", block)
        style = re.search(r"font-style:\s*([^;]+);", block)
        out.append({
            "url": woff2[0],
            "weight": int(weight.group(1)) if weight else 400,
            "range": rng.group(1).strip() if rng else None,
            "stretch": stretch.group(1).strip() if stretch else None,
            "style": style.group(1).strip() if style else "normal",
        })
    return out


def main():
    rules = []
    sources = []
    total = 0

    for slug, family, provider, css_url in FAMILIES:
        css = fetch_text(css_url)
        blocks = [b for b in parse_blocks(css) if b["range"] and LATIN_RANGE in b["range"].replace(" ", "")]
        if not blocks:
            print(f"!! {slug}: 没有找到 latin 子集", file=sys.stderr)
            continue

        fam_dir = os.path.join(OUT, slug)
        os.makedirs(fam_dir, exist_ok=True)

        by_weight = {}
        for b in blocks:
            by_weight.setdefault(b["weight"], b)

        uniq_urls = {b["url"] for b in by_weight.values()}
        variable = len(uniq_urls) == 1 and len(by_weight) > 1
        weights = sorted(by_weight)

        if variable:
            src_url = uniq_urls.pop()
            name = f"{slug}-latin-{weights[0]}-{weights[-1]}-var.woff2"
            dest = os.path.join(fam_dir, name)
            total += download(src_url, dest)
            wdecl = f"{weights[0]} {weights[-1]}"
            rules.append(
                "/* {family} — variable, latin */\n"
                "@font-face {{\n"
                "  font-family: '{family}';\n"
                "  font-style: normal;\n"
                "  font-weight: {wdecl};\n"
                "  font-display: swap;\n"
                "  src: url('./{slug}/{name}') format('woff2');\n"
                "  unicode-range: {rng};\n"
                "}}".format(family=family, wdecl=wdecl, slug=slug, name=name,
                             rng=by_weight[weights[0]]["range"])
            )
            preload = f"fonts/{slug}/{name}"
        else:
            for w in weights:
                b = by_weight[w]
                name = f"{slug}-latin-{w}-normal.woff2"
                dest = os.path.join(fam_dir, name)
                total += download(b["url"], dest)
                rules.append(
                    "/* {family} — static {w}, latin */\n"
                    "@font-face {{\n"
                    "  font-family: '{family}';\n"
                    "  font-style: {style};\n"
                    "  font-weight: {w};\n"
                    "{stretch}"
                    "  font-display: swap;\n"
                    "  src: url('./{slug}/{name}') format('woff2');\n"
                    "  unicode-range: {rng};\n"
                    "}}".format(family=family, w=w, style=b["style"], slug=slug, name=name,
                                 rng=b["range"],
                                 stretch=("  font-stretch: {};\n".format(b["stretch"]) if b["stretch"] else ""))
                )
            preload = f"fonts/{slug}/{slug}-latin-{weights[0]}-normal.woff2"

        sources.append((slug, family, provider, css_url, preload))
        print(f"{slug:20s} ok  files={1 if variable else len(by_weight)}  variable={variable}")

    header = (
        "/* 本地字体声明 — 由 storage/app/localize-fonts.py 生成，勿手改。\n"
        "   仅含 latin 子集（U+0000-00FF），中文由系统字体回退。 */\n\n"
    )
    with open(os.path.join(OUT, "fonts.css"), "w", encoding="utf-8") as f:
        f.write(header + "\n\n".join(rules) + "\n")

    print(f"\n合计 {total} 字节 ({total/1024:.0f} KB)")
    with open(os.path.join(ROOT, "storage/app/font-sources.txt"), "w") as f:
        for row in sources:
            f.write("|".join(row) + "\n")


if __name__ == "__main__":
    main()
