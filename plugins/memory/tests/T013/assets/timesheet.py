from datetime import datetime


def worked_hours(start, end):
    fmt = "%H:%M"
    delta = datetime.strptime(end, fmt) - datetime.strptime(start, fmt)
    return delta.total_seconds() / 3600


if __name__ == "__main__":
    print(worked_hours("09:00", "18:00"))
