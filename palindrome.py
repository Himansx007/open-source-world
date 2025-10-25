import string

def is_palindrome(s: str) -> bool:
    i, j = 0, len(s) - 1
    allowed = set(string.ascii_letters + string.digits)
    while i < j:
        while i < j and s[i] not in allowed:
            i += 1
        while i < j and s[j] not in allowed:
            j -= 1
        if s[i].lower() != s[j].lower():
            return False
        i += 1
        j -= 1
    return True

