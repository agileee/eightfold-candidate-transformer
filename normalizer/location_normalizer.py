LOCATION_MAP = {
    "bangalore": "Bengaluru",
    "bengaluru": "Bengaluru",
    "bombay": "Mumbai",
    "mumbai": "Mumbai",
    "delhi": "Delhi",
    "new delhi": "Delhi"
}

def normalize_location(location):
    if not location:
        return None
    key = location.lower().strip()

    return LOCATION_MAP.get(key, location)