from scraper.engine import candidate_links, extract_fields, authorization

def test_candidate_links_finds_vehicle_listing():
    html = """
    <html><body><article class='listing-card'>
      <a href='/cars/toyota-corolla-2010'>Toyota Corolla 2010 ETB 850,000</a>
    </article></body></html>
    """
    rows = candidate_links(html, "https://example.com/cars")
    assert len(rows) == 1
    assert rows[0]["url"] == "https://example.com/cars/toyota-corolla-2010"

def test_extract_fields_keeps_missing_values_null():
    fields = extract_fields("Toyota Corolla ETB 850,000 2010 120,000 km")
    assert fields["year"] == 2010
    assert fields["asking_price_text"] == "ETB 850,000"
    assert fields["mileage_text"] == "120,000 km"
    assert fields["make"] is None
    assert fields["model"] is None

def test_collection_is_disabled_by_default():
    cfg = {
        "collection_enabled": False,
        "terms_reviewed": False,
        "platform_permission_confirmed": False
    }
    allowed, reason = authorization(cfg, True)
    assert allowed is False
    assert reason == "collection_disabled_in_source_config"
