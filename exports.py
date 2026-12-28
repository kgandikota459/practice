import csv
from io import StringIO

from store import TourStore


def render_csv(columns, rows) -> str:
    output = StringIO(newline="")
    writer = csv.writer(output)
    writer.writerow(columns)
    writer.writerows(rows)
    return output.getvalue()


def schedule_csv(store: TourStore, guide_id: int) -> str:
    return render_csv(
        ("Date", "Tour"),
        ((t.day.isoformat(), t.title) for t in store.schedule(guide_id)),
    )


def roster_csv(store: TourStore, guide_id: int, tour_id: int) -> str:
    return store.download_roster(guide_id, tour_id)
