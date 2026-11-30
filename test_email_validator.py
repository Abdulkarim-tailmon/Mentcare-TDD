from email_validator import is_valid_email

def test_valid_email():
    assert is_valid_email("patient@example.com") == True

def test_missing_at():
    assert is_valid_email("patientexample.com") == False

def test_missing_username():
    assert is_valid_email("@example.com") == False

def test_missing_domain():
    assert is_valid_email("patient@") == False

def test_empty_email():
    assert is_valid_email("") == False