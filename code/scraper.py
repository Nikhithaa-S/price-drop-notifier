
import requests
from bs4 import BeautifulSoup
import re
import json


def get_product_details(product_url):

    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept-Language": "en-IN,en;q=0.9"
    }

    try:
        response = requests.get(
            product_url,
            headers=headers,
            timeout=15
        )

        print("Amazon Status Code:", response.status_code)

        if response.status_code != 200:
            print("Amazon request failed.")
            return "Title not found", None

        print("FINAL URL:", response.url)

        with open("amazon_debug.html", "w", encoding="utf-8") as f:
            f.write(response.text)

        print("Amazon HTML saved successfully!")

        soup = BeautifulSoup(response.text, "html.parser")

        # Get product title
        title_tag = soup.find("span", id="productTitle")

        if title_tag:
            title = title_tag.get_text(strip=True)
        else:
            title = "Title not found"

        # Get product price
        price = None

        price_selectors = [
            "#corePrice_feature_div .a-offscreen",
            "#corePriceDisplay_desktop_feature_div .a-offscreen",
            "span.a-price span.a-offscreen",
            "#priceblock_ourprice",
            "#priceblock_dealprice"
        ]

        for selector in price_selectors:

            tag = soup.select_one(selector)

            if tag:
                price_text = tag.get_text(strip=True)

                match = re.search(
                    r'[\d,]+(?:\.\d{1,2})?',
                    price_text
                )

                if match:
                    price = float(
                        match.group().replace(",", "")
                    )
                    break

        # Try structured product data
        if price is None:

            for script in soup.find_all(
                "script",
                type="application/ld+json"
            ):

                try:
                    data = json.loads(
                        script.string or script.get_text()
                    )

                    items = data if isinstance(data, list) else [data]

                    for item in items:

                        if not isinstance(item, dict):
                            continue

                        offers = item.get("offers", {})

                        if isinstance(offers, list):
                            offers = offers[0] if offers else {}

                        if isinstance(offers, dict):
                            raw_price = offers.get("price")

                            if raw_price is not None:
                                price = float(
                                    str(raw_price).replace(",", "")
                                )
                                break

                    if price is not None:
                        break

                except (ValueError, TypeError):
                    continue

        print("PRODUCT TITLE:", title)
        print("PRODUCT PRICE:", price)

        return title, price

    except requests.exceptions.RequestException as e:
        print("Amazon connection error:", e)
        return "Title not found", None
