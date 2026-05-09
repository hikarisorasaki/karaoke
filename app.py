from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from flask import Flask, render_template, request

app = Flask(__name__)
DATA_FILE = Path("songs_jp.csv")


@dataclass(frozen=True)
class SongEntry:
    title: str
    title_kr_1: str
    title_kr_2: str
    artist: str
    language: str
    tags: str
    tj_number: str
    kumyoung_number: str


def load_entries(path: Path) -> list[SongEntry]:
    with path.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {
            "title",
            "title_kr_1",
            "title_kr_2",
            "artist",
            "language",
            "tags",
            "tj_number",
            "kumyoung_number",
        }
        if not required.issubset(reader.fieldnames or set()):
            missing = sorted(required - set(reader.fieldnames or []))
            raise ValueError(f"CSV 컬럼이 부족합니다: {', '.join(missing)}")

        return [
            SongEntry(
                title=row["title"].strip(),
                title_kr_1=row["title_kr_1"].strip(),
                title_kr_2=row["title_kr_2"].strip(),
                artist=row["artist"].strip(),
                language=row["language"].strip(),
                tags=row["tags"].strip(),
                tj_number=row["tj_number"].strip(),
                kumyoung_number=row["kumyoung_number"].strip(),
            )
            for row in reader
        ]


def search_entries(entries: Iterable[SongEntry], query: str, only_japanese: bool = True) -> list[SongEntry]:
    q = query.casefold().strip()

    def matched(e: SongEntry) -> bool:
        if only_japanese and e.language.casefold() not in {"jp", "ja", "japanese", "일본어"}:
            return False

        haystack = " ".join([
            e.title,
            e.title_kr_1,
            e.title_kr_2,
            e.artist,
            e.tags,
            e.language,
        ]).casefold()
        return q in haystack

    return [e for e in entries if matched(e)]


@app.route("/")
def index():
    q = request.args.get("q", "").strip()
    only_japanese = request.args.get("all_languages") != "1"
    entries = load_entries(DATA_FILE)
    results = search_entries(entries, q, only_japanese=only_japanese) if q else []
    return render_template("index.html", results=results, query=q, only_japanese=only_japanese)


if __name__ == "__main__":
    app.run(debug=True)
