"""Local-only server fallback for browsers that restrict file:// scripts. Python 3.9+."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import webbrowser,threading,functools
root=Path(__file__).resolve().parents[1]
class Handler(SimpleHTTPRequestHandler):
 def end_headers(self):
  self.send_header('Cache-Control','no-cache');super().end_headers()
 def list_directory(self,path):
  self.send_error(403,'Directory listing disabled');return None
try:
 server=ThreadingHTTPServer(('127.0.0.1',8765),functools.partial(Handler,directory=str(root)))
except OSError as e:
 raise SystemExit('Port 8765 is busy. Close the previous NEETScore server first. '+str(e))
url='http://127.0.0.1:8765/';print('NEETScore is available at '+url+' . Keep this window open. Press Ctrl+C to stop.',flush=True);threading.Timer(.4,lambda:webbrowser.open(url)).start()
try:server.serve_forever()
except KeyboardInterrupt:pass
finally:server.server_close()
