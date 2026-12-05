from app.services.recommendations import rank_vehicles


def test_budget_year_and_fuel_matches_are_explained():
    rows = [{'vehicle_id': 1, 'price_etb': 800000, 'year': 2018,
             'fuel_type': 'Petrol', 'transmission': 'Manual'}]
    ranked = rank_vehicles(rows, {'budget': '900000', 'min_year': '2017', 'fuel_type': 'Petrol'})
    assert ranked[0]['recommendation_score'] == 85
    assert 'Within your stated budget' in ranked[0]['recommendation_reasons']


def test_missing_data_is_not_invented():
    ranked = rank_vehicles([{'vehicle_id': 2, 'price_etb': None, 'year': None}],
                           {'budget': '500000', 'min_year': '2015'})
    assert ranked[0]['recommendation_score'] == 0
    assert 'No preference fields could be compared; inspect listing details' in ranked[0]['recommendation_reasons']
