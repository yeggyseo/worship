#!/usr/bin/env python3
"""Checks that song files will read correctly in Unison and other ChordPro apps.

Unison opens almost any text, so "it opens" proves little. These checks look for
what would be read wrongly: a missing title or key, broken or numbered chords,
an empty song, or a file that the zip would leave out.

Usage: check_songs.py FILE...   (paths relative to the repository root)
"""
import re
import sys

SONG_EXTENSIONS = (".cho", ".chordpro", ".chopro", ".crd", ".pro", ".onsong")
CHORD = re.compile(r"[A-G][#b]?(?:m|min|maj|M|dim|aug|sus|add|[+°ø\-#b0-9(),])*(?:/[A-G][#b]?)?")
# Not a chord, but clearly meant as one: [4], [IV], [g], [C#mj7], [H7].
MEANT_AS_CHORD = re.compile(r"(?:[1-7]|[IV]+|iv|vi|ii)(?![A-Za-z])|[a-hH](?:[#b]?(?:$|[0-9/+(]|m|sus|dim|aug|add))")
KEY = re.compile(r"[A-G][#b]?m?")


def plain(text):
    return text.strip().replace("♯", "#").replace("♭", "b")


def value_of(lines, *names):
    """The value of a `Name: value` line or a `{name: value}` directive."""
    group = "|".join(names)
    pattern = re.compile(rf"\s*(?:\{{\s*(?:{group})\s*:(.*)\}}|(?:{group})\s*:(.*))\s*", re.I)
    for number, line in enumerate(lines, 1):
        match = pattern.fullmatch(line)
        if match:
            return number, (match.group(1) if match.group(1) is not None else match.group(2)).strip()
    return None, None


def check(path):
    """Returns a list of (level, line, message)."""
    found = []
    if not path.endswith(".cho"):
        return [("error", 1, "Use the .cho extension. The zip includes only .cho files.")]
    if "/" in path:
        found.append(("error", 1, "Put the song in the top folder. The zip does not include other folders."))
    try:
        with open(path, "rb") as file:
            text = file.read().decode("utf-8-sig")
    except UnicodeDecodeError:
        return found + [("error", 1, "The file is not UTF-8 text.")]
    if "\0" in text:
        return found + [("error", 1, "The file is not a text file.")]
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")

    number, title = value_of(lines, "title", "t")
    if not title:
        found.append(("error", number or 1, "No title. Add a `Title:` line."))
    number, key = value_of(lines, "key")
    if not key:
        found.append(("error", number or 1, "No key. Add a `Key:` line."))
    elif not KEY.fullmatch(plain(key.strip("[] \t"))):
        found.append(("error", number, f"Unison cannot read the key '{key}'. Write it like G, Bb or F#m."))
    number, _ = value_of(lines, "copyright")
    if number:
        found.append(("warning", number, "Leave out `Copyright:` lines."))

    header = re.compile(r"\s*(?:\{.*\}|(?:title|artist|key|original ?key|tempo|bpm|time|capo|book|copyright|ccli|notes|comment)\s*:.*|[^\[]{1,39}:)?\s*", re.I)
    body = 0
    chords = 0
    for number, line in enumerate(lines, 1):
        if header.fullmatch(line):
            continue
        body += 1
        rest = re.sub(r"\[[^\[\]]*\]", "", line)
        if "[" in rest or "]" in rest:
            found.append(("error", number, "A `[` or `]` has no partner."))
        for inside in re.findall(r"\[([^\[\]]*)\]", line):
            if CHORD.fullmatch(plain(inside)):
                chords += 1
            elif MEANT_AS_CHORD.match(plain(inside)):
                found.append(("error", number, f"Unison cannot read the chord [{inside}]. Use letter chords, like [G] or [D/F#]."))
            else:
                found.append(("warning", number, f"[{inside}] is not a chord. Unison shows it as words."))
        tokens = line.split()
        if "[" not in line and tokens and all(CHORD.fullmatch(plain(t)) for t in tokens):
            chords += len(tokens)
    if not body:
        found.append(("error", 1, "The song has no words or chords."))
    elif not chords:
        found.append(("warning", 1, "The song has no chords."))
    return found


def escape(text, in_property=False):
    text = text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
    return text.replace(":", "%3A").replace(",", "%2C") if in_property else text


def main(paths):
    songs = [p for p in paths if p.lower().endswith(SONG_EXTENSIONS)]
    if not songs:
        print("No song files to check.")
        return 0
    failed = 0
    for path in songs:
        found = check(path)
        errors = [f for f in found if f[0] == "error"]
        failed += bool(errors)
        print(f"{'FAIL' if errors else 'PASS'}  {path!r}")
        for level, line, message in found:
            print(f"::{level} file={escape(path, True)},line={line}::{escape(message)}")
    print(f"{len(songs) - failed} passed, {failed} failed.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
