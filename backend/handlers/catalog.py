"""Public catalogue endpoints."""
import json, re, sqlite3, secrets
from ..db import rows, prod, PQ
from ..utils import Err, need, req_str, num


def categories(r, c): return rows(c, 'select * from categories')

def products(r, c):
    q, a = r['q'], []; w = []
    if q.get('cat'): w.append('c.slug=?'); a.append(q['cat'][0])
    if q.get('q'): w.append('(p.name like ? or p.description like ?)'); a += [f"%{q['q'][0]}%"] * 2
    min_value = max_value = None
    try:
        if q.get('min'):
            v = float(q['min'][0])
            if v < 0: raise ValueError()
            min_value = v; w.append('p.price>=?'); a.append(v)
        if q.get('max'):
            v = float(q['max'][0])
            if v < 0: raise ValueError()
            max_value = v; w.append('p.price<=?'); a.append(v)
        if min_value is not None and max_value is not None and min_value > max_value:
            raise Err(400, 'Minimum price cannot be greater than maximum price')
    except Err:
        raise
    except (TypeError, ValueError):
        raise Err(400, 'Enter valid non-negative minimum and maximum prices')
    if q.get('available', [''])[0] == '1': w.append('p.stock>0')
    order = {'low': 'p.price asc', 'high': 'p.price desc', 'new': 'p.id desc', 'name': 'p.name collate nocase asc'}.get(q.get('sort', [''])[0], 'p.id asc')
    return [prod(x) for x in rows(c, PQ + ('where ' + ' and '.join(w) if w else '') + ' order by ' + order, a)]

def product(r, c):
    x = rows(c, PQ + 'where p.id=?', (r['m'][0],))
    if not x: raise Err(404, 'Product not found')
    return prod(x[0])
