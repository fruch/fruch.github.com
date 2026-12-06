"""Hebrew version of voice_check.py: compare a Hebrew draft's style with my own Hebrew writing
and list lines with common AI-writing tells in Hebrew.

Usage: python3 _tools/voice_check_he.py _drafts/some-post.md
       python3 _tools/voice_check_he.py _drafts/some-post.md --baseline my-texts/*.txt
       python3 _tools/voice_check_he.py --selftest
Baseline: by default every Hebrew post in _posts (other than the draft). There is no Hebrew
post from before ChatGPT, so pass --baseline with texts I wrote myself (old emails, WhatsApp
exports, divrei Torah) when I have them. Stdlib only.
"""

import re
import statistics as st
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
HEB = r"[א-תְ-ׇ]"  # letters + niqqud
W = HEB + "+"

# Rates per 1000 words.
METRICS = {
    # Pronouns only: Hebrew marks person on the verb too, so this undercounts, but it moves the same way.
    "first person (אני/אנחנו/שלי...)": r"(?<!\S)(?:ו|ש|כש)?(?:אני|אנחנו|אנו|שלי|שלנו|לי|לנו|אותי|אותנו|אצלי|אצלנו|בשבילי|בעיניי)(?![א-ת])",
    "casual words (קצת/די/סתם/יאללה...)": r"(?<!\S)(?:ו|ש)?(?:קצת|די|סתם|ממש|וואלה|יאללה|אחלה|בקיצור|טוב,|נו,|אגב|כאילו|חח+|לפחות|איכשהו)(?![א-ת])",
    "semicolons": r";",
    "colon mid-sentence": HEB + r": " + HEB,
    "triads (א, ב ו-ג)": r"(?<!\S)" + W + r", " + W + r",? ו-?" + W,
    "not X but Y (לא...אלא / לא רק...אלא גם)": r"(?<!\S)לא רק(?![א-ת])|(?<!\S)לא(?![א-ת])[^.!?]{1,60}(?<!\S)אלא(?![א-ת])|(?<!\S)במקום ל",
    "em/en dashes": r"[—–]",
}

# Phrase-level tells: what Hebrew model output overuses.
TELLS = {
    "staged opener": r"^(?:ו?האמת היא|בואו נודה|חשוב לציין|ראוי לציין|יש לציין|כדאי לזכור|במילים אחרות|בשורה התחתונה|בסופו של דבר|ובכן|למעשה,|אין ספק ש|ללא ספק)",
    "let's dive": r"(?<!\S)(?:בואו|הבה) (?:נצלול|נבחן|נפרק|נתעמק|נגלה)|(?<!\S)נצלול",
    "stock AI word": r"(?<!\S)(?:ו|ה|ש|ב|ל|כ)*(?:מרתק\w*|חיוני\w*|מכריע\w*|מהותי\w*|קריטי\w*|להעצים|מעצים\w*|סינרגיה|פורצ?י? דרך|חדשני\w*|מהפכני\w*|שזור\w*|מארג|עדות ל|ממחיש\w*|מדגיש\w*|בעידן|נוף ה|מסע מרתק|בלב ה|עולם ה\w+ המרתק)",
    "punchline closer": r"^(?:וזה הכל|זהו\.|נקודה\.|תחשבו על זה|וזה לא מעט)",
    "question-answer setup": r"\?\s+(?:התשובה|פשוט מאוד|הכל מתחיל|ובכן)",
    "X, not Y line": W + r"(?: " + W + r")?, (?:ולא|לא) " + W + r"(?: " + W + r")?\.$",
}


def prose(md: str) -> str:
    md = re.sub(r"\A---.*?---\n", "", md, flags=re.S)
    md = re.sub(r"```.*?```|\{%.*?%\}|<!--.*?-->", "", md, flags=re.S)
    md = re.sub(r"(?m)^(?:<.*|\[[^\]]+\]: .*|>.*)$", "", md)
    md = re.sub(r"\[([^\]]+)\](?:\[[^\]]*\]|\([^)]*\))?", r"\1", md)
    return re.sub(r"`[^`]*`|[*_#]", "", md)


def sentences(text: str):
    return [s for s in re.split(r"(?<=[.!?])\s+", " ".join(text.split())) if s]


def stats(text: str) -> dict:
    words = len(text.split()) or 1
    out = {name: len(re.findall(p, text)) * 1000 / words for name, p in METRICS.items()}
    sents = [len(s.split()) for s in sentences(text) if len(s.split()) > 2]
    out["mean sentence length"] = st.mean(sents) if sents else 0
    out["sentence length spread (cv)"] = st.pstdev(sents) / st.mean(sents) if sents else 0
    # Short one-line zingers at the end of a paragraph ("הכר נא.", "וזה עובד.").
    paras = [p for p in re.split(r"\n\s*\n", text) if p.strip()]
    ends = [sentences(p)[-1] for p in paras if sentences(p)]
    out["paragraphs ending in <=4 words (%)"] = 100 * sum(len(e.split()) <= 4 for e in ends) / (len(ends) or 1)
    return out


def tells(md: str):
    """Yield (draft line number, tell, sentence), skipping front matter, code, HTML and quotes."""
    fence = False
    for no, line in enumerate(md.splitlines(), 1):
        if line.startswith(("```", "---")):
            fence = not fence
        if fence or line.startswith(("<", "[", "{%", ">")):
            continue
        line = re.sub(r"\[([^\]]+)\](?:\[[^\]]*\]|\([^)]*\))?", r"\1", line).replace("`", "")
        for sentence in sentences(line.strip()):
            for name, p in TELLS.items():
                if re.search(p, sentence):
                    yield no, name, sentence
        if re.search(TELLS["question-answer setup"], line):
            yield no, "question-answer setup", line.strip()


def hebrew(path: Path) -> bool:
    return len(re.findall(r"[א-ת]", path.read_text(encoding="utf-8"))) > 500


def main(draft: Path, baseline):
    if not baseline:
        baseline = [p for p in sorted((REPO / "_posts").glob("*.md")) if hebrew(p) and p.resolve() != draft.resolve()]
        note = f"{len(baseline)} Hebrew posts in _posts; all are after ChatGPT, so pass --baseline with older texts of mine"
    else:
        note = f"{len(baseline)} baseline files"
    if not baseline:
        sys.exit("no Hebrew baseline found: pass --baseline FILE...")
    base = [stats(prose(p.read_text(encoding="utf-8"))) for p in baseline]
    md = draft.read_text(encoding="utf-8")
    mine = stats(prose(md))
    print(f"{'metric':42} {'draft':>7} {'baseline':>9}   ({note})")
    for k, v in mine.items():
        b = st.median(x[k] for x in base)
        off = v > 2 * b + 1 or v < b / 2  # same crude 2x band as voice_check.py
        print(f"{k:42} {v:7.2f} {b:9.2f}   {'<-- off' if off else ''}")
    print(f"\nAI-writing tells ({draft.name}:line):")
    seen = set()
    for no, name, sentence in tells(md):
        if (no, name) not in seen:
            seen.add((no, name))
            print(f"  {no:4}  {name:22} {sentence[:100]}")


def selftest():
    sample = "חשוב לציין שזה עובד. בואו נצלול לעומק. זה כלי חיוני ומרתק.\nזה כלי, לא קסם.\nמה הסוד? התשובה פשוטה.\n"
    found = {n for _, n, _ in tells(sample)}
    assert {"staged opener", "let's dive", "stock AI word", "X, not Y line", "question-answer setup"} <= found, found
    s = stats("אני כתבתי את זה קצת מהר; לא רק בשבילי אלא גם בשבילכם — הנה: תפוחים, אגסים ובננות.")
    assert all(s[k] > 0 for k in METRICS), s
    assert not list(tells("ישבתי עם זה כמה ימים, ורוב הרעיונות היו יותר מדי גיקים.\n"))
    print("selftest ok")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--selftest"]:
        selftest()
    elif args:
        extra = args[args.index("--baseline") + 1:] if "--baseline" in args else []
        main(Path(args[0]), [Path(p) for p in extra])
    else:
        sys.exit(__doc__)
