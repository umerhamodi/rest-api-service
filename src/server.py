from http.server import BaseHTTPRequestHandler,HTTPServer
import json,hashlib
orders={};idem={}
class H(BaseHTTPRequestHandler):
 def sendj(self,code,obj):
  b=json.dumps(obj).encode();self.send_response(code);self.send_header('content-type','application/json');self.send_header('ETag',hashlib.md5(b).hexdigest());self.end_headers();self.wfile.write(b)
 def do_GET(self):
  if self.path=='/health':return self.sendj(200,{'ok':True})
  if self.path.startswith('/orders'):return self.sendj(200,{'data':list(orders.values())[:20],'next_cursor':None})
  self.sendj(404,{'error':'not found'})
 def do_POST(self):
  if self.headers.get('Authorization')!='Bearer demo-token':return self.sendj(401,{'error':'unauthorized'})
  key=self.headers.get('Idempotency-Key')
  if key and key in idem:return self.sendj(200,idem[key])
  body=json.loads(self.rfile.read(int(self.headers.get('Content-Length',0))) or b'{}')
  o={'id':f"ord_{len(orders)+1}",'status':'created',**body};orders[o['id']]=o
  if key:idem[key]=o
  self.sendj(201,o)
if __name__=='__main__':HTTPServer(('0.0.0.0',8000),H).serve_forever()