# Copyright (c) 2023-2025 Microsoft
# Licensed under The MIT License [see LICENSE for details]
#
# Dựng danh mục nghề cho V-LLMinimum từ repo "jobs" (dữ liệu BLS Occupational Outlook Handbook).
#
# Cách dùng:
#   python tools/build_occupation_catalog.py /đường/dẫn/tới/jobs-master
#
# Đầu vào cần có: occupations.json, occupations.csv, scores.json, html/<slug>.html
# Đầu ra: vllminimum/data/occupations.json

import csv
import json
import os
import re
import sys

OUT = os.path.join(os.path.dirname(__file__), "..", "vllminimum", "data", "occupations.json")

_DESC = re.compile(r'<meta name="description" content="([^"]*)"')


def build(src: str) -> list:
    occupations = json.load(open(os.path.join(src, "occupations.json"), encoding="utf-8"))
    stats = {r["slug"]: r for r in csv.DictReader(open(os.path.join(src, "occupations.csv"), encoding="utf-8"))}
    scores = {s["slug"]: s for s in json.load(open(os.path.join(src, "scores.json"), encoding="utf-8"))}

    catalog = []
    for occ in occupations:
        slug = occ["slug"]
        html = open(os.path.join(src, "html", f"{slug}.html"), encoding="utf-8", errors="ignore").read()
        m = _DESC.search(html)
        description = " ".join(m.group(1).split()) if m else ""
        st = stats.get(slug, {})
        sc = scores.get(slug, {})
        catalog.append({
            "slug": slug,
            "title": occ["title"],
            "category": occ["category"],
            "description": description,
            "soc_code": st.get("soc_code", ""),
            "median_pay_annual": _int_or_none(st.get("median_pay_annual")),
            "entry_education": st.get("entry_education", ""),
            "num_jobs_2024": _int_or_none(st.get("num_jobs_2024")),
            "outlook": st.get("outlook_desc", ""),
            "outlook_pct": _int_or_none(st.get("outlook_pct")),
            "ai_exposure": sc.get("exposure"),
            "url": occ["url"],
        })
    catalog.sort(key=lambda o: o["title"].lower())
    return catalog


def _int_or_none(value):
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return None


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    data = build(sys.argv[1])
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(f"Đã ghi {len(data)} nghề vào {os.path.normpath(OUT)}")
