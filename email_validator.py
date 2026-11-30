def is_valid_email(email):
    if email.count("@") != 1:
        return False

    username, domain = email.split("@")

    return bool(username and domain)