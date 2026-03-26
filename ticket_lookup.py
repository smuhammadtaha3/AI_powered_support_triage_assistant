import json
import os
from pathlib import Path

# tickets_file = Path("data/tickets.json")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
tickets_path = os.path.join(BASE_DIR, "data", "tickets.json")
tickets_file = Path(tickets_path)
print(f"Looking for tickets file at: {tickets_file}")

with tickets_file.open() as f:
    tickets_list = json.load(f)

tickets_dict = {ticket["ticket_id"]: ticket for ticket in tickets_list}
ticket_id = input("Enter ticket ID: ")
if not ticket_id.startswith("T-"):
    print("Invalid ticket ID format. Please enter a valid ticket ID (e.g., T-2001).")
else:    
    ticket_info = tickets_dict.get(ticket_id, None)
    print(f"Ticket info for {ticket_id}: {ticket_info}")
    if not ticket_info:
        pass