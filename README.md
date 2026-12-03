# SnipeIT-Utility
A small utility specific python-based integration of the SnipeIT API (https://snipe-it.readme.io/reference/api-overview)

TODO: 

- create a prompt that asks a retire message (assign to notes, similar to a git commit)

if QA:
    API_TOKEN = testAPI_TOKEN
    SNIPEIT_URL = "https://itlp-inventoryqa.int.colorado.edu"  # QA
else:
    API_TOKEN = realAPI_TOKEN
    SNIPEIT_URL = "https://itlp-inventory.int.colorado.edu"  # Production

            # Configuration for retirement:

        status_id = 3  # Retired
        notes = "Retired via API by Zac Abero for #10995, ITLP/ECEE Surplus Property Disposal - Summer 2026 (Hardware refresh)"
        archived = 1  # Set to True to archive the asset after retiring
