import csv
import os

file_path = "inventory.csv"


def create_file():
    if not os.path.exists(file_path):
        with open(file_path, mode="w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["name", "price", "quantity"])


def read_data():
    create_file()
    with open(file_path, mode="r") as f:
        reader = csv.reader(f)
        return list(reader)


def save_data(rows):
    with open(file_path, mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)


def add_row(row):
    with open(file_path, mode="a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(row)
