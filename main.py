"""Write the one calm 3 a.m. outage status line to /output/entry.txt."""

import os

LINE = (
    "Production is down at 3 a.m.; the only green dot left is this page, "
    "so sleep: we're awake in the logs and won't post a guess as a fix."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
