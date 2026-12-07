from payments import process_csv

file_path = input("Enter CSV file path: ").strip()

try:
    result = process_csv(file_path)
    print(result)
except FileNotFoundError:
    print("CSV file not found")
except FileExistsError:
    print("A processing lock already exists")
