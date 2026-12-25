"""Generate offline reading pages and the map's ordered link index."""
from pathlib import Path
from html import escape as h
import json,re,os
os.chdir(Path(__file__).parent)
def read(file): return Path(file).read_text(encoding="utf-8").strip()
sources={}
for filename in ('sources','references'):
    for line in read('content/'+filename+'.txt').splitlines():
        key,label,url=line.split('|')
        assert key not in sources and label and url, key
        sources[key]=(label,'https://'+url)
posters=json.loads(read('content/posters.json'))
art=json.loads(read('content/media.json'))
for key,items in art.items():
    assert key in sources and items,key
    for kind,url,label in items:
        assert label and kind in ('image','video','youtube')
        if kind=='youtube':assert re.fullmatch('[a-zA-Z0-9_-]{11}',url)
        elif url.startswith('../media/'):assert Path(url[3:]).is_file()
        else:assert url.startswith('https://')
content=iter(x.split('|') for x in read('content/guide.txt').splitlines() if x)
questions=iter(x.split('|') for x in read('content/questions.txt').splitlines() if x)
decisions=iter(x for x in read('content/decisions.txt').splitlines() if x)
branches=iter(x for x in read('content/branches.txt').splitlines() if x)
pages=[]
def node(title,parent=None,practice=None):
    line=next(content)
    slug=re.sub('[^a-z0-9]+','-',title.lower()).strip('-')
    n=dict(name=title,url=slug+'.html',kids=[],path=parent['path']+[parent] if parent else [])
    if parent:parent['kids'].append(n)
    if len(n['path'])<3:
        assert len(line)==3,(title,line)
        n['intro'],n['case'],keys=line
        n['extra']=next(decisions if len(n['path'])==2 else branches)
    else:
        assert len(line)<=2,(title,line)
        n['intro']=line[0]
        label,keys,n['extra'],n['case']=practice.split('|')
        assert label==title,(label,title)
        if len(line)==2:
            keys+=' '+line[1]
    n['keys']=list(dict.fromkeys(keys.split()))
    assert n['keys'] and all(k in sources for k in n['keys']),title
    assert all(n[field].strip() for field in ('intro','extra','case')),title
    n['primary']=sources[n['keys'][0]][1].partition('#')[0]
    pages.append(n)
    return n
root=node('Marketing')
for branch_no,group in enumerate(read('marketing.txt').split('\n\n'),1):
    groups=read(f'content/practices/{branch_no:02d}.txt').split('\n\n')
    section,*topics=group.splitlines()
    branch=node(section,root)
    for row,practices in zip(topics,groups,strict=True):
        title,examples=row.split(' | ')
        topic=node(title,branch)
        prompts=next(questions)
        for label,prompt,case in zip(examples.split(' / '),prompts,practices.splitlines(),strict=True):
            node(label,topic,case)['prompt']=prompt
assert not list(content) and not list(questions) and not list(decisions) and not list(branches)
assert len(pages)==len(set(n['url'] for n in pages))==342
assert sum(len(n['path'])==3 for n in pages)==265
for field in ('case','primary'):
    seen={}
    for n in pages:
        value=' '.join(n[field].split()).casefold()
        assert value not in seen,(field,seen.get(value),n['name'])
        seen[value]=n['name']
def link(n,label=None):
    return f'<a href="{n["url"]}">{h(label or n["name"])}</a>'
def media(key):
    items=art.get(key,[])
    if not items:return ''
    cards=[]
    for kind,url,caption in items:
        label=h(caption)
        destination=sources[key][1]
        if kind=='video':
            view=f'<video poster="{h(posters[key])}" controls playsinline preload="none" aria-label="{label}" src="{h(url)}"></video>'
            action='Open video'
            destination=url
        else:
            youtube=kind=='youtube'
            if youtube:
                destination='https://www.youtube.com/watch?v='+url
                url='https://i.ytimg.com/vi/'+url+'/hqdefault.jpg'
            else:destination=url
            action='▶ Watch on YouTube' if youtube else 'View full size'
            view=f'<a class="preview {kind}" href="{h(destination)}" target="_blank" rel="noopener noreferrer"><img src="{h(url)}" alt="{label}" loading="lazy" referrerpolicy="no-referrer" onerror="this.parentElement.hidden=true"></a>'
        cards.append(f'<figure>{view}<figcaption>{label}<br><a href="{h(destination)}" target="_blank" rel="noopener noreferrer">{action} ↗</a></figcaption></figure>')
    return '<div id="media" class="gallery '+('pair' if len(cards)==2 and all(r[0]=='youtube' for r in items) else '')+'">'+''.join(cards)+'</div>'

def media_index():
    blocks=[]
    featured=('rootcase','business','higher','collabcase')
    for branch in [None]+root['kids']:
        rows=[]
        for n in pages:
            group=n['path'][1] if len(n['path'])>1 else n
            if n['keys'][0] in featured:group=None
            if group is not branch:continue
            entries=art.get(n['keys'][0])
            if not entries:continue
            kind,url,label=entries[0]
            isvideo=any(r[0]!='image' for r in entries)
            if kind=='youtube':url='https://i.ytimg.com/vi/'+url+'/hqdefault.jpg'
            if kind=='video':
                url=posters[n['keys'][0]]
            thumb=f'<img loading="lazy" referrerpolicy="no-referrer" alt="" src="{h(url)}" onerror="this.remove()">' if url else ''
            rows.append(f'<a href="guide/{n["url"]}#media"><div>{thumb}<small>{"▶ Video" if isvideo else "Image"}</small></div><b>{h(n["name"])}</b>{h(label)}</a>')
        if rows:blocks.append(f'<h2>{h(branch["name"]) if branch else "Featured examples"}</h2><div class="cards">{"".join(rows)}</div>')
    Path('examples.html').write_text(f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Visual examples — Marketing</title><link rel="stylesheet" href="guide.css">
<header><a class="home" href="index.html">← Back to map</a> The map of marketing</header>
<main class="library"><h1>Visual examples</h1><p>Explore {len(art)} examples by branch. Open any example to see the full explanation and sources.</p>
{''.join(blocks)}</main></html>""",encoding='utf-8')
media_index()
folder=Path('guide')
folder.mkdir(exist_ok=True)
for i,n in enumerate(pages):
    title=h(n['name'])
    path=n['path']
    depth=len(path)
    keys=n['keys']
    trail=' <span>›</span> '.join(link(a) for a in path)
    parent=path[-1] if path else root
    group=parent if depth==3 else n
    links=''.join(f'<li>{link(a) if a!=n else "<strong aria-current=page>"+title+"</strong>"}</li>' for a in group['kids'])
    related=['Branches','Topics','In practice','In this topic'][depth]
    cite=''.join(f'<a href="{h(sources[k][1])}" target="_blank" rel="noopener">{h(sources[k][0])} ↗</a>' for k in keys)
    prev=link(pages[i-1],'← '+pages[i-1]['name']) if i else ''
    nxt=link(pages[i+1],pages[i+1]['name']+' →') if i+1<len(pages) else ''
    exercise=''
    if depth==2:
        prompts=''.join(f'<li>{h(child["prompt"])}</li>' for child in n['kids'])
        exercise=f'<h2>Questions to explore</h2><ul class="prompts">{prompts}</ul>'
    page=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — The map of marketing</title><link rel="stylesheet" href="../guide.css"></head>
<body><header><a href="../index.html" class="home">← Back to map</a><a class="browse" href="../examples.html">Visual examples</a><small>{i+1} / {len(pages)}</small></header>
<main><nav aria-label="Parent sections">{trail}</nav>
<div class="layout"><article>
<small>{['Field guide','Branch','Topic','Practice'][depth]}</small>
<h1>{title}</h1>
<p class="intro">{h(n['intro'])}</p>
<p class="detail">{h(n['extra'])}</p>
<section><h2>Real-world example</h2><p>{h(n['case'])}</p></section>
{media(keys[0])}
{exercise}
<div class="refs"><small>Sources</small>{cite}</div>
</article><aside><h2>{related}</h2><ol>{links}</ol></aside></div>
<footer>{prev}{nxt}</footer></main></body></html>'''
    (folder/n['url']).write_text(page,encoding='utf-8')
Path('links.js').write_text('const guidePages = '+json.dumps([[p['name'],'guide/'+p['url']] for p in pages],ensure_ascii=False,indent=1)+';\n')
index=Path('index.html')
page=index.read_text()
a=page.index('id="source">')+len('id="source">')
index.write_text(page[:a]+'\n'+read('marketing.txt')+'\n'+page[page.index('</script>',a):])
print('Pages:',len(pages))
