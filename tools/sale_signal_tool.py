def sales_signal_agent(state):
    """
    Parses unstructured narrative notes to isolate business events
    and maps them to a local demand multiplier without cloud dependencies.
    """
    print("\n===== 🔍 EXECUTING LOCAL SALES SIGNAL PARSING =====")
    
    # 1. Grab raw sales note text from the global state dictionary
    # Convert to lowercase to ensure matching works perfectly regardless of case
    raw_note = state.get("sales_note", "").lower()
    
    # Initialize baseline defaults
    detected_event = "Standard Operations"
    calculated_boost = 0.0

    # 2. Local Token-Matching Dictionary (Our edge-computed "brain")
    # Maps key supply chain phrases to exact numerical multipliers
    signal_rules = {
        "ipl": {"event": "IPL Tournament", "boost": 0.20},
        "finals": {"event": "IPL Finals", "boost": 0.25},
        "promo": {"event": "Retail Promotion Active", "boost": 0.15},
        "summer": {"event": "Peak Summer Demand Spike", "boost": 0.10},
        "monsoon": {"event": "Active Monsoon Season Protocols", "boost": 0.05}
    }

    # 3. Scan the string note for active keywords
    # Prioritizes high-intensity triggers (like Finals over standard IPL)
    for keyword, rule in signal_rules.items():
        if keyword in raw_note:
            detected_event = rule["event"]
            calculated_boost = rule["boost"]
            # Keep looping to let stronger phrases overwrite weaker ones if they coexist
            if keyword == "finals":
                break

    # 4. Mutate the state object parameters cleanly
    state["event"] = detected_event
    state["demand_boost"] = calculated_boost

    print(f"✅ Text Scan Complete! Event Isolated: {detected_event}")
    print(f"📈 Demand Adjustment Value Set: +{calculated_boost * 100}%")
    print("==================================================\n")
    
    return state