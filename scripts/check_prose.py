import json, re, sys

GLYPHS = {"≤": "<=", "≥": ">=", "×": "x", "Δ": "delta", "σ": "sigma", "▼": "down", "▲": "up", "§": "section", "…": "...", "→": "->", "←": "<-", "⇒": "->", "↑": "up", "↓": "down", "—": "comma, full stop or parentheses", "–": "-"}
PHRASES = r"straightforward|utilize|facilitate|\brobust\b(?!\s+(?:estimator|standard|regression|covariance|statistic))|note that|it's worth noting|let's dive in|in this section we will|as we can see|\b(?:to|we|can|will|could|you) leverage\b|\bleveraging\b"
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")
CONTRACTION = re.compile(r"\b(?:\w+n't|\w+'(?:re|ve|ll|d|m)|it's|that's|there's|let's|what's|here's)\b", re.I)


def blocks(path):
    if path.endswith(".ipynb"):
        for i, c in enumerate(json.load(open(path))["cells"]):
            if c["cell_type"] == "markdown":
                yield f"cell {i}", "".join(c["source"])
    else:
        yield "text", open(path).read()


def check(path, journal):
    out = []
    for where, text in blocks(path):
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for n, line in enumerate(text.splitlines(), 1):
            for g, rep in GLYPHS.items():
                if g in line:
                    out.append(f"{where}:{n} glyph U+{ord(g):04X} -> {rep}")
            if EMOJI.search(line):
                out.append(f"{where}:{n} emoji")
            if line.strip() == "---":
                out.append(f"{where}:{n} horizontal rule")
            if "!" in line and not re.search(r"!\[|!=|<!--", line):
                out.append(f"{where}:{n} exclamation mark")
            m = re.search(PHRASES, line, re.I)
            if m:
                out.append(f"{where}:{n} banned phrase '{m.group(0)}'")
            if journal and CONTRACTION.search(line):
                out.append(f"{where}:{n} contraction '{CONTRACTION.search(line).group(0)}'")
    return out


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--journal"]
    found = [f"{p}: {f}" for p in args for f in check(p, "--journal" in sys.argv)]
    print("\n".join(found) if found else "prose check clean")
    sys.exit(1 if found else 0)
