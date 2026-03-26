import json
from pathlib import Path

accounts_file = Path("data/accounts.json")
with accounts_file.open() as f:
    accounts_dict = json.load(f)

# lookup
customer_name = "Acme Corp"
account_info = accounts_dict.get(customer_name, None)
if not account_info:
    # handle ambiguous / unsupported
    pass