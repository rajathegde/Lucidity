import requests

BASE_URL = "http://localhost:9001"


def create_offer(restaurant_id, offer_type, offer_value, segments):
    payload = {
        "restaurant_id": restaurant_id,
        "offer_type": offer_type,
        "offer_value": offer_value,
        "customer_segment": segments
    }

    response = requests.post(f"{BASE_URL}/api/v1/offer", json=payload)
    return response


def apply_offer(cart_value, user_id, restaurant_id):
    payload = {
        "cart_value": cart_value,
        "user_id": user_id,
        "restaurant_id": restaurant_id
    }

    response = requests.post(f"{BASE_URL}/api/v1/cart/apply_offer", json=payload)
    return response