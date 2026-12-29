import unittest,threading,urllib.request,json,sys;sys.path.insert(0,".");from src.server import make
class T(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.s=make();cls.port=cls.s.server_address[1];threading.Thread(target=cls.s.serve_forever,daemon=True).start()
 @classmethod
 def tearDownClass(cls):cls.s.shutdown()
 def req(self,path,method="GET",body=None,auth=True):
  r=urllib.request.Request(f"http://127.0.0.1:{self.port}{path}",method=method,data=json.dumps(body).encode() if body else None,headers={"Content-Type":"application/json",**( {"Authorization":"Bearer demo-token"} if auth else {})})
  with urllib.request.urlopen(r) as x:return x.status,json.load(x)
 def test_flow(self):
  self.assertEqual(self.req("/health")[1]["ok"],True);s,item=self.req("/items","POST",{"name":"Widget"});self.assertEqual(s,201);self.assertEqual(self.req("/items")[1]["count"],1)
