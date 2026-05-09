#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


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
        required = {"title", "artist", "language", "tags", "tj_number", "kumyoung_number"}
        if not required.issubset(reader.fieldnames or set()):
            missing = sorted(required - set(reader.fieldnames or []))
            raise ValueError(f"CSV 컬럼이 부족합니다: {', '.join(missing)}")

        return [
            SongEntry(
                title=row["title"].strip(),
                title_kr_1=row.get("title_kr_1", "").strip(),
                title_kr_2=row.get("title_kr_2", "").strip(),
                artist=row["artist"].strip(),
                language=row["language"].strip(),
                tags=row["tags"].strip(),
                tj_number=row["tj_number"].strip(),
                kumyoung_number=row["kumyoung_number"].strip(),
            )
            for row in reader
        ]


def search_entries(entries: Iterable[SongEntry], query: str, only_japanese: bool) -> list[SongEntry]:
    q = query.casefold().strip()

    def matched(e: SongEntry) -> bool:
        if only_japanese and e.language.casefold() not in {"jp", "ja", "japanese", "일본어"}:
            return False
        haystack = " ".join([e.title, e.title_kr_1, e.title_kr_2, e.artist, e.tags, e.language]).casefold()
        return q in haystack

    return [e for e in entries if matched(e)]


def render(entries: list[SongEntry]) -> str:
    if not entries:
        return "검색 결과가 없습니다."
    lines = ["title | title_kr_1 | title_kr_2 | artist | language | TJ | 금영", "-" * 96]
    for e in entries:
        lines.append(f"{e.title} | {e.title_kr_1} | {e.title_kr_2} | {e.artist} | {e.language} | {e.tj_number} | {e.kumyoung_number}")
    return "\n".join(lines)


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("query")
    p.add_argument("--data", default="songs_jp.csv")
    p.add_argument("--all-languages", action="store_true")
    a = p.parse_args()
    entries = load_entries(Path(a.data))
    print(render(search_entries(entries, a.query, only_japanese=not a.all_languages)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
