import requests

BASE = "https://api.practicesoftwaretesting.com"


def test_products_list_returns_200():
    r = requests.get(f"{BASE}/products", timeout=10)
    assert r.status_code == 200
    assert len(r.json()["data"]) > 0


def test_price_filter_returns_only_products_in_range():
    r = requests.get(f"{BASE}/products", params={"between": "price,10,30"}, timeout=10)
    assert r.status_code == 200
    for product in r.json()["data"]:
        assert 10 <= product["price"] <= 30, f'{product["name"]} costs {product["price"]}'


def test_unknown_product_returns_404():
    r = requests.get(f"{BASE}/products/abc", timeout=10)
    assert r.status_code == 404

def test_product_details():
    product = requests.get(f"{BASE}/products", timeout=10)
    for product in product.json()["data"]:
     assert isinstance(product["price"], (int, float))
     assert isinstance(product["name"], str) 
     assert product["price"]>0 , f'{product["name"]} has price {product["price"]}'