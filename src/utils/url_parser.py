from urllib.parse import urlsplit

def extract_hostname(user_input):
    user_input = user_input.strip()
    if not user_input.startswith(("http://", "https://")):
        user_input = "https://" + user_input

    result = urlsplit(user_input)
    return result.hostname