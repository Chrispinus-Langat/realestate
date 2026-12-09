from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import os
os.chdir(os.path.dirname(__file__))
ThreadingHTTPServer(('0.0.0.0', int(os.environ.get('PORT', '3000'))), SimpleHTTPRequestHandler).serve_forever()
