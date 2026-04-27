from http.server import HTTPServer, BaseHTTPRequestHandler
import os

HOST = os.getenv("BACKEND_HOST", "0.0.0.0")
PORT = int(os.getenv("BACKEND_PORT", "8080"))


class BaseHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)

        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()

        self.wfile.write("Hello from Effective Mobile!".encode("utf-8"))


if __name__ == "__main__":
    web_server = HTTPServer((HOST, PORT), BaseHandler)
    print(f"Server started: http://{HOST}:{PORT}")

    try:
        web_server.serve_forever()
    except KeyboardInterrupt:
        print("Server stopped")
    finally:
        web_server.server_close()
