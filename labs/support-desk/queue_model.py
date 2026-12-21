"""Fictional support queue: exercise the state machine; never use real records."""
TRANSITIONS = {"open": {"waiting", "resolved"}, "waiting": {"open", "resolved"}, "resolved": {"open"}}

def change_status(tickets, project, ticket_id, expected, target):
    key = (project, ticket_id)
    if key not in tickets or tickets[key] != expected:
        raise ValueError("Missing or stale ticket")
    # Investigation: why should an arbitrary status be rejected?
    if target not in TRANSITIONS.get(expected, set()):
        raise ValueError("Invalid transition")
    tickets[key] = target

if __name__ == "__main__":
    tickets = {("fictional-shop","T-01"): "open", ("fictional-magazine","T-01"): "open"}
    change_status(tickets, "fictional-shop", "T-01", "open", "waiting")
    print(tickets)
