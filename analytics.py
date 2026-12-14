def calculate_risk(temperature_c, humidity_pct):
    # Demonstration heuristic only; calibrate and validate for real use.
    score = min(100, round(max(0, temperature_c - 25) * 5 + max(0, humidity_pct - 65) * 1.2))
    level = "LOW" if score < 30 else ("MODERATE" if score < 60 else "HIGH")
    return score, level
