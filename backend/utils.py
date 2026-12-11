"""Shared error type and validation helpers."""


class Err(Exception):
    def __init__(s, code, msg): s.code, s.msg = code, msg

def need(req, admin=False):
    if not req['user']: raise Err(401, 'Please log in')
    if admin and req['user']['role'] != 'admin': raise Err(403, 'Admin only')

def req_str(b, k, mn=1, mx=500):
    v = str(b.get(k, '')).strip()
    if not (mn <= len(v) <= mx): raise Err(400, f'{k} is required' if mn else f'{k} too long')
    return v

def num(b, k, lo=0):
    try: v = float(b.get(k))
    except (TypeError, ValueError): raise Err(400, f'{k} must be a number')
    if v < lo: raise Err(400, f'{k} must be >= {lo}')
    return v
