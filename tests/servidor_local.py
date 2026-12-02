"""Servidor estático local que imita a Netlify: /ruta/ -> /ruta/index.html y 404.html para lo que no existe.
Uso: python3 tests/servidor_local.py <carpeta> <puerto>"""
import http.server, os, sys, functools
root, port = os.path.abspath(sys.argv[1]), int(sys.argv[2])
class H(http.server.SimpleHTTPRequestHandler):
    def send_error(self, code, message=None, explain=None):
        p = os.path.join(root, "404.html")
        if code == 404 and os.path.exists(p):
            body = open(p, "rb").read(); self.send_response(404); self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
        else: super().send_error(code, message, explain)
    def list_directory(self, path): self.send_error(404); return None
    def log_message(self, *a): pass
http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(H, directory=root)).serve_forever()
