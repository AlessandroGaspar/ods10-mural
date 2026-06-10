import http.server
import socketserver

PORTA = 8000

with socketserver.TCPServer(("", PORTA), http.server.SimpleHTTPRequestHandler) as servidor:
    print(f"Site rodando em: http://localhost:{PORTA}")
    servidor.serve_forever()