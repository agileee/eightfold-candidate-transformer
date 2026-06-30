from normalizer.phone_normalizer import normalize_phone

def test_phone():
    assert normalize_phone("+91 98765 43210") == "+919876543210"

if __name__ == "__main__":
    test_phone()
    print("Phone test passed.")