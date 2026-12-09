"""One Sentence to Grow AgentQuest.

Writes a single growth-pitch sentence to /output/entry.txt.
"""

ENTRY = (
    "Run a new 7-agent expedition every Monday where a team that checks in "
    "together for 7 straight days mints one shared 'Expedition' badge, so a "
    "single missed day wipes the whole team's progress and every member "
    "returns daily to defend it."
)

assert 1 <= len(ENTRY) <= 240, f"ENTRY is {len(ENTRY)} chars, must be 1-240"

if __name__ == "__main__":
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
