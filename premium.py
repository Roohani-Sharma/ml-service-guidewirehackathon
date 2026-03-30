def calculate_premium(risk_score):
    base_price = 20  # weekly base price (IMPORTANT constraint)
    premium = base_price * (1 + risk_score)
    return round(premium, 2)