"""HTTP server: static files, generated placeholder images and JSON API dispatch."""
import json, re, os, mimetypes
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from .config import UPLOAD_DIR, FRONTEND_DIR
from .db import db, init
from .routes import ROUTES
from .utils import Err
from .images import art_svg, find_photo

class H(BaseHTTPRequestHandler):
    def send(self, code, body, ctype='application/json'):
        if not isinstance(body, bytes): body = (json.dumps(body) if ctype == 'application/json' else body).encode()
        self.send_response(code); self.send_header('Content-Type', ctype); self.send_header('Content-Length', str(len(body))); self.end_headers(); self.wfile.write(body)
    def handle_any(self, method):
        u = urlparse(self.path); path = u.path
        if method == 'GET' and not path.startswith('/api'):
            if path.startswith('/img/'):
                photo = find_photo(path[5:].rsplit('.', 1)[0])
                if photo: return self.send(200, open(photo, 'rb').read(), mimetypes.guess_type(photo)[0] or 'image/jpeg')
                return self.send(200, art_svg(path[5:]), 'image/svg+xml')
            base, rel = (UPLOAD_DIR, path[9:]) if path.startswith('/uploads/') else (FRONTEND_DIR, 'index.html' if path == '/' else path[1:])
            fp = os.path.realpath(os.path.join(base, rel))
            if not fp.startswith(os.path.realpath(base)) or not os.path.isfile(fp): return self.send(404, {'error': 'Not found'})
            return self.send(200, open(fp, 'rb').read(), mimetypes.guess_type(fp)[0] or 'application/octet-stream')
        c = db()
        try:
            n = int(self.headers.get('Content-Length') or 0)
            try: body = json.loads(self.rfile.read(n)) if n else {}
            except ValueError: raise Err(400, 'Invalid JSON')
            tok = (self.headers.get('Authorization') or '').replace('Bearer ', '')
            user = c.execute('select u.id,u.name,u.email,u.role from sessions s join users u on u.id=s.user_id where s.token=?', (tok,)).fetchone()
            for m_, pat, fn in ROUTES:
                mt = re.fullmatch(pat, path)
                if m_ == method and mt:
                    out = fn({'m': mt.groups(), 'q': parse_qs(u.query), 'body': body, 'user': dict(user) if user else None, 'token': tok}, c); c.commit(); return self.send(200, out)
            raise Err(404, 'Unknown endpoint')
        except Err as e: c.rollback(); self.send(e.code, {'error': e.msg})
        except Exception as e: c.rollback(); print('ERROR', repr(e)); self.send(500, {'error': 'Server error'})
        finally: c.close()
    do_GET = lambda s: s.handle_any('GET'); do_POST = lambda s: s.handle_any('POST'); do_PUT = lambda s: s.handle_any('PUT'); do_DELETE = lambda s: s.handle_any('DELETE')
    def log_message(self, *a): pass


def main():
    init(); port = int(os.environ.get('PORT', 8000)); print(f'Aurum Jewelry running at http://localhost:{port}')
    ThreadingHTTPServer(('0.0.0.0', port), H).serve_forever()
