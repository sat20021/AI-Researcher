"""
Carrier API Tool.

Mocks external carrier systems to fetch quotes and execute bookings.
Simulates network flakiness.
"""

import random

class CarrierAPIException(Exception):
    """Exception raised for API failures."""
    pass

def fetch_alternative_carriers(location: str, urgency: str) -> list[dict]:
    """
    Fetches alternative carrier quotes based on location and urgency.
    Raises CarrierAPIException randomly to simulate failure.
    """
    # 20% chance to simulate a connection timeout
    if random.random() < 0.2:
        raise CarrierAPIException("ConnectionTimeout: Failed to reach Carrier Network.")
        
    quotes = [
        {"carrier_id": "CARRIER-A", "cost": 1200, "eta_days": 2},
        {"carrier_id": "CARRIER-B", "cost": 800, "eta_days": 5}
    ]
    
    if urgency == "HIGH":
        quotes.append({"carrier_id": "CARRIER-FAST", "cost": 2500, "eta_days": 1})
        
    return quotes

def book_carrier(order_id: str, carrier_id: str) -> str:
    """
    Books the specific carrier for the order.
    """
    # 10% chance to simulate a booking failure
    if random.random() < 0.1:
        raise CarrierAPIException(f"BookingFailed: {carrier_id} rejected the load.")
        
    return f"Confirmed booking {order_id} with {carrier_id}."
