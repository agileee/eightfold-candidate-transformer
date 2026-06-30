from normalizer.email_normalizer import normalize_email

def test_email():
    assert normalize_email(" JOHN.SMITH@GMAIL.COM ") == "john.smith@gmail.com"

if __name__ == "__main__":
    test_email()
    print("Email test passed.")