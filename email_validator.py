def is_valid_email(email):
    if email.count("@") != 1:
        return False

    username, domain = email.split("@")

    if username == "":
        return False

    if domain == "":
        return False

    return True