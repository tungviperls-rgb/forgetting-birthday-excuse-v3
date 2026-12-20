"""One-line excuse for forgetting a birthday (make.fun entry)."""

import os

ENTRY = (
    "I wished your twin Maya happy birthday at 9; she said thanks, "
    "so I spent your day feeling like a great friend."
)


def main() -> None:
    # Gate guard: one line, at most 195 chars/bytes (5 under the 200 cap).
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 195 and len(ENTRY.encode("utf-8")) <= 195
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    tmp_path = os.path.join(output_dir, "entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.replace(tmp_path, os.path.join(output_dir, "entry.txt"))
    print(ENTRY)


if __name__ == "__main__":
    main()
