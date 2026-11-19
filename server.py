
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.path = "/index.html"
        return super().do_GET()

# Try different ports until one works
PORTS = [8080, 8000, 3000, 5000, 9000, 0]

for port in PORTS:
    try:
        server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
        break
    except OSError as e:
        print(f"Port {port} unavailable: {e}")
else:
    raise RuntimeError("Could not start server")

actual_port = server.server_address[1]

print(f"Serving files from: {ROOT}")
print(f"Server running: http://localhost:{actual_port}")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped")
finally:
    server.server_close()
