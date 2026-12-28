from pathlib import Path
from base64 import b64encode
import os
os.chdir(Path(__file__).parent)
html="""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Sandeep · Studio review</title>
<style>
body{margin:auto;padding:4vw;max-width:1450px;background:#f7f6f3;color:#212120;font:16px/1.5 system-ui}
h1{font:500 clamp(32px,5vw,78px)/1.1 Georgia;margin:22px 0}h2{font-weight:550;margin:48px 0 16px;border-top:1px solid #ccc;padding-top:16px}div{display:grid;gap:10px}figure{margin:0}img{width:100%;display:block}figcaption{font:500 13px system-ui;margin:8px 0 14px}p{max-width:76ch}small{letter-spacing:.13em;color:#655345}
@media(max-width:720px){div{grid-template-columns:1fr 1fr!important}}
</style><small>CHARACTER STUDY &nbsp; / &nbsp; APPROVAL PENDING</small>
<h1>Sandeep in neutral light</h1>
<p>Review the jaw, eyes and hairline in the front and profile views. The studio master uses strands. The GLB uses tapered cards, which still look broader at close range.</p>"""
def section(title,n,*items):
 global html
 html+=f'<h2>{title}</h2><div style="grid-template-columns:repeat({n},1fr)">'
 for file,caption in items:
  p=Path(file);uri='data:image/'+p.suffix[1:]+';base64,'+b64encode(p.read_bytes()).decode()
  html+=f'<figure><img src="{uri}" alt="{caption}"><figcaption>{caption}</figcaption></figure>'
 html+='</div>'
section('Approved design',1,('../../../public/assets/ref_model.webp','Full-body and portrait reference'))
section('Neutral turnaround',4,*[(f'0{i}.png',caption) for i,caption in enumerate(['Front','Three-quarter','Side','Back'],1)])
section('Face and silhouette',3,('../Portrait.png','Previous master'),('05.png','Revised master'),('WebFace.png','Reimported GLB under separate test lighting'),('../Profile.png','Previous profile'),('06.png','Revised profile'),('07.png','Crown and fringe'))
section('Additional facial reference',1,('../../../public/assets/Six-view facial modeling turnaround.png','Facial modeling sheet'))
section('Details',2,('08.png','Low-tops and denim hems'),('hand.png','Relaxed hand with grouped finger flex'))
section('GLB pose tests',3,('Fold.png','Folded pose'),('Open.png','Open pose'),('Flight.png','Flight pose'))
html+='<p>These are static tests of the portfolio’s base rotations. The web camera, scroll transitions and effects are excluded from this review.</p></html>'
Path('Studio_Review.html').write_text(html)
