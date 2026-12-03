import csv
import sys
import requests
import json
from tkinter import Tk, filedialog

''' TODO: Build out GUI for selecting input/output files, status ID, notes, and archived option 

- open up utility for other functionalities we may need
- secure entry of api token and snipeit url

SANITY CHECK (akin to Brett's sanity check module), 

- maybe bake this into a microsoft edge extension? for browser integration, rather than desktop app gui

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

'''
realAPI_TOKEN = "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJhdWQiOiIxIiwianRpIjoiOTI4MzgzNWMwNTk5MGRkNWZjOWRhZDY1ODUxYzUxODI1NjZkMzMzMmY4MTUwNzZmMmE1OWZlNGE5MWU2MDRkMjdlOGFmOTE1NjMzYjUwODEiLCJpYXQiOjE3ODQ4MjMwODkuOTcyMjQ2LCJuYmYiOjE3ODQ4MjMwODkuOTcyMjUxLCJleHAiOjI0MTU5NzUwODkuNDg4MTg1LCJzdWIiOiIzMzc1NiIsInNjb3BlcyI6W119.mRSQH9Yq9qB-NWqqrtyQWwTyKZ-lOcbluFSZYU51It3WkrkoZtva1BOdbXFegc8t2uZzHMNkfMluczTQy4rj8Uook1wKofQjgRZdPTp6RPjvWBozBbcz1GoXdD1Dnp58fhvoPU7_oHTCgwvyU_LZXL-EA4RcjV8vd2_0c7qWcWlObnv7Yyo0I5aybO2GMXPfkrgRvuZxE6EwRkiMm3nwaigbnUaDdtmuFqEEdOkFVGnl2hu0p6dlg8nvip7ESHfrzS50sUHT_r-nC_pnXvfhMfZn0zc7MehC_-3mhsaspVfUiE1t86Jx6Jj3f3PkL3J0HTCEwJeMF5jume7sZNmf5j81r8awv6WB-rIksmT8K-PDdLGnXO7qzPhbOsIhDTiM2QkUSI99WGcn1qhEx0nFh8fX6UldTBOLybyFaYfPdPnsuAzEDMKtVQyfBjF5ovCssuRG176qypu7J7CqvebZ_PN3Cs4lAJLBjQDsjdNmwfOshCrjtczyWIsVYeK2n77vxqJO7jdoU57v8rIpOBAEVwId0FqBlkIor7NM1IWzAkN8IAFaNod93DvcL_WEDGJ0yZ_YdVzJh9XxMbQ1sU5UCNcjiCo1BZyXnEqfeNgAw7lPtcloI1BASyvpo1dSPtDX5w6ECkRjD0Wb_vepscSBhj3u0aO49f2FX8OtlCHaT7g"
testAPI_TOKEN = "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJhdWQiOiIxIiwianRpIjoiY2FiMDZlMzU1NWFhZTNhZDQ5ZTU0NjBlZDI0Yzc4ZTU0MzVjNWFhNTI1ZDcxNTE3YzQzNDU2NzhiODgyZTk5NDRhMjZhMGEzMWNjYzZjZTkiLCJpYXQiOjE3OTQ2MDIzOTUuMjkyOTMzLCJuYmYiOjE3OTQ2MDIzOTUuMjkyOTQsImV4cCI6MjQyNTc1NDM5NC45NTQ1MSwic3ViIjoiMzM3NTYiLCJzY29wZXMiOltdfQ.XYjJOtp89JeN0GT8aRgOPwlcC_bTIQIyrxPcJxvmX7WuSZo1VOdhnMH7WbpUiCm3wlz-JfdUxm9Y5H4fY_b33NGnj-mZ2WoVyXC5BK-b8rLurNJrlev3rrqPQ4ZJ4KPA-HuPpEiP9x9fCgTJMNlXAlCL79h-dON_W1hxUKSE6RHPkPmQycQ1UCQa9lVvGQSug6I53LihOT7tnVmHaCHJLp9KSp_WAF76b2z-q_KE9WevLMClNF_4SjMDxyBIwBNmTfNmh60Fn8zG9WABSQqIfPx4v4QONBQZcLPFNCF4ril9LAgmVnnt925WEmz6CicrUV6RCNyibWb1VXTvzcFZgK6LBP-chI6DkmnUTXVQ1kOfwx-_9YjoOmcO7N9PAJFVCBdejQNAmuUFLeXaEY7a1l3s0_AP5oXafWIH8kAZ74xvFD7Aw96kf6BZHSwr0MOa7aPqG0oinyC2erIJG42yT2BYjaSp95O5S7kxwW5Uu44b_zJ537M3XMoRyMYKI-E9GaRHh6oCbagFLPf8rRHvgqEG_g_-W7pzflajvANuBxnME_33vevcChKQvntZFYsnPhlsfUHDAcp8bMol6MmjuMan4lciKJyGomm1rkPWka5tUGWpXMld03I9qtMCvAjK6UEgpDA08gwL1oI3EDwCkXYan15UfpbcWcy7KIdeBtE"


class SnipeIT_API_Utility:
    def __init__(self, snipeit_url, api_token, QA):
        self.snipeit_url = snipeit_url
        self.api_token = api_token
        self.QA = QA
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

    def batch_retire_assets(self, status_id, notes, archived="1"):
        
        # Configuration for retirement:

        status_id = 3  # Retired
        notes = "Retired via API by Zac Abero for #10995, ITLP/ECEE Surplus Property Disposal - Summer 2026 (Hardware refresh)"
        archived = 1  # Set to True to archive the asset after retiring


        if "your-snipeit-instance.com" in SNIPEIT_URL or "your-api-token-here" in API_TOKEN:
            print("Error: Set SNIPEIT_URL and API_TOKEN before running.")
            sys.exit(1)
    
        input_csv = self.select_input_file()
        output_csv = self.select_output_file()
    
        asset_tags = self.read_asset_tags(input_csv)
        print(f"Processing {len(asset_tags)} asset tags...")
    
        results = []
        with requests.Session() as session:
            for i, tag in enumerate(asset_tags, start=1):
                id = self.get_id_from_asset_tag(tag, session)
                if id:
                    checkin_result = self.checkin_by_id(id, session)
                    print(f"[{i}/{len(asset_tags)}] {tag} - Check-in result: {checkin_result[1]}")

                    result = self.change_status_by_id(id, session, status_id=status_id, notes=notes, archived=archived)
                    results.append(result)
                    print(f"[{i}/{len(asset_tags)}] {tag} - {result[1]}")
                results.append((tag, session))
                print(f"[{i}/{len(asset_tags)}] {tag}")

        self.write_results_to_csv(results, output_csv)

        print(f"Done! Results exported to {output_csv}")

if __name__ == "__main__":
    utility = SnipeIT_API_Utility(uhhbruh, awwbruh, QA=True)
    utility.batch_retire_assets(status_id=3, notes="Retired via API by Zac Abero for #10995, ITLP/ECEE Surplus Property Disposal - Summer 2026 (Hardware refresh)", archived=1)