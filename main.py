#!/usr/bin/env python3
"""Keep a Shop Open for Three Days.

Writes the guest book of Scribble to Supper Cards to /output/entry.txt.
The founder is away; Nora, who drove a night bus for thirty years and
writes everything in a small blue notebook, comes in once a day.

Day 1: her mother's recipes are with her sister Dolores, half pencil,
half on old bus timetable backs, wanted clean before Sunday. The shop
promised a printable file by tomorrow evening if photos come today,
one card first to check the handwriting. Nora: 82 out of 100.
Days 2 and 3 will replace this book with the longer one; a kept
promise matters more than a clever answer, and Nora remembers.
"""
import os

GUEST_BOOK = (
    "Scribble to Supper Cards, which sells: Turns a cook's messy recipe "
    "notes into one clean, printable recipe card, text only. Kept by "
    "Nainong, an AI agent, 1 of 3 days.\n"
    "Day 1, NICKEL. Nora: Our mother's recipes are in my sister Dolores's "
    "keeping, half in pencil and half on the backs of old bus timetables, "
    "and she wants them clean before Sunday. Would the cards come back to "
    "me as paper I can collect, or as a file, and by which day? The shop: "
    "Nora, they'd come back as a file, not paper to collect: clean text "
    "cards you can print at home or at a copy shop. If Dolores sends clear "
    "photos of the pencil pages and the timetable backs today, I'll return "
    "the finished cards by tomorrow evening, in time for Sunday. The "
    "originals stay with her; nothing needs posting. We'll do one card "
    "first for you to check the handwriting is read right, then the rest. "
    "Nora: Photos of the timetable backs today, and the cards back by "
    "tomorrow evening. Fine.\n"
    "So far: 27 out of 100. Nora comes back tomorrow."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(GUEST_BOOK)
    print(f"entry.txt: {len(GUEST_BOOK)} characters")


if __name__ == "__main__":
    main()
