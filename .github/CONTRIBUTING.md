# Contributing

How to add or edit a song. These rules apply to people and to AI agents.

## One song, one file

- Put the file in the root of the repository. The zip download includes only `.cho` files in the root.
- Name it `Title - Artist.cho`. If the artist is unknown, name it `Title.cho`.
- Do not use these characters in a file name: `\ / : * ? " < > |`
- Search for the song first. Do not add a second copy. A different artist's version is a separate song.

## File format

UTF-8 text with Unix (LF) line endings. A plain header, one blank line, then the sections.

```
Title: Morning Light
Artist: Sample Writer
Key: G
Tempo: 72
Time: 4/4

Intro:
[G] [C] [G] [D]

Verse 1:
[G]Morning light is [C]on the hill
[G]All the valley [D]waking still

Chorus:
[C]We will [G]sing, [D]we will [Em]sing
```

### Header

| Line | Needed | Meaning |
| --- | --- | --- |
| `Title:` | Yes | Same as in the file name. |
| `Artist:` | If known | Same as in the file name. |
| `Key:` | Yes | The key of the chords in this file, for example `G`, `Bb`, `F#m`. No brackets. |
| `Original key:` | No | The key of the original recording, if different. |
| `Tempo:` | No | Beats per minute. |
| `Time:` | No | Time signature, for example `4/4` or `6/8`. |
| `Capo:` | No | Capo fret. |
| `Notes:` | No | Short playing notes. |

Do not add `Copyright:` lines. Write the header as plain lines, not as `{title: ...}` directives.

### Sections

- Start each section with its name and a colon on its own line: `Intro:`, `Verse 1:`, `Pre-Chorus:`, `Chorus:`, `Bridge:`, `Tag:`, `Outro:`.
- Number repeated sections: `Verse 1:`, `Verse 2:`.
- Leave one blank line between sections.

### Chords

- Put each chord in square brackets, just before the syllable where it starts: `a[C]maz[G]ing`.
- Use letter chords (`[D/F#]`, `[Em7]`, `[Gsus]`), not numbers (`[4]`, `[IV]`).
- A line with only chords is fine: `[G] [C] [D]`.

## Checks

Each pull request runs a check on the `.cho` files it adds or changes. It fails if a song has no title or key, a chord that cannot be read, an unpaired bracket, no content, or is not a `.cho` file in the top folder. To check a file before you push:

```bash
python3 .github/check_songs.py "Title - Artist.cho"
```

## Accuracy

- Copy lyrics and chords from your source exactly. Do not fill gaps from memory or guess.
- If a part is missing or unreadable, leave it out and say so in your commit message or pull request.

## Rights

Only add a song if you have the right to share it: your own song, a public domain song, or one you have permission to publish.

## Send your change

All changes to `main` come through a pull request. A branch rule blocks direct pushes, force pushes and deletion of `main`. Only the repository owner can update it or merge a pull request.

1. Fork the repository, or make a branch if you have write access.
2. Add or edit the `.cho` files.
3. Push your branch and open a pull request that says which songs changed and where they came from.
4. Wait for the owner to review and merge it.

After the merge, the zip on the Releases page is rebuilt automatically.
