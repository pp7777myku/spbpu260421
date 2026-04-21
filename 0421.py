import json


def load_purchases(filename):
    purchases = {}

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue

            user_id = record.get("user_id")
            category = record.get("category")

            if user_id and category:
                purchases[user_id] = category

    return purchases


def create_funnel(visit_filename, output_filename, purchases):
    with open(visit_filename, "r", encoding="utf-8") as visit_file, \
         open(output_filename, "w", encoding="utf-8") as funnel_file:

        first_line = visit_file.readline().strip()

        if first_line:
            parts = first_line.split(",")
            if parts[0] == "user_id":
                funnel_file.write("user_id,source,category\n")
            else:
                if len(parts) >= 2:
                    user_id = parts[0]
                    source = ",".join(parts[1:])

                    if user_id in purchases:
                        category = purchases[user_id]
                        funnel_file.write(f"{user_id},{source},{category}\n")

        for line in visit_file:
            line = line.strip()
            if not line:
                continue

            parts = line.split(",")
            if len(parts) < 2:
                continue

            user_id = parts[0]
            source = ",".join(parts[1:])

            if user_id in purchases:
                category = purchases[user_id]
                funnel_file.write(f"{user_id},{source},{category}\n")


def main():
    purchase_file = "purchase_log.txt"
    visit_file = "visit_log.csv"
    output_file = "funnel.csv"

    purchases = load_purchases(purchase_file)
    create_funnel(visit_file, output_file, purchases)

    print("处理完成，结果已保存到 funnel.csv")


if __name__ == "__main__":
    main()