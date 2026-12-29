import json,os,sys
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import urlparse,parse_qs
ITEMS={};NEXT=[1]
class H(BaseHTTPRequestHandler):
 def send_json(self,code,obj):
  b=json.dumps(obj).encode();self.send_response(code);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
 def auth(self):return self.headers.get("Authorization")==f"Bearer {os.environ.get('API_TOKEN','demo-token')}"
 def do_GET(self):
  u=urlparse(self.path)
  if u.path=="/health":return self.send_json(200,{"ok":True})
  if not self.auth():return self.send_json(401,{"error":"unauthorized"})
  if u.path=="/items":
   q=parse_qs(u.query);limit=min(int(q.get("limit",["20"])[0]),100);items=list(ITEMS.values())[:limit];return self.send_json(200,{"items":items,"count":len(items)})
  return self.send_json(404,{"error":"not found"})
 def do_POST(self):
  if not self.auth():return self.send_json(401,{"error":"unauthorized"})
  try:data=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))));name=data["name"].strip();assert name
  except Exception:return self.send_json(400,{"error":"name required"})
  item={"id":NEXT[0],"name":name};ITEMS[NEXT[0]]=item;NEXT[0]+=1;return self.send_json(201,item)
 def log_message(self,*a):pass
def make(port=0):return ThreadingHTTPServer(("127.0.0.1",port),H)
if __name__=="__main__":make(int(sys.argv[1]) if len(sys.argv)>1 else 8000).serve_forever()
