import json,urllib.request,os,sys,pathlib
blob=pathlib.Path(sys.argv[1]).read_bytes()
url='http://127.0.0.1:'+os.getenv('FG_PORT','8796')+'/v1/score'
headers={'Content-Type':'application/octet-stream'}
if os.getenv('FG_TOKEN'):headers['Authorization']='Bearer '+os.environ['FG_TOKEN']
def once():
 with urllib.request.urlopen(urllib.request.Request(url,data=blob,headers=headers),timeout=45) as f:
  return json.load(f)
rows=[once() for _ in range(5)]
if any(r!=rows[0] for r in rows):sys.exit('Repeatability check failed')
print('Five identical results',rows[0])
