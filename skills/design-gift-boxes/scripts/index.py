from pathlib import Path
import json, re, sys, datetime
from html import escape
from urllib.parse import quote

root = Path(sys.argv[1]).resolve()
assets = Path(__file__).resolve().parents[1]/'assets'
data = json.loads((root/'source/page.json').read_text(encoding='utf-8-sig'))
def file(path, folder=None):
    f = (root/path).resolve(strict=True)
    assert f.is_file() and f.is_relative_to(root) and (not folder or path.startswith(folder+'/')), path
    return f
def link(path, label, cls=''):
    file(path)
    return f'<a class="{cls}" href="{quote(path)}">{escape(label)}</a>'
def rows(items):
    return ''.join('<div class="row">'+a+'<div>'+b+'</div></div>' for a,b in items)
def section(title, body):
    return '<section><h2>'+escape(title)+'</h2><div>'+body+'</div></section>' if body else ''
def steps(items):
    return '<ol>'+''.join('<li>'+escape(x)+'</li>' for x in items)+'</ol>' if items else ''
log = data['log']
previous = 0
history = []
for version, stamp, change, *paths in log:
    assert re.fullmatch(r'v[0-9]{2}',version) and int(version[1:])>previous
    previous = int(version[1:])
    dt = datetime.datetime.fromisoformat(stamp)
    assert dt.tzinfo and (not history or dt>=last), stamp
    last=dt
    refs = ' · '.join(link(p,Path(p).stem.removeprefix(version+'-').replace('-',' ')) for p in paths)
    history.insert(0,(f'<time datetime="{escape(stamp)}">{version} · {dt:%d %b %Y, %H:%M %Z}</time>',escape(change)+('<br>'+refs if refs else '')))
def current(path, folder):
    assert path.startswith(folder+'/'+version+'-'),path
    return file(path,folder)
images = data['gallery']
current(images[0][0], 'renders' if any(p.startswith('renders/') for p,_ in images) else 'art')
for path, label in images:
    assert label and path.split('/')[0] in ('art','renders')
    file(path)
thumbs=''.join(f'<button aria-pressed="{str(i==0).lower()}"><img src="{quote(p)}" alt="{escape(label)}"></button>' for i,(p,label) in enumerate(images))
viewer=''
if data.get('mesh'):
    import base64
    raw=current(data['mesh'],'models').read_bytes()
    assert len(raw)>84 and len(raw)==84+50*int.from_bytes(raw[80:84],'little')
    viewer='<script id="mesh" type="application/octet-stream">'+base64.b64encode(raw).decode()+'</script><script>'+(assets/'viewer.js').read_text(encoding='utf8')+'</script>'
    thumbs+='<button aria-pressed="false">3D</button>'
project=data.get('project')
action=''
if project:
    assert images[0][0].startswith('renders/'), 'Include a current render with the project'
    f=current(project,'models')
    assert f.suffix=='.3mf'
    action=link(project,'Download 3MF','primary')

colors=''.join(f'<span><i style="background:{c}"></i>{escape(n)}</span>' for c,n in data.get('colors',[]) if re.fullmatch('#[a-fA-F0-9]{6}',c))
profile=dict(data.get('profile',{}))
if data.get('plates'):profile['Plates']=str(len(data['plates']))
if data.get('colors'):profile['Colors']=str(len(data['colors']))
meta='<dl>'+''.join('<div><dt>'+escape(k)+'</dt><dd>'+escape(str(v))+'</dd></div>' for k,v in profile.items())+'</dl>' if profile else ''
meta+=('<div class="colors">'+colors+'</div>' if colors else '')
printing=''.join('<p>'+escape(x)+'</p>' for x in data.get('print',[]))
printing+=rows((f'<strong>Plate {i}<small>{escape(t)}</small></strong>',escape(x)) for i,(t,x) in enumerate(data.get('plates',[]),1))
if data.get('sample'):
    path,label,*tests=data['sample']
    current(path,'models')
    printing+='<details><summary>'+escape(label)+'</summary>'+link(path,'Fit sample · 3MF')+steps(tests)+'</details>'
body=section('Print layout',printing)+section('Assembly',steps(data.get('assembly',[])))
if data.get('checks'):
    body+='<details><summary>Source and measurements</summary><p>'+escape(data['checks'])+'</p>'+' · '.join(link(p,n) for p,n in data.get('links',[]))+'</details>'
body+=section('Design log',rows(history))
values=dict(title=escape(data['title']),version=version,first=quote(images[0][0]),alt=escape(images[0][1]),thumbs=thumbs if len(images)>1 or viewer else '',description=''.join('<p>'+escape(p)+'</p>' for p in data['description']),action=action,meta=meta,body=body,viewer=viewer)
page=re.sub(r'@@(\w+)@@',lambda m:values[m[1]],(assets/'index.html').read_text(encoding='utf8'))
(root/'index.html').write_text(page,encoding='utf8')
