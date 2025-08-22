import http.server
import socketserver
import os
import urllib.parse


class HTMLRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):

        parsed_path = urllib.parse.urlparse(self.path)
        path = parsed_path.path


        if path == '/':
            path = '/About.html'


        file_path = os.path.join(os.getcwd(), path[1:])

        if not os.path.exists(file_path):

            self.send_error(404, "File not found")
            return


        if file_path.endswith('.html'):
            content_type = 'text/html'
        elif file_path.endswith('.css'):
            content_type = 'text/css'
        elif file_path.endswith('.js'):
            content_type = 'application/javascript'
        else:
            content_type = 'text/plain'


        try:
            with open(file_path, 'rb') as file:
                content = file.read()
            self.send_response(200)
            self.send_header('Content-type', content_type)
            self.send_header('Content-length', len(content))
            self.end_headers()
            self.wfile.write(content)

        except Exception as e:
            self.send_error(500, f"Server error: {str(e)}")


def run_server(port=8000):
    """Старт серверa"""
    with socketserver.TCPServer(("", port), HTMLRequestHandler) as httpd:
        print(f"порт сервера - {port}")
        print("ссылка для браузера - http://localhost:8000")

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nсервер остановлен")


if __name__ == "__main__":
    run_server()