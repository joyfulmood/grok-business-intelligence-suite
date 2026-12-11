"""Optional localhost-only Grok integration. Python 3.10+, no dependencies."""
import json, os, urllib.request, urllib.error
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
ROOT = Path(__file__).resolve().parent
class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)
    def do_GET(self):
        if self.path.split('?')[0] not in ('/', '/index.html', '/style.css', '/engine.js', '/examples.js', '/app.js'):
            self.send_error(404); return
        super().do_GET()
    def reply(self, status, payload):
        data = json.dumps(payload).encode()
        self.send_response(status); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_POST(self):
        if self.path != '/api/review': return self.reply(404, {'error':'Not found'})
        if self.headers.get('Origin') not in ('http://127.0.0.1:8765','http://localhost:8765') or self.headers.get('Host') not in ('127.0.0.1:8765','localhost:8765'):
            return self.reply(403, {'error':'Only local dashboard requests accepted'})
        if self.headers.get_content_type() != 'application/json': return self.reply(415, {'error':'JSON required'})
        key = os.environ.get('XAI_API_KEY')
        if not key: return self.reply(503, {'error':'Set XAI_API_KEY before starting the server, or copy the prompt into Grok.'})
        try:
            n = int(self.headers.get('Content-Length','0'))
            if not 0 < n <= 50000: raise ValueError()
            prompt = json.loads(self.rfile.read(n))['prompt']
            if not isinstance(prompt,str) or not prompt.strip(): raise ValueError()
        except (ValueError,KeyError,TypeError): return self.reply(400, {'error':'Invalid prompt or request too large'})
        body = {'model':os.getenv('XAI_MODEL','grok-4.7'),'input':prompt,'max_output_tokens':1000,'store':False}
        req=urllib.request.Request('https://api.x.ai/v1/responses',data=json.dumps(body).encode(),headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=60) as res: result=json.load(res)
            answer='\n'.join(c['text'] for item in result.get('output',[]) for c in item.get('content',[]) if c.get('type')=='output_text' and isinstance(c.get('text'),str))
            if not answer: raise ValueError('No response text')
        except urllib.error.HTTPError as exc: return self.reply(502,{'error':f'Grok API returned HTTP {exc.code}; check model access, key and billing.'})
        except (OSError,ValueError): return self.reply(502,{'error':'Grok request failed or returned no text.'})
        self.reply(200, {'review':answer})
if __name__=='__main__':
    print('Open http://127.0.0.1:8765 (Ctrl+C to stop)'); ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()
