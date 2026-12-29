"""A virtual sensor and a local HTTP gateway. No internet or credentials."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
from urllib.request import urlopen, Request
from urllib.error import HTTPError


class Gateway(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        if self.path != "/sample":
            return self.send_error(404)
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 1024:
                return self.send_error(413)
            c = json.loads(self.rfile.read(length))["celsius"]
            if type(c) not in (int, float) or not -40 <= c <= 125:
                raise ValueError
        except (ValueError, KeyError, TypeError):
            return self.send_error(400)
        if c >= 30:
            self.server.hot = True
        elif c <= 28:
            self.server.hot = False
        body = json.dumps({"hot": self.server.hot}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def run():
    with HTTPServer(("127.0.0.1", 0), Gateway) as server:
        server.hot = False
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            url = f"http://127.0.0.1:{server.server_port}/sample"
            for c, expected in [(27, False), (30, True), (29, True),
                                (999, 400), (29, True), (28, False)]:
                request = Request(url, json.dumps({"celsius": c}).encode(),
                                  {"Content-Type": "application/json"})
                try:
                    with urlopen(request, timeout=3) as response:
                        result = json.load(response)["hot"]
                except HTTPError as error:
                    result = error.code
                    error.close()
                assert result == expected
                print(c, result)
        finally:
            server.shutdown()
            worker.join()


if __name__ == "__main__":
    run()
