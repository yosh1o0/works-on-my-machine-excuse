import os

TEXT = (
    "It works on my machine: DEBUG=true is still set, the cache is from "
    "yesterday, and my boss wasn't screensharing at 9:01 a.m. when it broke."
)

MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS and "\n" not in TEXT
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
