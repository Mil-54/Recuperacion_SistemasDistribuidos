import http.server
import socket

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/v1/saludo":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            hostname = socket.gethostname()
            response = f'{{"message": "¡Saludo para mi examen desde la API!", "container_id": "{hostname}"}}\n'
            self.wfile.write(response.encode())
        else:
            self.send_error(404)

if __name__ == "__main__":
    print("Servidor HTTP corriendo en el puerto 8080...")
    http.server.HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()