import csv
import sys
import requests
from tkinter import Tk, filedialog

# Developed by Brennan Faires
 
SNIPEIT_URL = "https://itlp-inventory.int.colorado"  # Do not include a trailing slash
API_TOKEN = ""
headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Accept": "application/json",
}
 

def select_input_file():
    root = Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    path = filedialog.askopenfilename(
        title="Select input CSV (asset tags)",
        filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
    )
    root.destroy()
    if not path:
        print("No input file selected. Exiting.")
        sys.exit(1)
    return path
 
 
def select_output_file():
    root = Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    path = filedialog.asksaveasfilename(
        title="Save output CSV as",
        defaultextension=".csv",
        filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
        initialfile="asset_serials_output.csv",
    )
    root.destroy()
    if not path:
        print("No output file selected. Exiting.")
        sys.exit(1)
    return path
 
 
def read_asset_tags(input_csv):
    tags = []
    try:
        with open(input_csv, mode="r", encoding="utf-8-sig", newline="") as file:
            reader = csv.reader(file)
            next(reader, None)  # skip header
            for row in reader:
                if row and row[0].strip():
                    tags.append(row[0].strip())
    except FileNotFoundError:
        print(f"Error: {input_csv} not found.")
        sys.exit(1)
    except (csv.Error, UnicodeDecodeError) as e:
        print(f"Error reading CSV: {e}")
        sys.exit(1)
 
    if not tags:
        print("No asset tags found in the input file.")
        sys.exit(1)
 
    return tags
 
 
def fetch_serial(tag, session):
    url = f"{SNIPEIT_URL}/api/v1/hardware/bytag/{tag}"
    try:
        response = session.get(url, headers=headers, timeout=15)
    except requests.exceptions.Timeout:
        return [tag, "Timeout"]
    except requests.exceptions.ConnectionError:
        return [tag, "Connection Error"]
    except requests.exceptions.RequestException as e:
        return [tag, f"Request Error: {e}"]
 
    if response.status_code == 200:
        try:
            data = response.json()
        except ValueError:
            return [tag, "Invalid JSON Response"]
 
        if isinstance(data, dict) and data.get("status") == "error":
            return [tag, "Not Found"]
 
        payload = data.get("payload", data) if isinstance(data, dict) else {}
        serial = payload.get("serial", "N/A") if isinstance(payload, dict) else "N/A"
        return [tag, serial]
 
    elif response.status_code == 404:
        return [tag, "Not Found"]
    elif response.status_code == 401:
        return [tag, "Unauthorized (check API token)"]
    else:
        return [tag, f"API Error ({response.status_code})"]
 
 
def main():
    if "your-snipeit-instance.com" in SNIPEIT_URL or "your-api-token-here" in API_TOKEN:
        print("Error: Set SNIPEIT_URL and API_TOKEN before running.")
        sys.exit(1)
 
    input_csv = select_input_file()
    output_csv = select_output_file()
 
    asset_tags = read_asset_tags(input_csv)
    print(f"Processing {len(asset_tags)} asset tags...")
 
    results = []
    with requests.Session() as session:
        for i, tag in enumerate(asset_tags, start=1):
            results.append(fetch_serial(tag, session))
            print(f"[{i}/{len(asset_tags)}] {tag}")
# this is the main "functional code"w
    try:
        with open(output_csv, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Asset Tag", "Serial Number"])
            writer.writerows(results)
    except OSError as e:
        print(f"Error writing output file: {e}")
        sys.exit(1)
 
    print(f"Done! Results exported to {output_csv}")
 
 
if __name__ == "__main__":
    main()