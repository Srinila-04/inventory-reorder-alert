# Inventory Reorder Alert

## Overview

This project is a Python automation script that reads inventory data from a CSV file, identifies items that have fallen below their reorder threshold, and generates a restock report. It is designed to simulate a daily inventory check for a warehouse or retail business.

## Features

* Reads inventory data from a CSV file.
* Uses dictionaries to process each inventory item.
* Compares current stock against reorder thresholds.
* Classifies low-stock items as **Critical** or **Low** priority.
* Suggests reorder quantities to restore healthy stock levels.
* Generates a `restock_report.csv` file.
* Prints a formatted inventory report to the console.
* Simulates an inventory restock email alert.
* Handles common errors such as missing files, missing values, and invalid numeric data.

## Project Structure

```
inventory-reorder-alert/
│── inventory_reorder_alert.py
│── stock.csv
│── restock_report.csv
└── README.md
```

## Requirements

* Python 3.x

No external libraries are required. The project uses Python's built-in `csv` module.

## How to Run

1. Clone the repository.

```bash
git clone https://github.com/your-username/inventory-reorder-alert.git
```

2. Navigate to the project folder.

```bash
cd inventory-reorder-alert
```

3. Run the script.

```bash
python inventory_reorder_alert.py
```

If your system uses `python3`, run:

```bash
python3 inventory_reorder_alert.py
```

## Input File

The script expects a file named `stock.csv` in the project directory.

Example:

```csv
item_name,current_quantity,reorder_threshold
Laptop,5,10
Mouse,50,20
Keyboard,2,12
Monitor,15,15
USB Cable,8,10
Printer,0,5
```

## Output

The script:

* Displays a restock report in the terminal.
* Creates a `restock_report.csv` file containing items that require restocking.
* Prints a simulated email alert summarizing low-stock items.

## Reflection

With more time, I would enhance this project by scheduling it to run automatically each day, integrating supplier APIs for automated purchase orders, tracking historical inventory trends for demand forecasting, and sending real email notifications instead of a simulated alert.
