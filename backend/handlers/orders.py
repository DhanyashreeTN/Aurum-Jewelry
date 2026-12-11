"""Checkout (test payment) and order history."""
import json, re, sqlite3, secrets
from ..db import rows, prod, PQ
from ..utils import Err, need, req_str, num
from ..config import TEST_CARD


def place_order(r, c):
    need(r); b = r['body']; items = b.get('items') or []
    addr = req_str(b, 'address', 10, 400); phone = req_str(b, 'phone', 10, 15)
    if not re.match(r'^\+?\d{10,14}$', phone): raise Err(400, 'Invalid phone number')
    if not items: raise Err(400, 'Cart is empty')
    card = re.sub(r'\D', '', str(b.get('card', '')))
    if card != TEST_CARD: raise Err(402, 'Payment declined. Use test card 4242 4242 4242 4242')  # test-mode gateway
    total, lines = 0, []
    for it in items:
        p = c.execute('select * from products where id=?', (it.get('id'),)).fetchone(); q = int(it.get('qty', 0))
        if not p or q < 1: raise Err(400, 'Invalid cart item')
        if p['stock'] < q: raise Err(409, f"Only {p['stock']} left of {p['name']}")
        total += p['price'] * q; lines.append((p, q))
    oid = c.execute('insert into orders(user_id,total,payment,address,phone) values(?,?,?,?,?)', (r['user']['id'], total, 'Paid (test) ref ' + secrets.token_hex(4).upper(), addr, phone)).lastrowid
    for p, q in lines:
        c.execute('insert into order_items(order_id,product_id,name,price,qty) values(?,?,?,?,?)', (oid, p['id'], p['name'], p['price'], q))
        c.execute('update products set stock=stock-? where id=?', (q, p['id']))
    return {'id': oid, 'total': total}

def with_items(c, os_):
    for o in os_: o['items'] = rows(c, 'select * from order_items where order_id=?', (o['id'],))
    return os_

def my_orders(r, c): need(r); return with_items(c, rows(c, 'select * from orders where user_id=? order by id desc', (r['user']['id'],)))
