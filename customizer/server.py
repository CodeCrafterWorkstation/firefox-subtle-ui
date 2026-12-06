import http.server
import json
import os
import re

PORT = 8765
DIRECTORY = os.path.dirname(os.path.abspath(__file__))
PARENT_DIR = os.path.dirname(DIRECTORY)

class ReuseHTTPServer(http.server.HTTPServer):
    allow_reuse_address = True

class ColorHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def do_POST(self):
        if self.path == '/save':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            payload = json.loads(post_data.decode('utf-8'))

            replacements = payload.get('replacements', {})
            icon_size = payload.get('sidebarIconSize', 20)
            item_spacing = payload.get('sidebarItemSpacing', 5)
            sidebar_edge = payload.get('sidebarSelectedEdge', '#CBCBCB')

            css_path = os.path.join(PARENT_DIR, 'userChrome.css')
            if not os.path.exists(css_path):
                self.send_response(404)
                self.end_headers()
                return

            with open(css_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # 1. Direct hex color replacements
            for old_hex, new_hex in replacements.items():
                if old_hex and new_hex and old_hex.lower() != new_hex.lower():
                    pattern = re.compile(re.escape(old_hex), re.IGNORECASE)
                    content = pattern.sub(new_hex, content)

            # 2. Update sidebar icon size, tree row height, item padding, and sidebar edge color
            try:
                size_int = int(icon_size)
                spacing_int = int(item_spacing)
                row_height = size_int + 7

                content = re.sub(r'--sidebar-icon-size:\s*\d+px;', f'--sidebar-icon-size: {size_int}px;', content)
                content = re.sub(r'--sidebar-tree-row-height:\s*\d+px;', f'--sidebar-tree-row-height: {row_height}px;', content)
                content = re.sub(r'--sidebar-item-padding:\s*\d+px;', f'--sidebar-item-padding: {spacing_int}px;', content)
                content = re.sub(r'--sidebar-selected-edge:\s*[^;]+;', f'--sidebar-selected-edge: {sidebar_edge};', content)
            except Exception as e:
                print("Error updating icon size/spacing/edge:", e)

            with open(css_path, 'w', encoding='utf-8') as f:
                f.write(content)

            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps({"status": "success"}).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

if __name__ == '__main__':
    server_address = ('', PORT)
    httpd = ReuseHTTPServer(server_address, ColorHandler)
    print(f"Server gestartet auf http://localhost:{PORT}")
    print("Öffne http://localhost:8765/customizer.html im Browser.")
    httpd.serve_forever()
