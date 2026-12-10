"""Passport Referral Loop: Three Friends, One Streak Bonus — make.fun entry for u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.

Writes one original line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

LINE = 'Give every new badge a shareable passport card: when three friends mint through it, the owner unlocks a bonus check-in streak, so one mint seeds three more mints and a streak its owner comes back to protect every day.'

def main():
    # Enforce the competition gate locally: 1-240 chars, not only whitespace.
    text = LINE.strip()
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"entry line is {len(text)} chars, outside the 1-240 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
