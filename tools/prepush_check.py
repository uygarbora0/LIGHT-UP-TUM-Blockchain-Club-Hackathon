#!/usr/bin/env python3
"""Pre-push safety check.

Run before every push:

    python tools/prepush_check.py

It stops the push (exit code 1) if it finds any of the following:

1. Sensitive-looking text in logs/, data/, results/, pitch/ or a Markdown
   file in the repository root:
   - 12 or more seed-phrase-like words in a row
   - 0x addresses (0x + 40 hex characters) and 64-character hex strings
   - bitcoin addresses (bc1..., 1..., 3...)
   - email addresses
2. A tracked secret file (.env, *.key, *.pem).
3. An attribution line ("co-authored" or "claude") in the last 20 commit
   messages.

Matches are masked in the output so the check never repeats a secret.
A match can be a false alarm. Either way a person decides, not this script.

To scan other paths (for testing): python tools/prepush_check.py PATH [PATH ...]
Uses only the Python standard library and never touches the network.
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCAN_DIRS = ["logs", "data", "results", "pitch"]
BINARY_EXT = {".pdf", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".zip", ".pptx"}
SECRET_FILE = re.compile(r"(^|/)\.env(\..*)?$|\.key$|\.pem$")

# A seed phrase is 12 to 24 words from the public BIP39 English word list
# (tools/bip39_english.txt, 2048 words, copied from the bitcoin/bips repository).
# If that file is missing, any run of 3-to-8-letter words counts instead, which
# is stricter and raises more false alarms.
MIN_SEED_RUN = 12
WORDLIST_FILE = Path(__file__).resolve().parent / "bip39_english.txt"
NOT_SEED_WORDS = {"the", "and", "for", "are", "was"}


def load_seed_words():
    try:
        words = set(WORDLIST_FILE.read_text(encoding="utf-8").split())
    except OSError:
        return None
    return words if len(words) == 2048 else None


SEED_WORDS = load_seed_words()


def is_seed_word(word):
    word = word.lower()
    if SEED_WORDS is not None:
        return word in SEED_WORDS
    return 3 <= len(word) <= 8 and word not in NOT_SEED_WORDS
TOKEN = re.compile(
    r"(?P<word>[A-Za-z]+)"          # a word
    r"|(?P<num>\d{1,2}[.):])"       # list numbering such as "7." or "7)"
    r"|(?P<skip>[\s,;]+)"           # separators that may sit between seed words
    r"|(?P<other>.)",               # anything else ends a run
    re.S,
)

PATTERNS = [
    ("0x address or 0x hex key", re.compile(r"0x[0-9a-fA-F]{40}")),
    ("64-character hex string (possible private key)",
     re.compile(r"(?<![0-9a-fA-F])[0-9a-fA-F]{64}(?![0-9a-fA-F])")),
    ("bitcoin address (bc1...)", re.compile(r"\b(?:bc1|tb1)[0-9a-z]{11,71}\b", re.I)),
    ("bitcoin address (1... or 3...)", re.compile(r"\b[13][1-9A-HJ-NP-Za-km-z]{25,34}\b")),
    ("email address",
     re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")),
]


def mask(text):
    """Show just enough to find the match, never the whole value."""
    if "@" in text:
        return "***@" + text.split("@", 1)[1]
    return text[:4] + "... (" + str(len(text)) + " characters)"


def seed_like_runs(text):
    """Yield (line, word_count) for each run of seed-phrase-like words."""
    line = 1
    run = 0
    run_line = 1
    for match in TOKEN.finditer(text):
        token = match.group(0)
        kind = match.lastgroup
        if kind == "word" and is_seed_word(token):
            if run == 0:
                run_line = line
            run += 1
        elif kind in ("num", "skip"):
            pass
        else:
            if run >= MIN_SEED_RUN:
                yield run_line, run
            run = 0
        line += token.count("\n")
    if run >= MIN_SEED_RUN:
        yield run_line, run


def scan_file(path):
    """Return a list of findings for one text file."""
    findings = []
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as error:
        return ["%s: could not be read (%s)" % (path, error)]
    for line, count in seed_like_runs(text):
        findings.append(
            "%s:%d: %d seed-phrase-like words in a row" % (path, line, count)
        )
    for label, pattern in PATTERNS:
        for match in pattern.finditer(text):
            line = text.count("\n", 0, match.start()) + 1
            findings.append("%s:%d: %s: %s" % (path, line, label, mask(match.group(0))))
    return findings


def files_to_scan(targets):
    files = []
    skipped = []
    for target in targets:
        if target.is_file():
            candidates = [target]
        elif target.is_dir():
            candidates = sorted(p for p in target.rglob("*") if p.is_file())
        else:
            continue
        for path in candidates:
            if path.suffix.lower() in BINARY_EXT:
                skipped.append(path)
            else:
                files.append(path)
    return files, skipped


def git(*args):
    result = subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
        errors="replace",
    )
    if result.returncode != 0:
        raise RuntimeError("git %s failed: %s" % (" ".join(args), result.stderr.strip()))
    return result.stdout


def tracked_secret_files():
    return [name for name in git("ls-files").splitlines() if SECRET_FILE.search(name)]


def attribution_commits():
    hits = []
    for entry in git("log", "-n", "20", "-z", "--format=%h%n%B").split("\0"):
        entry = entry.strip()
        if not entry:
            continue
        short_hash, _, message = entry.partition("\n")
        if re.search(r"co-authored|claude", message, re.I):
            hits.append(short_hash)
    return hits


def display(path):
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def main(argv):
    custom = [Path(arg) for arg in argv]
    if custom:
        targets = custom
    else:
        targets = [ROOT / name for name in SCAN_DIRS] + sorted(ROOT.glob("*.md"))

    files, skipped = files_to_scan(targets)
    findings = []
    for path in files:
        findings.extend(f.replace(str(path), display(path), 1) for f in scan_file(path))

    if not custom:
        try:
            for name in tracked_secret_files():
                findings.append("%s: secret file is tracked by git" % name)
            for short_hash in attribution_commits():
                findings.append("commit %s: message contains an attribution line" % short_hash)
        except (RuntimeError, OSError) as error:
            findings.append("git checks could not run: %s" % error)

    print("Scanned %d file(s)." % len(files))
    if SEED_WORDS is None:
        print("Note: tools/bip39_english.txt missing or damaged; using the stricter word check.")
    for path in skipped:
        print("Not scanned (binary): %s" % display(path))

    if findings:
        print("\nSTOP - do not push. %d finding(s):" % len(findings))
        for finding in findings:
            print("  " + finding)
        print("\nA person must look at each line before anything is pushed.")
        return 1

    print("OK - nothing found.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
