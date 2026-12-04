import csv
import sys
import requests
import json
from tkinter import Tk, filedialog

class SnipeIT_API_Utility:
    def __init__(self, snipeit_url, api_token):
        self.snipeit_url = snipeit_url
        self.api_token = api_token

        self.headers = {
            "Authorization": f"Bearer {self.api_token}",
            "Accept": "application/json",
            "Content-Type": "application/json"
        }

    # internal
    def validate_api_token(self, session):
        url = f"{self.snipeit_url}/api/v1/hardware"
        try:
            response = session.get(url, headers=self.headers, timeout=15)
            if response.status_code == 200:
                return True
            else:
                print(f"API token validation failed with status code: {response.status_code}")
                return False
        except requests.exceptions.RequestException as e:
            print(f"Error validating API token: {e}")
            return False

    # external, used for GUI login validation
    def validate_api_token(self, snipeit_url, api_token):
        url = f"{snipeit_url}/api/v1/hardware"
        try:
            session = requests.Session()
            response = session.get(url, headers=self.headers, timeout=15)
            if response.status_code == 200:
                return True
            else:
                print(f"API token validation failed with status code: {response.status_code}")
                return False
        except requests.exceptions.RequestException as e:
            print(f"Error validating API token: {e}")
            return False

    def select_input_file(self):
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
    
    def select_output_file(self):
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
   
    def get_id_from_asset_tag(self, tag, session):

        try: 
                response = requests.get( f"{self.snipeit_url}/api/v1/hardware/bytag/{tag}", headers=self.headers)
                if response.status_code == 200:
                    data = response.json()
                    id = data.get("id")
                    return id
        except:
            print(f"Error fetching ID for asset tag {tag}.")
            return None

    def read_asset_tags(self, input_csv):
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

    def change_status_by_id(self, id, session, status_id="", notes="", archived=0):
        url = f"{self.snipeit_url}/api/v1/hardware/{id}"
        payload = {
            "status_id": status_id,
            "notes": notes,
            "archived": archived,
            # "assigned_user": "int32",
            # "location_id": "int32"
            # "assigned_user": "int32",
            # "assigned_location": "int32",
            # "location_id": "int32"
            # "assigned_asset": None,
            # "company_id": None,
            # "serial": "null",
            # "order_number": "null",
            # "warranty_months": None,
            # "purchase_cost": None,
            # "purchase_date": "null",
            # "requestable": False,
            # "rtd_location_id": None,
            # "name": "null",
            # "location_id": "null"
        }

        try:
            response = session.get(url, headers=self.headers, timeout=15)
        except requests.exceptions.Timeout:
            return [id, "Timeout"]
        except requests.exceptions.ConnectionError:
            return [id, "Connection Error"]
        except requests.exceptions.RequestException as e:
            return [id, f"Request Error: {e}"]

        if response.status_code == 200:
            try:
                response = session.patch(url, json=payload, headers=self.headers, timeout=15)
            except requests.exceptions.Timeout:
                return [id, "Timeout"]
            except requests.exceptions.ConnectionError:
                return [id, "Connection Error"]
            except requests.exceptions.RequestException as e:
                return [id, f"Request Error: {e}"]

            if response.status_code == 200:
                return [id, "Success"]
            else:
                return [id, f"API Error ({response.status_code})"]

    def checkin_by_id(self, id, session): #review this code
        url = f"{self.snipeit_url}/api/v1/hardware/{id}/checkin"

        payload = {
                "status_id": 19,  # Checked In"
            }

        try:
            response = session.post(url, json=payload, headers=self.headers, timeout=15)
        except requests.exceptions.Timeout:
            return [id, "Timeout"]
        except requests.exceptions.ConnectionError:
            return [id, "Connection Error"]
        except requests.exceptions.RequestException as e:
            return [id, f"Request Error: {e}"]

        if response.status_code == 200:
            return [id, "Checked In"]
        else:
            return [id, f"API Error ({response.status_code})"]

    def fetch_serial(self,tag, session):
        url = f"{self.snipeit_url}/api/v1/hardware/bytag/{tag}"
        try:
            response = session.get(url, headers=self.headers, timeout=15)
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

    def write_results_to_csv(self, results, output_csv):
        try:
            with open(output_csv, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["Asset Tag", "Status ID"])  # Write function name and docstring as header])
                writer.writerows(results)
        except OSError as e:
            print(f"Error writing output file: {e}")
            sys.exit(1)


# TODO: bake in duplicate checking, key,v pair?
    def batch_retire_assets(self, status_id, notes, archived, input_csv=None, output_csv=None):
    
        asset_tags = self.read_asset_tags(input_csv)
        print(f"Processing {len(asset_tags)} asset tags...")
    
        results = []

        # interesting issue to solve with duplicate checking on the asset tags, 
        with requests.Session() as session:
            for i, tag in enumerate(asset_tags, start=1):
                id = self.get_id_from_asset_tag(tag, session)
                if id:
                    checkin_result = self.checkin_by_id(id, session)
                    print(f"[{i}/{len(asset_tags)}] {tag} - Check-in result: {checkin_result[1]}")

                    result = self.change_status_by_id(id, session, status_id, notes, archived)
                    results.append(result)
                    print(f"[{i}/{len(asset_tags)}] {tag} - {result[1]}")
                results.append((tag, session))
                print(f"[{i}/{len(asset_tags)}] {tag}")

        self.write_results_to_csv(results, output_csv)

        print(f"Done! Results exported to {output_csv}")
