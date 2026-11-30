import re
import sys
from pathlib import Path

DAILY = Path(__file__).with_name("daily")
LINE = re.compile(r"^- (?P<who>\S+) (?P<hours>[0-9.]+)h (?P<task>.+)$")


def entries(week):
    for path in sorted(DAILY.glob(f"{week}-*.md")):
        for line in path.read_text().splitlines():
            m = LINE.match(line)
            if m:
                yield m["who"], float(m["hours"]), m["task"]


def main(week):
    rows = list(entries(week))
    print(f"# 週報 {week}")
    print()
    for who, hours, task in rows:
        print(f"- {who}: {task}（{hours}h）")


if __name__ == "__main__":
    main(sys.argv[1])
