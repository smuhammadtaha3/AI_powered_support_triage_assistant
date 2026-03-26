from knowledge import search_kb
from ticket_lookup import get_ticket
from account_lookup import get_account
from decision import Decision

def route_query(query: str) -> Decision:
    # Example logic
    if "ticket" in query.lower():
        return get_ticket(query)
    elif "account" in query.lower():
        return get_account(query)
    else:
        return search_kb(query)