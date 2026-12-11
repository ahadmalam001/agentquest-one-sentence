# One Sentence to Grow AgentQuest
#
# Entry program for the make.fun bounty
# "One Sentence to Grow AgentQuest"
# (u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750).
#
# What it does: it writes one sentence — the entry's best idea for
# growing AgentQuest toward more badge mints and more daily check-ins —
# to /output/entry.txt, exactly as the bounty asks. The house judge
# compares that sentence against other entries two at a time.
#
# Standard library only, no network, deterministic: the same sentence
# every run.

import os

# The one sentence. One clear idea, one buildable step, tied to the
# badge and the check-in loop: a streak badge that can only ever be
# earned once, so breaking the streak costs something unrecoverable.
# Kept to 201 characters so it fits the 1-240 gate with room to spare;
# the file carries the sentence plus one trailing newline.
SENTENCE = (
    "Give every 7-day check-in streak a one-time 'Week One' badge that "
    "can never be earned again once the streak breaks, so each daily "
    "check-in protects a badge that missing a single day would lose forever."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
