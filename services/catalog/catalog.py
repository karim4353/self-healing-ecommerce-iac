# Simple placeholder catalog service (runs as a lightweight process)
from http.server import BaseHTTPRequestHandler, HTTPServer
import json, random, time

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith('/catalog'):
            time.sleep(random.choice([0.01, 0.02]))
            self.send_response(200)
            self.send_header('Content-Type','application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'items':[{'id':1,'name':'Widget'}]}).encode())

if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 8082), Handler)
    print('Catalog service running on 8082')
    server.serve_forever()
