"""SQLite connection and query helpers."""
import json, os, sqlite3
from .config import DB_PATH, SCHEMA_FILE, UPLOAD_DIR
from .security import hp
from database.seed import seed


def db():
    c = sqlite3.connect(DB_PATH); c.row_factory = sqlite3.Row; c.execute('pragma foreign_keys=on'); return c


def rows(c, q, a=()): return [dict(r) for r in c.execute(q, a).fetchall()]

def prod(r):
    r['images'] = json.loads(r['images']); return r

PQ = 'select p.*, c.name category, c.slug cat_slug from products p join categories c on c.id=p.category_id '


def init():
    """Create tables from database/schema.sql and load sample data."""
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    c = db(); c.executescript(open(SCHEMA_FILE, encoding='utf-8').read())
    seed(c, hp); c.commit(); c.close()
