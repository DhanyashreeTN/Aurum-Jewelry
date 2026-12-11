"""Admin-only endpoints: products, categories, uploads, orders, customers, reports."""
import base64, os
import json, re, sqlite3, secrets
from ..db import rows, prod, PQ
from ..utils import Err, need, req_str, num
from ..config import UPLOAD_DIR
from .orders import with_items


def a_prod_fields(r, c):
    b = r['body']
    if not c.execute('select 1 from categories where id=?', (b.get('category_id'),)).fetchone(): raise Err(400, 'Invalid category')
    imgs = [i for i in b.get('images', []) if isinstance(i, str)]
    return (b['category_id'], req_str(b, 'name', 2, 120), req_str(b, 'description', 0, 1000), num(b, 'price', 1), int(num(b, 'stock')), str(b.get('weight', ''))[:20], json.dumps(imgs))

def a_prod_add(r, c):
    need(r, True); f = a_prod_fields(r, c)
    return {'id': c.execute('insert into products(category_id,name,description,price,stock,weight,images) values(?,?,?,?,?,?,?)', f).lastrowid}

def a_prod_edit(r, c):
    need(r, True); f = a_prod_fields(r, c)
    c.execute('update products set category_id=?,name=?,description=?,price=?,stock=?,weight=?,images=? where id=?', f + (r['m'][0],)); return {'ok': 1}

def a_prod_del(r, c):
    need(r, True)
    try: c.execute('delete from products where id=?', (r['m'][0],))
    except sqlite3.IntegrityError: raise Err(409, 'Cannot delete')
    return {'ok': 1}

def a_upload(r, c):
    need(r, True); m = re.match(r'data:image/(png|jpeg|webp|gif);base64,(.+)', str(r['body'].get('data', '')), re.S)
    if not m: raise Err(400, 'Only png/jpeg/webp/gif images')
    raw = base64.b64decode(m.group(2))
    if len(raw) > 3_000_000: raise Err(400, 'Image too large (max 3MB)')
    fn = secrets.token_hex(8) + '.' + ('jpg' if m.group(1) == 'jpeg' else m.group(1)); open(os.path.join(UPLOAD_DIR, fn), 'wb').write(raw); return {'url': '/uploads/' + fn}

def a_cat_add(r, c):
    need(r, True); n = req_str(r['body'], 'name', 2, 60)
    try: return {'id': c.execute('insert into categories(name,slug,blurb) values(?,?,?)', (n, re.sub(r'\W+', '-', n.lower()), str(r['body'].get('blurb', ''))[:200])).lastrowid}
    except sqlite3.IntegrityError: raise Err(409, 'Category exists')

def a_cat_edit(r, c):
    need(r, True); c.execute('update categories set name=?, blurb=? where id=?', (req_str(r['body'], 'name', 2, 60), str(r['body'].get('blurb', ''))[:200], r['m'][0])); return {'ok': 1}

def a_orders(r, c):
    need(r, True); return with_items(c, rows(c, 'select o.*, u.name customer, u.email from orders o join users u on u.id=o.user_id order by o.id desc'))

def a_order_status(r, c):
    need(r, True); s = r['body'].get('status')
    if s not in ('Placed', 'Processing', 'Shipped', 'Delivered', 'Cancelled'): raise Err(400, 'Invalid status')
    c.execute('update orders set status=? where id=?', (s, r['m'][0])); return {'ok': 1}

def a_customers(r, c):
    need(r, True); return rows(c, "select u.id,u.name,u.email,u.created, count(o.id) orders, coalesce(sum(o.total),0) spent from users u left join orders o on o.user_id=u.id and o.status!='Cancelled' where u.role='customer' group by u.id")

def a_report(r, c):
    need(r, True)
    return {'totals': dict(c.execute("select count(*) orders, coalesce(sum(total),0) revenue from orders where status!='Cancelled'").fetchone()),
            'by_category': rows(c, "select c.name, coalesce(sum(i.price*i.qty),0) revenue, coalesce(sum(i.qty),0) units from categories c left join products p on p.category_id=c.id left join order_items i on i.product_id=p.id left join orders o on o.id=i.order_id and o.status!='Cancelled' group by c.id"),
            'by_status': rows(c, 'select status, count(*) n from orders group by status'),
            'low_stock': rows(c, 'select id,name,stock from products where stock<=3 order by stock')}
