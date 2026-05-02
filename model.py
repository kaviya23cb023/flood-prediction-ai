def predict_flood_risk(rainfall, flood_history):
    try:
        rainfall = float(rainfall)
    except ValueError:
        return {
            "risk_level": "Unknown",
            "color": "Gray",
            "explanation": "Invalid rainfall data.",
            "recommendation": "Please enter a valid number for rainfall."
        }

    # High Risk (STRICT condition)
    if rainfall > 100 and flood_history == 'High':
        return {
            "risk_level": "High Risk",
            "color": "Red",
            "explanation": "Heavy rainfall combined with high historical flood risk.",
            "recommendation": "Evacuate if necessary and follow government alerts."
        }

    # Warning (moderate condition)
    elif 50 <= rainfall <= 100 or flood_history == 'Medium':
        return {
            "risk_level": "Warning",
            "color": "Yellow",
            "explanation": "Moderate rainfall or historical risk detected.",
            "recommendation": "Stay alert and prepare for possible flooding."
        }

    # Safe
    elif rainfall < 50 and flood_history == 'Low':
        return {
            "risk_level": "Safe",
            "color": "Green",
            "explanation": "Low rainfall and low flood history.",
            "recommendation": "No immediate risk."
        }

    # Default fallback
    else:
        return {
            "risk_level": "Warning",
            "color": "Yellow",
            "explanation": "Mixed conditions.",
            "recommendation": "Monitor weather updates."
        }