from pathlib import Path
import io,hashlib,json
from PIL import Image,ImageOps
import numpy as np
ROOT=Path(__file__).resolve().parent
VERSION='6.0.0'
def decode(blob):
 if len(blob)>12582912:raise ValueError('12 MiB maximum')
 with Image.open(io.BytesIO(blob),formats=['PNG','JPEG','WEBP']) as im:
  if im.width*im.height>16000000 or min(im.size)<32 or getattr(im,'n_frames',1)!=1:raise ValueError('Use a single still, at least 32 px per side, up to 16 MP')
  rgba=ImageOps.exif_transpose(im).convert('RGBA')
  rgb=Image.new('RGB',rgba.size,(128,128,128))
  rgb.paste(rgba,mask=rgba.getchannel('A'))
  return rgb
def features(im):
 a=np.asarray(im.resize((224,224),Image.Resampling.BICUBIC),dtype=np.float64)/255
 gray=a@np.array([.299,.587,.114])
 sat=a.max(2)-a.min(2)
 def desc(x):
  return [x.mean(),x.std(),*np.quantile(x,[.1,.5,.9])]
 out=[]
 for x in (gray,sat,a[:,:,0]-a[:,:,1],a[:,:,2]-a[:,:,1]):
  out.extend(desc(x))
  out.extend(desc(x[56:-56,56:-56]))
 for r in (1,2,4,8,16):
  x=gray.reshape(224//r,r,224//r,r).mean((1,3))
  dx=np.abs(np.diff(x,axis=1))[:-1];dy=np.abs(np.diff(x,axis=0))[:,:-1]
  g=dx+dy
  out.extend(desc(g))
  out.extend([np.mean(g>.16),np.mean(g<.008),np.mean(dx>dy)])
  out.extend(desc(g.reshape(g.shape[0],-1).mean(0)))
 out.extend([np.mean(gray<.04),np.mean(gray>.96),np.mean(sat>.65)])
 return np.array(out)
def encoder(path):
 import onnxruntime as ort
 opts=ort.SessionOptions()
 opts.intra_op_num_threads=1
 opts.inter_op_num_threads=1
 opts.use_deterministic_compute=True
 sess=ort.InferenceSession(str(path),sess_options=opts,providers=['CPUExecutionProvider'])
 def embed(im):
  a=np.asarray(im.resize((224,224),Image.Resampling.BICUBIC),dtype=np.float32)/255
  a=(a-[.48145466,.4578275,.40821073])/[.26862954,.26130258,.27577711]
  z=sess.run(None,{'pixel_values':a.transpose(2,0,1)[None].astype('float32')})[0][0].astype(float)
  return z/np.linalg.norm(z)
 return embed
def kernel(a,b):
 # Squared distances in standardized visual feature space
 d=np.maximum(0,(a*a).sum(1)[:,None]+(b*b).sum(1)-2*(a@b.T))
 return .72*np.exp(-.32*d)+.28*np.exp(-2*d)
def transform(f,e,mu,sd):
 z=np.clip((f-mu)/sd,-4,4)
 return np.concatenate([z*(.55/np.sqrt(z.shape[-1])),e],axis=-1)
class Scorer:
 def __init__(self):
  fingerprint=hashlib.sha256()
  for name in ('clip.onnx','head.npz','engine.py'):
   fingerprint.update(hashlib.sha256((ROOT/name).read_bytes()).digest())
  self.build=fingerprint.hexdigest()[:16]
  self.embed=encoder(ROOT/'clip.onnx')
  with np.load(ROOT/'head.npz') as head:
   self.mu,self.sd,self.x,self.w,self.bias=[head[k] for k in ('mu','sd','x','w','bias')]
 def score(self,blob):
  im=decode(blob)
  z=transform(features(im),self.embed(im),self.mu,self.sd)
  sim=kernel(z[None],self.x)[0]
  value=int(round(float(np.clip(self.bias+sim@self.w,0,100))))
  return dict(version=VERSION,build=self.build,sha256=hashlib.sha256(blob).hexdigest(),quality=value,coverage='reference' if max(sim)>.99999 else ('distant' if max(sim)<.50 else 'estimated'))
