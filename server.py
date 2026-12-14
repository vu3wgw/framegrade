from engine import *
import hmac,os,sys
from wsgiref.simple_server import make_server
from threading import Lock
model=Scorer()
lock=Lock()
token=os.getenv('FG_TOKEN','')
def api(env,start):
 path=env['PATH_INFO'];method=env['REQUEST_METHOD']
 origin=env.get('HTTP_ORIGIN','')
 headers=[('Cache-Control','no-store'),('X-Content-Type-Options','nosniff')]
 if origin and origin in os.getenv('FG_ORIGINS','').split(','):
  headers+= [('Access-Control-Allow-Origin',origin),('Access-Control-Allow-Headers','Content-Type, Authorization'),('Access-Control-Allow-Methods','GET, POST, OPTIONS'),('Vary','Origin')]
 def reply(code,obj,typ='application/json'):
  b=obj if isinstance(obj,bytes) else json.dumps(obj).encode()
  start(code,headers+[('Content-Type',typ),('Content-Length',str(len(b)))])
  return [b]
 if method=='OPTIONS':return reply('200 OK',{})
 if method=='GET' and path in ['/','/framegrade.js']:
  name,mime=('index.html','text/html') if path=='/' else ('framegrade.js','application/javascript')
  return reply('200 OK',(ROOT/name).read_bytes(),mime+'; charset=utf-8')
 if method=='GET' and path=='/health':return reply('200 OK',dict(version=VERSION,build=model.build,auth=bool(token)))
 if path!='/v1/score' or method!='POST':return reply('404 Not Found',dict(error='Use POST /v1/score'))
 if token and not hmac.compare_digest(env.get('HTTP_AUTHORIZATION','').encode(),('Bearer '+token).encode()):
  return reply('401 Unauthorized',dict(error='A valid access token is required'))
 try:
  n=int(env.get('CONTENT_LENGTH') or '0')
  if n<=0 or n>12582912:return reply('413 Payload Too Large',dict(error='Provide 1 byte to 12 MiB with Content-Length'))
  blob=env['wsgi.input'].read(n)
  if len(blob)!=n:raise ValueError()
  with lock:out=model.score(blob)
 except (OSError,ValueError,Image.DecompressionBombError,OverflowError,SyntaxError):
  return reply('400 Bad Request',dict(error='Use a still PNG, JPEG or WebP, at least 32 px per side and up to 16 MP'))
 return reply('200 OK',out)
if __name__=='__main__':
 port=int(os.getenv('FG_PORT','8796'))
 with make_server('127.0.0.1',port,api) as server:
  print('FrameGrade '+VERSION+' http://127.0.0.1:'+str(port),flush=True)
  server.serve_forever()
