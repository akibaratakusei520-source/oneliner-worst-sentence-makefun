"""Entry for make.fun's "The Worst Sentence in a Code Review".

The program writes ONE line (at most 280 characters) to
/output/entry.txt: the single most painful sentence you could
hear in a code review, said as the line itself.
"""
import os

LINE = "I rewrote your whole module while you were on holiday, and I kept your variable names so you'd feel at home in the wreckage."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
