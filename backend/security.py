"""Password hashing (PBKDF2-SHA256)."""
import hashlib, secrets


def hp(p, s=None):
    s = s or secrets.token_hex(8)
    return s + '$' + hashlib.pbkdf2_hmac('sha256', p.encode(), s.encode(), 100000).hex()

def chk(p, h): return secrets.compare_digest(hp(p, h.split('$')[0]), h)
