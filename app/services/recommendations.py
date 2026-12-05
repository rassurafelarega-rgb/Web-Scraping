def rank_vehicles(vehicles, preferences):
    '''Transparent preference matching; missing fields are never guessed.'''
    try:
        budget = float(preferences.get('budget') or 0)
    except ValueError:
        budget = 0
    try:
        min_year = int(preferences.get('min_year') or 0)
    except ValueError:
        min_year = 0
    ranked = []
    for original in vehicles:
        vehicle = dict(original)
        score, reasons = 0, []
        price, year = vehicle.get('price_etb'), vehicle.get('year')
        if budget and price is not None:
            if float(price) <= budget:
                score += 40
                reasons.append('Within your stated budget')
            else:
                reasons.append('Above your stated budget')
        if min_year and year is not None:
            if int(year) >= min_year:
                score += 25
                reasons.append('Meets your minimum year')
            else:
                reasons.append('Older than your requested minimum year')
        for field, label, weight in (('fuel_type', 'fuel type', 20), ('transmission', 'transmission', 15)):
            wanted = (preferences.get(field) or '').strip().casefold()
            actual = str(vehicle.get(field) or '').strip().casefold()
            if wanted and actual:
                if wanted == actual:
                    score += weight
                    reasons.append('Matches your preferred ' + label)
                else:
                    reasons.append('Does not match your preferred ' + label)
        if not reasons:
            reasons.append('No preference fields could be compared; inspect listing details')
        vehicle['recommendation_score'] = score
        vehicle['recommendation_reasons'] = reasons
        ranked.append(vehicle)
    return sorted(ranked, key=lambda item: item['recommendation_score'], reverse=True)
