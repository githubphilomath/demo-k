from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import db  # Import our local db module

class CanteenHandler(BaseHTTPRequestHandler):
    
    def _set_headers(self, status=200):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        # CORS Headers - Crucial for frontend-backend communication on different ports
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_OPTIONS(self):
        # Handle pre-flight requests for CORS
        self._set_headers()

    def do_GET(self):
        if self.path == "/menu":
            menu_items = db.get_menu()
            self._set_headers()
            self.wfile.write(json.dumps(menu_items).encode('utf-8'))
        else:
            self._set_headers(404)
            self.wfile.write(json.dumps({"error": "Not Found"}).encode('utf-8'))

    def do_POST(self):
        if self.path == "/order":
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            try:
                order_data = json.loads(post_data)
                # Expecting: {"customer_name": "Alice", "items": [{"menu_id": 1, "quantity": 1}]}
                
                result = db.create_order(order_data['customer_name'], order_data['items'])
                
                if result['status'] == 'success':
                    self._set_headers(201)
                else:
                    self._set_headers(500)
                    
                self.wfile.write(json.dumps(result).encode('utf-8'))
                
            except Exception as e:
                self._set_headers(400)
                self.wfile.write(json.dumps({"error": str(e)}).encode('utf-8'))

def run(server_class=HTTPServer, handler_class=CanteenHandler, port=8000):
    server_address = ('', port) # '' means all available interfaces (localhost)
    httpd = server_class(server_address, handler_class)
    print(f"Starting Backend on http://localhost:{port}...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Backend...")
        httpd.server_close()

if __name__ == "__main__":
    run()
