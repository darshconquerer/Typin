import random

WORDS = {"easy": list(dict.fromkeys(
        "a about area ask been call care cause cover does dude else ever face "
        "fact feel free fun have like line luck more need never new no not nut "
        "open range rust sick seems this time to true way wide with words".split()
    )),
    "medium": list(dict.fromkeys(
        "above across after again against along among around because before "
        "behind below between both during either enough except inside instead "
        "into near outside since through toward under until within without".split()
    )),
    "hard": list(dict.fromkeys(
        "abandon abilities borderline business calendar category engraved "
        "measurement together incredible knowledge necessary opportunity "
        "particular responsibility significant technology understanding "
        "valuable worthwhile cryptic cryptography impression operatic "
        "collective favourite technological countertop redemption loneliness "
        "schizophrenia medication fingerprint delicate".split()
    )),
}
def generate(difficulty: str, count: int) -> str:
    """Return `count` random words joined by spaces."""
    pool = WORDS[difficulty.lower()]
    return " ".join(random.choice(pool) for _ in range(count))