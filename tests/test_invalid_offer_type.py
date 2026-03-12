from utils.api_client import create_offer


def test_negative_offer_value():
    response = create_offer(1, "FLATX", -10, ["p1"])
    assert response.status_code != 200