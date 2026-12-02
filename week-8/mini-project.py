import csv

clean_data = []

skipped_rows = 0

try:
   with open("data/messy_data.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                name = row["name"]
                category = row["category"]
                amount = float(row["amount"])

                if not name or not category or not row["amount"]:
                    raise ValueError("Missing information")

                clean_row = {"name": name, "category": category, "amount": amount}

                clean_data.append(clean_row)

            except ValueError:
                print(f"Skipping invalid row: {row}")
                skipped_rows += 1

            except KeyError:
                print(f"Skipping row with missing column: {row}")
                skipped_rows += 1
        print("\n---Clean Data Summary---")
        print(f"Rows attempted: {len(clean_data) + skipped_rows}")
        print(f"Valid rows:{len(clean_data)}")
        print(f"Skipped rows: {skipped_rows}")

        print("\nCleaned Records:")
        for record in clean_data:
            print(record)

        total = sum(record["amount"] for record in clean_data)
        print(f"\nTotal Amount: {total:.2f}")

except FileNotFoundError:
    print("Error: File not found. Check your file path.")