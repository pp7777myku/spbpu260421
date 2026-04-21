import csv
import json
from pathlib import Path


# Define file paths (all files are in the same folder as this script)
BASE_DIR = Path(__file__).resolve().parent
PURCHASE_LOG = BASE_DIR / "purchase_log.txt"
VISIT_LOG = BASE_DIR / "visit_log.csv"
FUNNEL_LOG = BASE_DIR / "funnel.csv"


def load_purchases(file_path):
    """
    Read purchase_log and create a dictionary:
    user_id -> category
    """
    purchases = {}

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            try:
                record = json.loads(line)
                user_id = record.get("user_id")
                category = record.get("category")

                if user_id and category:
                    purchases[user_id] = category
            except json.JSONDecodeError:
                # Skip invalid lines if any
                continue

    return purchases


def build_funnel(purchases, visit_file, output_file):
    """
    Read visit_log line by line and write matched records to funnel.csv
    """
    with open(visit_file, "r", encoding="utf-8", newline="") as source, \
         open(output_file, "w", encoding="utf-8-sig", newline="") as target:

        reader = csv.reader(source)
        writer = csv.writer(target)

        # Skip header if it exists
        header = next(reader, None)
        writer.writerow(["user_id", "source", "category"])

        for row in reader:
            if len(row) < 2:
                continue

            user_id, source = row[0], row[1]

            # Check if user made a purchase
            if user_id in purchases:
                category = purchases[user_id]
                writer.writerow([user_id, source, category])


def main():
    purchases = load_purchases(PURCHASE_LOG)
    build_funnel(purchases, VISIT_LOG, FUNNEL_LOG)

    print("Done. Result saved to funnel.csv")


if __name__ == "__main__":
    main()