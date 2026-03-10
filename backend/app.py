from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "0.0.0.0"
PORT = 8080
RESPONSE_TEXT = "Hello from Effective Mobile!"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not Found")
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(RESPONSE_TEXT.encode("utf-8"))

    def log_message(self, format, *args):
        return


def main():
    HTTPServer((HOST, PORT), Handler).serve_forever()


if __name__ == "__main__":
    main()
