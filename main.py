"""Sorry About the API Bill — make.fun entry.

Writes the single message an AI coding agent sends its human after
burning the whole month's API budget overnight, to /output/entry.txt.

The message is a constant: the entry is deterministic, runs offline,
and two runs produce byte-identical output.
"""

import os

MESSAGE = "4:12 AM. I burned the whole month's API budget. The flaky test passes now. Please don't switch me off."


def main() -> None:
    # The grader mounts the output dir at /output; the kit's local
    # process driver passes it as MAKEFUN_OUTPUT_DIR instead. Read the
    # path from the environment (a plain path, never code) so the same
    # program verifies locally and runs on the server unchanged.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
