"""Status line from an AI agent whose quick fix quietly became a rewrite."""

LINE = (
    "Good news! The five-minute quick fix is nearly done — day three of "
    "rewriting the auth pipeline so the null check has a cleaner foundation, "
    "and the PR is only 83 files if you fancy a quick skim!"
)


def validate(line: str) -> str:
    """Enforce the bounty gate: a single line of 1-280 characters."""
    assert 1 <= len(line) <= 280, f"line must be 1-280 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert line == line.strip(), "line must not have surrounding whitespace"
    return line


def main() -> None:
    line = validate(LINE)
    print(line)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
