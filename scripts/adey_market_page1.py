import re
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


# Page 1: limited card-structure test
url = "https://adey-market.com/categories/cars/"

headers = {
    "User-Agent": "EducationalCarMarketResearch/1.0"
}

response = requests.get(
    url,
    headers=headers,
    timeout=20
)

print("Status code:", response.status_code)

if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    if soup.title:
        print("Website title:", soup.title.get_text(strip=True))
    else:
        print("Website title: Not found")

    # Adey Market vehicle listing cards observed during inspection.
    cards = soup.select("div.pcard")

    print(f"\nVehicle cards found: {len(cards)}")

    if not cards:
        print(
            "No cards matched 'div.pcard'. "
            "The page structure or selector may have changed."
        )

    for number, card in enumerate(cards, start=1):

        # Find the vehicle's item link, not the seller/profile link.
        listing_link = card.find(
            "a",
            href=lambda href: href and "/item/" in href
        )

        if listing_link:
            title = listing_link.get_text(" ", strip=True)
            listing_url = urljoin(url, listing_link["href"])
        else:
            title = ""
            listing_url = ""

        # Extract the displayed price from the card's text.
        card_text = card.get_text(" ", strip=True)

        price_match = re.search(
            r"(?:ETB|Birr)\s*([\d,]+(?:\.\d+)?)"
            r"|([\d,]+(?:\.\d+)?)\s*(?:ETB|Birr)",
            card_text,
            re.IGNORECASE
        )

        if price_match:
            price = price_match.group(1) or price_match.group(2)
            price = price.replace(",", "")
        else:
            price = ""

        print(f"\nCAR CARD {number}")
        print("Title:", title or "Not found")
        print("Price:", price or "Not found")
        print("Listing URL:", listing_url or "Not found")
        print("Raw card text:", card_text)

else:
    print("Website could not be accessed.")
