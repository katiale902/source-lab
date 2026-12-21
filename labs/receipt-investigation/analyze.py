"""Summarize fictional request logs without inferring a security incident."""
import json
from pathlib import Path

def summarize(events):
    if not isinstance(events, list):
        raise ValueError("Expected a list of events")
    groups = {}
    for event in events:
        if not isinstance(event, dict) or set(event) != {"request", "sequence", "component", "outcome"}:
            raise ValueError("Invalid event fields")
        request, seq, component, outcome = (event[k] for k in ("request", "sequence", "component", "outcome"))
        if not isinstance(request, str) or not request or type(seq) is not int or seq < 1:
            raise ValueError("Invalid request or sequence")
        if not isinstance(component, str) or not component or outcome not in ("ok", "error", "denied"):
            raise ValueError("Invalid component or outcome")
        group = groups.setdefault(request, {})
        if seq in group:
            raise ValueError("Duplicate request sequence")
        group[seq] = event
    result = {}
    for request, group in sorted(groups.items()):
        ordered = [group[n] for n in sorted(group)]
        result[request] = {
            "first_error": next((row for row in ordered if row["outcome"] == "error"), None),
            "explicit_denials": [row for row in ordered if row["outcome"] == "denied"],
            "event_count": len(ordered),
        }
    return result

if __name__ == "__main__":
    data = json.loads(Path(__file__).with_name("events.json").read_text(encoding="utf-8"))
    print(json.dumps(summarize(data), indent=2))
