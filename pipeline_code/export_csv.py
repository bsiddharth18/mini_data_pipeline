import csv
import os

def export_csv(file_path, rows):

    if not rows:
        return

    # Create folder if not exists
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    keys = rows[0].keys()

    with open(file_path, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=keys)

        writer.writeheader()
        writer.writerows(rows)
