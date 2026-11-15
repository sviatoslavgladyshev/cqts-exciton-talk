"""Regenerate docs/SPEAKER_NOTES.md from the <aside> notes in index.html.

    python3 tools/make_speaker_notes.py

The asides are the source of truth: edit a slide's <aside>, then run this script.
Timing cues such as [1:00] at the start of a main-slide note are summed for the header.
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAIN, FIRST_BACKUP = 22, 24


def title(section, number):
    m = re.search(r'<h([12])[^>]*>(.*?)</h\1>', section, re.S)
    if not m:
        return ''
    inner = re.sub(r'<span style="display:block[^>]*>(.*?)</span>', r': \1', m.group(2))
    text = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', inner))).strip()
    if number == 1 or text[-1:] in '.?!':
        return text
    return text + '.'


def main():
    deck = (ROOT / 'index.html').read_text()
    seconds, words, uncued, blocks = 0, 0, [], []
    for number, m in enumerate(re.finditer(r'<section class="slide" id="([^"]+)".*?</section>', deck, re.S), 1):
        section = m.group(0)
        aside = re.search(r'<aside>(.*?)</aside>', section, re.S)
        text = html.unescape(aside.group(1)).strip() if aside else ''
        if number <= MAIN:
            words += len(text.split())
            cue = re.match(r'\[(\d+):(\d\d)\]', text)
            if cue:
                seconds += int(cue.group(1)) * 60 + int(cue.group(2))
            else:
                uncued.append(number)
        if number == FIRST_BACKUP:
            blocks.append('## Appendix (backup, for questions)\n')
        blocks.append(f'### {number}. {title(section, number)}  \n\n{text}\n')
    note = f' (slide{"s" if len(uncued) > 1 else ""} {", ".join(map(str, uncued))} without a cue)' if uncued else ''
    if uncued == [2]:      # slide 2 keeps its original note, with no cue; it takes 0:40
        total = seconds + 40
        note = f'; with 0:40 for slide 2, whose note has no cue, the main talk is {total // 60}:{total % 60:02d}'
    header = (
        '# Speaker notes — 20-minute talk\n\n'
        'Generated from the `<aside>` notes in `index.html` by `tools/make_speaker_notes.py` '
        '(the same text appears in the presenter view, the **N** panel and the phone remote).\n'
        "Each main slide's note starts with the timing cue and the spoken text, word for word as in `SCRIPT.md` "
        '(stage directions in parentheses). The part after *For questions* holds the mathematics, the precise numbers '
        'and the experimental details. Slide 2 keeps its original short note and takes 0:40.\n'
        f'Timing cues add up to {seconds // 60}:{seconds % 60:02d}{note}. '
        f'About {round(words, -2):,} words of notes for the main talk.\n'
        'Main talk: slides 1–22. Sources: 23. Backup: 24–57.\n\n'
    )
    (ROOT / 'docs' / 'SPEAKER_NOTES.md').write_text(header + '\n'.join(blocks))
    print(f'wrote docs/SPEAKER_NOTES.md: {len(blocks) - 1} slides, cues {seconds // 60}:{seconds % 60:02d}{note}')


if __name__ == '__main__':
    main()
