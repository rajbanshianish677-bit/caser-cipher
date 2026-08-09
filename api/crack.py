"""POST /api/crack — brute-force all 26 shifts of a ciphertext."""

import json
from http.server import BaseHTTPRequestHandler

from ._caesar import brute_force


class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length) or b"{}")
            message = str(body.get("message", ""))
            payload = {
                "results": [
                    {"shift": shift, "text": text}
                    for shift, text in brute_force(message)
                ]
            }
            status = 200
        except (ValueError, TypeError, json.JSONDecodeError) as exc:
            payload = {"error": f"Invalid request: {exc}"}
            status = 400

        data = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
