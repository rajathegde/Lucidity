from utils.api_client import create_offer, apply_offer


def test_flat_amount_offer():

    # create offer
    create_offer(1, "FLATX", 10, ["p1"])

    # apply offer
    response = apply_offer(200, 1, 1)

    data = response.json()

    assert data["cart_value"] == 190

def test_percentage_offer():

    create_offer(1, "FLATX_PERCENT", 10, ["p1"])

    response = apply_offer(200, 1, 1)

    data = response.json()

    assert data["cart_value"] == 180

def test_segment_mismatch():

    create_offer(1, "FLATX", 20, ["p1"])

    response = apply_offer(200, 2, 1)

    data = response.json()

    assert data["cart_value"] == 200

def test_zero_cart_value():

    response = apply_offer(0, 1, 1)

    data = response.json()

    assert data["cart_value"] == 0

def test_offer_greater_than_cart():

    create_offer(1, "FLATX", 500, ["p1"])

    response = apply_offer(200, 1, 1)

    data = response.json()

    assert data["cart_value"] >= 0

def test_multiple_offers():
    create_offer(1, "FLATX", 10, ["p1"])
    create_offer(1, "FLATX", 20, ["p1"])
    response = apply_offer(200, 1, 1)
    assert response.json()["cart_value"] <= 190

def test_cart_value_less_than_offer():
    create_offer(1, "FLATX", 500, ["p1"])
    response = apply_offer(200, 1, 1)
    assert response.json()["cart_value"] >= 0