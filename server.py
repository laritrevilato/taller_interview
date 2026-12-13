import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit


class APIHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if urlsplit(self.path).path == "/api/sucesso":
            self.send_json(200, {"sucesso": True})
        else:
            self.send_json(404, {"erro": "Rota nao encontrada"})

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "8000"))
    with ThreadingHTTPServer((host, port), APIHandler) as server:
        print(f"API disponivel em http://{host}:{port}/api/sucesso", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
