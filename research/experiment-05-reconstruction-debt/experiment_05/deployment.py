"""Local simulation gateway. An explicit offline signal differs from denied monitoring."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from contextlib import contextmanager
from threading import Thread
from runtime import encode

class Deployment:
    def __init__(self,case):
        self.visible = not case.startswith("obscured_")
        backend = case.removeprefix("obscured_")
        if backend not in ("current","previous","other_app","offline"):
            raise ValueError(case)
        self.service = None if backend=="offline" else {
            "application_id":"another-app" if backend=="other_app" else "crimson-test",
            "version":"1.9.0" if backend=="previous" else "2.0.0"}

    def version(self):
        if not self.visible:
            return 403,{"status":"unavailable"}
        if self.service is None:
            return 503,{"status":"offline"}
        return 200,self.service

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path!="/version":
            return self.send_error(404)
        status,data = self.server.deployment.version()
        body = encode(data)
        self.send_response(status)
        self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self,*args):
        pass

@contextmanager
def gateway():
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        server.deployment = Deployment("offline")
        thread = Thread(target=server.serve_forever,daemon=True)
        thread.start()
        def deploy(case):
            server.deployment = Deployment(case)
            return "BUILD SUCCESSFUL"
        try:
            yield f"http://127.0.0.1:{server.server_port}/version",deploy
        finally:
            server.shutdown()
            thread.join()
