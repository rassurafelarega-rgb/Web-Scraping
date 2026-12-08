import requests
from bs4 import BeautifulSoup

url = "https://adey-market.com/categories/cars?page=12"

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

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    if soup.title:
        print("Website title:", soup.title.get_text(strip=True))
    else:
        print("Website title: Not found")

    print("\nPage text preview:")
    print(soup.get_text(" ", strip=True)[:3000])

else:
    print("Website could not be accessed.")
