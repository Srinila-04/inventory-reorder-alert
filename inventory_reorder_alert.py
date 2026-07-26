import os
import csv

INPUT_FILE = "stock.csv"
OUTPUT_FILE = "restock_report.csv"

restock_items = []
errors = []

try:
    with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row_num, row in enumerate(reader, start=2):
            try:
                item = row.get("item_name", "").strip()

                quantity = row.get("current_quantity", "").strip()
                threshold = row.get("reorder_threshold", "").strip()

                if not item or quantity == "" or threshold == "":
                    errors.append(f"Row {row_num}: Missing required data.")
                    continue

                quantity = int(quantity)
                threshold = int(threshold)

                if threshold <= 0:
                    errors.append(f"Row {row_num}: Invalid threshold.")
                    continue

                if quantity < threshold:
                    # Priority
                    if quantity < (0.25 * threshold):
                        priority = "Critical"
                    else:
                        priority = "Low"

                    # Suggested reorder amount (target = 2 × threshold)
                    healthy_stock = threshold * 2
                    reorder_qty = healthy_stock - quantity

                    restock_items.append({
                        "Item": item,
                        "Current Quantity": quantity,
                        "Threshold": threshold,
                        "Priority": priority,
                        "Suggested Reorder": reorder_qty
                    })

            except ValueError:
                errors.append(f"Row {row_num}: Invalid numeric value.")

except FileNotFoundError:
    print(f"Error: '{INPUT_FILE}' not found.")
    exit()

# ----------------------------
# Console Report
# ----------------------------

print("=" * 60)
print("RESTOCK REPORT")
print("=" * 60)

if restock_items:
    for item in restock_items:
        print(
            f"{item['Item']:<20} "
            f"Qty: {item['Current Quantity']:<5} "
            f"Threshold: {item['Threshold']:<5} "
            f"Priority: {item['Priority']:<10} "
            f"Reorder: {item['Suggested Reorder']}"
        )
else:
    print("All inventory levels are healthy.")

# ----------------------------
# Export CSV Report
# ----------------------------
file_exists = os.path.exists(OUTPUT_FILE)
with open(OUTPUT_FILE, "a", newline="", encoding="utf-8") as file:
    fieldnames = [
        "Item",
        "Current Quantity",
        "Threshold",
        "Priority",
        "Suggested Reorder"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
     # Write header only once
    if not file_exists:
        writer.writeheader()
    writer.writerows(restock_items)

print(f"\nCSV report saved as '{OUTPUT_FILE}'")

# ----------------------------
# Simulated Email Alert
# ----------------------------

print("\n" + "=" * 60)
print("EMAIL ALERT")
print("=" * 60)

print("Subject: Inventory Restock Alert\n")

if restock_items:
    print("The following inventory items require restocking:\n")

    for item in restock_items:
        print(
            f"- {item['Item']} "
            f"({item['Priority']}) | "
            f"Current: {item['Current Quantity']} | "
            f"Threshold: {item['Threshold']} | "
            f"Suggested Reorder: {item['Suggested Reorder']}"
        )
else:
    print("No items require restocking today.")

# ----------------------------
# Error Summary
# ----------------------------

if errors:
    print("\nErrors encountered:")
    for error in errors:
        print("-", error)

# ----------------------------
# Reflection Note
# ----------------------------

print("\nReflection:")
print("With more time, I would automate this script using a daily scheduler")
print("such as cron or Windows Task Scheduler, integrate supplier APIs for")
print("automatic purchase orders, analyze historical inventory trends to")
print("predict future demand, and send real email notifications.")