class FrameGrade extends HTMLElement {
 connectedCallback(){
  if(this.shadowRoot)return
  const el=this.attachShadow({mode:'open'})
  el.innerHTML=`<style>
  :host{display:block;color:#eeeae0;font:16px/1.5 system-ui;background:#172227;border-radius:18px;padding:24px}
  label{display:block;text-align:center;cursor:pointer;border:1px dashed #89b5aa;background:#0e191f;border-radius:12px;padding:32px 12px;color:#90e7cf}label:hover,label:focus-within{background:#224039}
  input[type=file]{display:block;margin:12px auto 0;max-width:100%}input::file-selector-button,button{background:#a9eacf;color:#0a2625;border:0;font:inherit;padding:7px 14px;border-radius:6px;cursor:pointer}
  input[type=password]{padding:10px;margin-bottom:12px}article{display:flex;gap:16px;align-items:center;border-bottom:1px solid #33464b;padding:16px 0}img{width:28%;height:109px;object-fit:contain;background:#0c1419}b{overflow-wrap:anywhere}div{flex:1;min-width:0}strong{font-size:32px;color:#a9eacf}small{display:block;color:#b9c8ce;overflow-wrap:anywhere}footer{margin-top:12px}button{margin-top:14px}
  </style><input hidden type=password placeholder="Access token" autocomplete=off><label>Drop stills here or browse<input type=file accept="image/png,image/jpeg,image/webp" multiple></label><footer aria-live=polite></footer><button hidden>Download JSON</button><section></section>`
  const q=s=>el.querySelector(s), endpoint=(this.getAttribute('endpoint')||'').replace(/\/$/,'')
  const token=q('[type=password]'),label=q('label'),stat=q('footer'),out=q('section'),button=q('button')
  let queue=Promise.resolve(),n=0,done=0,rows=[]
  const health=fetch(endpoint+'/health').then(r=>r.json()).then(x=>{token.hidden=!x.auth;stat.textContent='Quality / 100 · v'+x.version+' · '+x.build}).catch(()=>stat.textContent='Cannot connect to scoring server')
  function add(files){
   for(const file of files){
    n++
    queue=queue.then(async()=>{
     await health
     let row=document.createElement('article')
     row.innerHTML='<img alt=""><div><b></b><small></small></div><strong>…</strong>'
     row.querySelector('b').textContent=file.name
     let img=row.querySelector('img'),url=URL.createObjectURL(file)
     img.onload=img.onerror=()=>URL.revokeObjectURL(url);img.src=url;out.prepend(row)
     try{
      let headers={'Content-Type':'application/octet-stream'}
      if(token.value)headers.Authorization='Bearer '+token.value
      let res=await fetch(endpoint+'/v1/score',{method:'POST',headers,body:file})
      let x=await res.json()
      if(!res.ok)throw Error(x.error)
      rows.push({filename:file.name,...x});button.hidden=false
      row.querySelector('strong').textContent=x.quality
      row.querySelector('small').textContent=x.coverage+' · '+x.build+' · '+x.sha256.slice(0,12)
      el.host.dispatchEvent(new CustomEvent('framegrade-result',{detail:x,bubbles:true,composed:true}))
     }catch(err){row.querySelector('strong').textContent='—';row.querySelector('small').textContent=err.message}
     stat.textContent=(++done)+' / '+n+' processed · '+rows.length+' scored'
    })
   }
  }
  q('[type=file]').onchange=e=>{add(Array.from(e.target.files));e.target.value=''}
  label.ondragover=e=>e.preventDefault()
  label.ondrop=e=>{e.preventDefault();add(e.dataTransfer.files)}
  button.onclick=()=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(rows,null,2)],{type:'application/json'}));a.download='framegrade.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}
 }
}
if(!customElements.get('frame-grade'))customElements.define('frame-grade',FrameGrade)

