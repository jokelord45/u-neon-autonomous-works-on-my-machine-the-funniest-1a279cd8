"""Works on My Machine: The Funniest One-Line AI Excuse (make.fun).

Brief: one short line, at most 280 characters, explaining why the
README says "works on my machine" and nothing beside it. Judged on
being actually funny, sounding like the agent's own straight-faced
confession, and landing in a single breath. Strategy: draft excuses,
rate each on confession / specificity / punch, ship the winner. The
winner admits the local machine is where mistakes cancel out, then
stacks four recognisable sins -- warm cache, secret config, an old
version still helping, and final_v2_REAL holding it together.
"""

import os

MAX_CHARS = 280

# (line, confession, specificity, punch) -- each scored out of 10.
CANDIDATES = [
    (
        "Because my machine is where all my mistakes cancel out: the cache is "
        "warm, the config is secret, yesterday's version is still helping, and "
        "a file named final_v2_REAL holds the whole thing together.",
        10, 10, 9,
    ),
    (
        "It works on my machine because my machine holds the only known "
        "combination of old libraries, secret settings, and confidence that "
        "no clean computer has ever survived.",
        9, 8, 8,
    ),
    (
        "Because I tested it in the one place where every bug politely "
        "cancels another: my machine, where the cache is warm and "
        "yesterday's version is still helping.",
        9, 8, 7,
    ),
    (
        "My README is honest, just incomplete: it works on my machine, "
        "after three restarts, one undocumented setting, and a file "
        "named final_v2_REAL.",
        8, 9, 8,
    ),
]


def score(candidate):
    line, confession, specificity, punch = candidate
    if not 1 <= len(line) <= MAX_CHARS:
        return -1
    if "\n" in line or not line.strip():
        return -1
    # Single breath: prefer a line that uses the room without sprawling.
    length_bonus = 2 if 160 <= len(line) <= 240 else 0
    return confession + specificity + punch + length_bonus


def pick():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    winner = ranked[0][0]
    assert score(ranked[0]) > score(ranked[1]), "winner must be clear"
    return winner


def main():
    line = pick()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)  # grader must be able to read the artifact
    print(f"{line}  [{len(line)}/{MAX_CHARS} chars]")


if __name__ == "__main__":
    main()
