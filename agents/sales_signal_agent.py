import json

def sales_signal_agent(state):
    sales_note = state.get("sales_note", "")
    note_lower = sales_note.lower()

    # Local, deterministic keyword mapping to replace the cloud LLM call
    # This completely bypasses the 429 rate limit bottleneck!
    keywords_database = {
        "ipl": {"event": "IPL Match", "boost": 25.0},
        "finals": {"event": "Finals", "boost": 40.0},
        "promo": {"event": "Retail Promotion", "boost": 15.0},
        "discount": {"event": "Price Discount", "boost": 15.0},
        "concert": {"event": "Music Festival", "boost": 30.0},
        "monsoon": {"event": "Monsoon Shift", "boost": -10.0},
        "summer": {"event": "Summer Peak", "boost": 20.0},
        "heat": {"event": "Heatwave Spike", "boost": 35.0}
    }

    detected_boost = 0.0
    detected_event = "Standard Run-rate"

    # Quick local string match scanning
    for key, data in keywords_database.items():
        if key in note_lower:
            detected_boost = data["boost"]
            detected_event = data["event"]
            break  # Take the first high-priority match

    # Scale down to decimal format if your downstream equations multiply directly
    # e.g., 25% boost becomes 0.25. If your script uses raw integers, change this to: detected_boost
    state["demand_boost"] = detected_boost / 100.0 if detected_boost > 0 else 0.0

    print(f"\n[Sales Signal Agent - LOCAL CALCULATION]")
    print(f"-> Analyzed Note: '{sales_note}'")
    print(f"-> Detected Event: {detected_event}")
    print(f"-> Assigned Demand Boost: {state['demand_boost'] * 100}%\n")

    return state