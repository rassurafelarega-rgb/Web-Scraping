import csv
import re
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


CATEGORY_URL = "https://adey-market.com/categories/cars/"
OUTPUT_CSV = "adey_market_detail_test.csv"

HEADERS = {
    "User-Agent": "EducationalCarMarketResearch/1.0"
}

# Output columns. Missing values are deliberately kept as empty strings.
FIELDS = [
    "Posted",
    "Location",
    "Category",
    "Condition",
    "Brand",
    "Model",
    "Transmission",
    "Fuel",
    "Year",
    "Mileage",
]

ALIASES = {
    "Posted": ["posted", "date posted", "posted on"],
    "Location": ["location", "city", "region"],
    "Category": ["category"],
    "Condition": ["condition", "item condition"],
    "Brand": ["brand", "make"],
    "Model": ["model"],
    "Transmission": ["transmission", "gearbox"],
    "Fuel": ["fuel", "fuel type"],
    "Year": ["year", "manufacture year", "manufacturing year"],
    "Mileage": ["mileage", "kilometers", "kilometres", "km driven"],
}


def clean_label(value):
    """Normalize a label so small punctuation/case differences do not matter."""
    return re.sub(r"[^a-z0-9 ]+", "", value.lower()).strip()


def save_csv(row):
    """Write the single inspected listing to CSV."""
    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=["Title", "Price", "Listing URL"] + FIELDS)
        writer.writeheader()
        writer.writerow(row)


def extract_label_value_pairs(soup):
    """
    Read common detail-page structures:
    - definition lists: <dt>Label</dt><dd>Value</dd>
    - tables: <tr><th>Label</th><td>Value</td></tr>
    - simple label/value containers
    """
    pairs = {}

    # Definition lists
    for label in soup.find_all("dt"):
        value = label.find_next_sibling("dd")
        if value:
            pairs[clean_label(label.get_text(" ", strip=True))] = value.get_text(" ", strip=True)

    # Tables
    for row in soup.find_all("tr"):
        cells = row.find_all(["th", "td"], recursive=False)
        if len(cells) >= 2:
            key = clean_label(cells[0].get_text(" ", strip=True))
            value = cells[1].get_text(" ", strip=True)
            if key and value:
                pairs[key] = value

    # Common key/value markup patterns
    for node in soup.find_all(["div", "li", "p", "span"]):
        classes = " ".join(node.get("class", [])).lower()
        if any(word in classes for word in ("label", "attribute", "detail", "feature", "spec")):
            label_text = node.get_text(" ", strip=True).rstrip(":")
            sibling = node.find_next_sibling()
            if sibling:
                value_text = sibling.get_text(" ", strip=True)
                if label_text and value_text and len(label_text) < 50:
                    pairs.setdefault(clean_label(label_text), value_text)

    return pairs


def extract_fields(soup):
    """Return the requested fields, leaving unavailable values blank."""
    pairs = extract_label_value_pairs(soup)
    result = {field: "" for field in FIELDS}

    # Match normalized labels against the known aliases.
    for output_field, aliases in ALIASES.items():
        for alias in aliases:
            key = clean_label(alias)
            value = pairs.get(key, "")
            if value:
                result[output_field] = value
                break

    # Fallback for pages where labels and values are rendered on separate text lines.
    lines = [
        line.strip()
        for line in soup.get_text("\n").splitlines()
        if line.strip()
    ]
    normalized_aliases = {
        clean_label(alias): output_field
        for output_field, aliases in ALIASES.items()
        for alias in aliases
    }

    for index, line in enumerate(lines):
        normalized_line = clean_label(line.rstrip(":"))
        if normalized_line in normalized_aliases:
            field = normalized_aliases[normalized_line]
            if not result[field] and index + 1 < len(lines):
                result[field] = lines[index + 1].strip()
                continue

        # Also support a label and value on the same line, e.g. "Posted 4 Dec 2026".
        for alias, field in normalized_aliases.items():
            if not result[field]:
                match = re.match(r"^" + re.escape(alias) + r"\s*:?\s+(.+)$", normalized_line)
                if match:
                    # Use the original line's remainder to preserve capitalization.
                    original = re.match(
                        r"^" + re.escape(alias) + r"\s*:?\s+(.+)$",
                        line,
                        flags=re.IGNORECASE,
                    )
                    if original:
                        result[field] = original.group(1).strip()
                    break

    return result


def main():
    session = requests.Session()
    session.headers.update(HEADERS)

    try:
        response = session.get(CATEGORY_URL, timeout=20)
        response.raise_for_status()
    except requests.RequestException as error:
        print("Could not load the category page:", error)
        return

    category_soup = BeautifulSoup(response.text, "html.parser")
    cards = category_soup.select("div.pcard")

    print("Vehicle cards found on page 1:", len(cards))
    if not cards:
        print("No cards matched 'div.pcard'. The page structure may have changed.")
        return

    # Show available cards without opening their detail pages.
    card_urls = []
    for number, card in enumerate(cards, start=1):
        link = card.find("a", href=lambda href: href and "/item/" in href)
        if not link:
            continue

        listing_url = urljoin(CATEGORY_URL, link["href"])
        title = link.get_text(" ", strip=True)
        card_urls.append((number, title, listing_url))
        print(f"{number}. {title or '(title unavailable)'}")

    if not card_urls:
        print("No vehicle item links were found.")
        return

    choice = input(
        "\nEnter the displayed card number to inspect ONE listing detail page: "
    ).strip()

    if not choice.isdigit():
        print("Please enter a valid card number.")
        return

    selected = next((item for item in card_urls if item[0] == int(choice)), None)
    if selected is None:
        print("That card number is not available.")
        return

    _, title, listing_url = selected
    print("\nInspecting one listing:", listing_url)

    try:
        detail_response = session.get(listing_url, timeout=20)
        detail_response.raise_for_status()
    except requests.RequestException as error:
        print("Could not load the selected listing:", error)
        return

    detail_soup = BeautifulSoup(detail_response.text, "html.parser")
    details = extract_fields(detail_soup)

    # Price is optional and is taken from the selected listing page if displayed.
    page_text = detail_soup.get_text(" ", strip=True)
    price_match = re.search(
        r"(?:ETB|Birr)\s*([\d,]+(?:\.\d+)?)|([\d,]+(?:\.\d+)?)\s*(?:ETB|Birr)",
        page_text,
        re.IGNORECASE,
    )
    price = ""
    if price_match:
        price = (price_match.group(1) or price_match.group(2)).replace(",", "")

    row = {
        "Title": title,
        "Price": price,
        "Listing URL": listing_url,
        **details,
    }

    print("\nEXTRACTED LISTING DETAILS")
    for field in ["Title", "Price", "Listing URL"] + FIELDS:
        print(f"{field}: {row.get(field, '')}")

    save_csv(row)
    print(f"\nSaved one inspected listing to: {OUTPUT_CSV}")
    print("Blank fields mean the value was not found on the selected listing page.")


if __name__ == "__main__":
    main()
