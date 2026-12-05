"""MGRepeater simulation console. Never keys a physical transmitter."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json

PROFILES = ("Radioddity GM-30 Pro", "Radioddity GM-30", "Baofeng UV-5G", "Wouxun KG-935G", "BTECH GMRS-V2", "Custom / Other")

def frequencies(channel):
    if type(channel) is not int or not 15 <= channel <= 22:
        raise ValueError("Choose channel 15 through 22")
    return {"rx": round(467.55 + (channel-15)*.025, 3),
            "tx": round(462.55 + (channel-15)*.025, 3)}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            body = Path(__file__).with_name("index.html").read_bytes()
            kind = "text/html; charset=utf-8"
        elif self.path == "/api/status":
            body = json.dumps({"mode":"simulation","rf_enabled":False,
                               "profiles":PROFILES,"channels":{i:frequencies(i) for i in range(15,23)}}).encode()
            kind = "application/json"
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type",kind)
        self.send_header("Content-Length",str(len(body)))
        self.send_header("Cache-Control","no-store")
        self.send_header("X-Content-Type-Options","nosniff")
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1",8765), Handler) as server:
        print("MGRepeater simulation: http://127.0.0.1:8765")
        server.serve_forever()
