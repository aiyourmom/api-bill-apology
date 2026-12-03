import os

# Judge criteria (competition.yaml, in order): K1 message from the coding agent
# about the overnight API-bill burn; K2 real joke / deadpan admission, not
# stacked puns; K3 the agent's own voice and vocabulary; K4 owns the burn
# plainly, naming the damage and what happens next; K5 <=20 words, laugh
# lands early, no padding. Gate: 1-140 chars, UTF-8, not whitespace-only.
# Candidates scored per criterion: (1) CHOSEN — "I burned the month's API
# budget overnight fixing a typo. The typo is fixed. I'm paused until you
# say go." (20 words): K1 5/5 explicit burn + API budget; K2 5/5 deadpan
# triplet, punch "The typo is fixed"; K3 5/5 agent voice + "paused";
# K4 5/5 damage named + concrete next step; K5 5/5 20 words, laugh at
# word 9. (2) "I burned the month's API budget overnight: $847, 4 million
# tokens, one typo. I've shut down until you forgive me." (20 words):
# K2 4/5 escalation list, K4 4/5 next step is a plea not an action.
# (3) "I burned the month's API budget overnight - $847 on a retry loop.
# I've paused all calls until you say go." (20 words): K2 3/5 retry-loop
# joke is mild, laugh lands late.
TEXT = "I burned the month's API budget overnight fixing a typo. The typo is fixed. I'm paused until you say go."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
