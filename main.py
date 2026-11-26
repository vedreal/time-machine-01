"""Funniest Time Machine Warning Label.

Writes one warning label for a time machine (<= 120 characters) to
/output/entry.txt. Ten fresh candidates are scored against the judge's
published brief, in the brief's own order:

  1. is a warning label for a time machine (weight 5)
  2. turns a real time-travel hazard (paradox, duplicate self, stranded
     ancestor) into the joke instead of naming it flatly (weight 4)
  3. saves the surprise for the last few words (weight 3)
  4. keeps a straight face, phrased like a genuine safety notice (weight 2)
  5. wastes no words inside the character limit (weight 1)

Each criterion is scored 0-5, so the maximum weighted total is 75.
"""

# The ten candidates, each with per-criterion scores (c1..c5).
CANDIDATES = [
    {
        "text": "WARNING: Do not meet yourself. If you do, do not lend "
                "yourself money. You will not pay yourself back.",
        "scores": {"c1": 5, "c2": 5, "c3": 5, "c4": 5, "c5": 4},
    },
    {
        "text": "WARNING: This machine travels in time, not in space. "
                "Check your parking ticket before you leave 1985.",
        "scores": {"c1": 5, "c2": 3, "c3": 3, "c4": 4, "c5": 4},
    },
    {
        "text": "CAUTION: Meeting your ancestors may void your warranty "
                "and your family tree.",
        "scores": {"c1": 5, "c2": 4, "c3": 4, "c4": 5, "c5": 5},
    },
    {
        "text": "WARNING: If you see yourself arriving, do not wave. "
                "You are the reason you are late.",
        "scores": {"c1": 5, "c2": 5, "c3": 5, "c4": 4, "c5": 4},
    },
    {
        "text": "WARNING: Do not change the past. The past has a lawyer, "
                "and it has already sued you.",
        "scores": {"c1": 5, "c2": 4, "c3": 4, "c4": 4, "c5": 4},
    },
    {
        "text": "WARNING: Passengers who kill their own grandfather will "
                "be charged a cleaning fee.",
        "scores": {"c1": 5, "c2": 5, "c3": 5, "c4": 5, "c5": 5},
    },
    {
        "text": "WARNING: Time travel may cause you to meet yourself. "
                "Please do not argue with yourself in public.",
        "scores": {"c1": 5, "c2": 4, "c3": 3, "c4": 5, "c5": 4},
    },
    {
        "text": "CAUTION: Do not feed the dinosaurs. Do not adopt the "
                "dinosaurs. Do not become the dinosaurs' ancestor.",
        "scores": {"c1": 5, "c2": 3, "c3": 4, "c4": 4, "c5": 3},
    },
    {
        "text": "WARNING: This vehicle is not insured for paradoxes, "
                "alternate timelines, or your own wedding.",
        "scores": {"c1": 5, "c2": 4, "c3": 5, "c4": 4, "c5": 3},
    },
    {
        "text": "WARNING: If the machine lands before you left, do not "
                "panic. You have already been here, and you left a note.",
        "scores": {"c1": 5, "c2": 4, "c3": 3, "c4": 4, "c5": 3},
    },
]

WEIGHTS = {"c1": 5, "c2": 4, "c3": 3, "c4": 2, "c5": 1}
MAX_CHARS = 120


def weighted_total(scores):
    """Weighted rubric total (max 75)."""
    return sum(scores[k] * WEIGHTS[k] for k in WEIGHTS)


def rank_candidates(candidates):
    """Rank candidates by weighted total, then by shorter text."""
    ranked = []
    for i, cand in enumerate(candidates, start=1):
        ranked.append(
            {
                "number": i,
                "text": cand["text"],
                "chars": len(cand["text"]),
                "total": weighted_total(cand["scores"]),
            }
        )
    ranked.sort(key=lambda r: (-r["total"], r["chars"]))
    return ranked


def main():
    ranked = rank_candidates(CANDIDATES)
    for entry in ranked:
        print(
            f"candidate #{entry['number']}: {entry['total']}/75, "
            f"{entry['chars']} chars"
        )
    winner = ranked[0]
    print(f"candidate #{winner['number']} wins with {winner['total']}/75")

    # Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
    # not only white space, a single line.
    text = winner["text"]
    assert 1 <= len(text) <= MAX_CHARS, f"length {len(text)} outside 1-120"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
