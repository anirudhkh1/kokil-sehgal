"""Preview the site at http://localhost:8000 :  python scripts/serve.py"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class Server(ThreadingHTTPServer):
    request_queue_size = 128  # the default of 5 drops images on picture-heavy pages


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")  # always show the latest edit
        super().end_headers()


if __name__ == "__main__":
    public = Path(__file__).resolve().parent.parent / "public"
    print("http://localhost:8000")
    Server(("127.0.0.1", 8000), partial(Handler, directory=str(public))).serve_forever()
