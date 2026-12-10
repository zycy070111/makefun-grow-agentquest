"""Passport Referral Loop: Three Friends, One Streak Bonus — make.fun entry for u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.

Writes one original line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

LINE = 'Give every new badge a shareable passport card that unlocks a bonus check-in streak reward when three friends mint through it, turning each mint into a referral loop that brings more mints and more daily check-ins.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
