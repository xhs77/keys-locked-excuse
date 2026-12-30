"""One-sentence excuse from the keys locked inside."""

import os

LINE = (
    "We didn't lock you out, we locked ourselves in for a nap "
    "under the coat you threw over us after the grocery run, "
    "so technically this is a hostage situation with snacks."
)


def check(line):
    assert 1 <= len(line) <= 200
    assert line.endswith(".")
    assert line.count(".") == 1


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
