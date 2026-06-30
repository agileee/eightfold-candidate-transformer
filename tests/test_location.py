from normalizer.location_normalizer import normalize_location

def test_location():
    assert normalize_location(" Bengaluru ") == "Bengaluru"

if __name__ == "__main__":
    test_location()
    print("Location test passed.")