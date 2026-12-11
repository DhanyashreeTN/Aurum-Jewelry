"""Registration, login, session and wishlist endpoints."""
import json, re, sqlite3, secrets
from ..db import rows, prod, PQ
from ..utils import Err, need, req_str, num
from ..security import hp, chk


def register(r, c):
    b = r['body']; n = req_str(b, 'name', 2, 80); e = req_str(b, 'email', 5, 120).lower(); p = req_str(b, 'password', 6, 100)
    if not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', e): raise Err(400, 'Invalid email')
    if c.execute('select 1 from users where email=?', (e,)).fetchone(): raise Err(409, 'Email already registered')
    uid = c.execute('insert into users(name,email,pw) values(?,?,?)', (n, e, hp(p))).lastrowid
    return session(c, uid)

def session(c, uid):
    t = secrets.token_urlsafe(32); c.execute('insert into sessions values(?,?)', (t, uid))
    u = dict(c.execute('select id,name,email,role from users where id=?', (uid,)).fetchone()); return {'token': t, 'user': u}

def login(r, c):
    b = r['body']; u = c.execute('select * from users where email=?', (str(b.get('email', '')).lower(),)).fetchone()
    if not u or not chk(str(b.get('password', '')), u['pw']): raise Err(401, 'Invalid email or password')
    return session(c, u['id'])

def logout(r, c): c.execute('delete from sessions where token=?', (r['token'],)); return {'ok': 1}

def me(r, c): need(r); return r['user']

def wl_list(r, c): need(r); return [prod(x) for x in rows(c, PQ + 'join wishlist w on w.product_id=p.id where w.user_id=?', (r['user']['id'],))]

def wl_add(r, c): need(r); c.execute('insert or ignore into wishlist values(?,?)', (r['user']['id'], r['m'][0])); return {'ok': 1}

def wl_del(r, c): need(r); c.execute('delete from wishlist where user_id=? and product_id=?', (r['user']['id'], r['m'][0])); return {'ok': 1}
