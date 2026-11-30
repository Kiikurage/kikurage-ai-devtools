import json
import sys
from pathlib import Path

STORE = Path(__file__).with_name("todo.json")


def load():
    if STORE.exists():
        return json.loads(STORE.read_text())
    return []


def save(tasks):
    STORE.write_text(json.dumps(tasks, ensure_ascii=False, indent=2))


def main(argv):
    tasks = load()
    cmd = argv[1] if len(argv) > 1 else "list"
    if cmd == "add":
        tasks.append({"title": " ".join(argv[2:]), "done": False})
        save(tasks)
    elif cmd == "done":
        tasks[int(argv[2]) - 1]["done"] = True
        save(tasks)
    elif cmd == "list":
        for i, t in enumerate(tasks, 1):
            mark = "x" if t["done"] else " "
            print(f"{i}. [{mark}] {t['title']}")
    else:
        print(f"unknown command: {cmd}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
