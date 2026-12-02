import os

TEXT = (
    "Scorpio, the stars promise movement: your pull request waits four days, "
    "then is approved in nine seconds by someone who hasn't opened a diff "
    "since onboarding."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Gate: /output/entry.txt is UTF-8 text of 1 to 159 characters, one line,
    # not only white space.
    assert 1 <= len(TEXT) <= 159, f"entry must be 1-159 chars, got {len(TEXT)}"
    assert TEXT.strip(), "entry must not be only white space"
    assert "\n" not in TEXT, "entry must be one line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
