"""Generate offline reading pages and the map's ordered link index."""
from pathlib import Path
from html import escape as h
import json,re,os
os.chdir(Path(__file__).parent)
def read(file): return Path(file).read_text(encoding="utf-8").strip()
from urllib.parse import urlencode, urlsplit
repo='https://github.com/yoseabe/marketing-map'
pages=[]
sources={}
files={p.stem:p for p in Path('content').rglob('*.md')}
assert len(files)==len(list(Path('content').rglob('*.md'))),'Duplicate filenames'
visited=set()
def valid_url(url):
    assert url.startswith('https://') and urlsplit(url).hostname and not re.search(r'[\s<>"]',url),url

def load(slug,path):
    assert re.fullmatch('[a-z0-9-]+',slug) and slug not in visited,slug
    visited.add(slug)
    file=files[slug]
    parts=read(file).split('\n## ')
    title,intro,extra=parts[0].strip().split('\n\n')
    assert title.startswith('# ') and not any(x in title for x in (' | ',' / ','<','\n')),file
    sections={}
    for part in parts[1:]:
        key,body=part.split('\n',1)
        assert key in ('Real-world example','Sources','Question','Children') and key not in sections,file
        sections[key]=body.strip()
    keys=[]
    for i,line in enumerate(sections['Sources'].splitlines()):
        assert line.startswith('- '),file
        label,url=line[2:].split(' | ')
        valid_url(url)
        key=slug if not i else f'{slug}:{i}'
        sources[key]=(label,url)
        keys.append(key)
    n=dict(name=title[2:],url=slug+'.html',file=str(file),slug=slug,path=path,
           intro=intro,extra=extra,case=sections['Real-world example'],keys=keys,
           primary=sources[slug][1].partition('#')[0],prompt=sections.get('Question'))
    assert all(n[f].strip() for f in ('name','intro','extra','case')),file
    pages.append(n)
    children=sections.get('Children','').splitlines()
    assert all(x.startswith('- ') for x in children),file
    assert (bool(children) and not n['prompt']) if len(path)<3 else (not children and n['prompt']),file
    n['kids']=[load(x[2:],path+[n]) for x in children]
    return n

root=load('marketing',[])
assert visited==set(files),set(files)-visited
assert root['name']=='Marketing'
posters=json.loads(read('content/posters.json'))
art=json.loads(read('content/media.json'))
for key,items in art.items():
    assert key in files and items,key
    for kind,url,label in items:
        assert label and kind in ('image','video','youtube','source')
        if kind=='youtube':assert re.fullmatch('[a-zA-Z0-9_-]{11}',url)
        else:valid_url(url)
        if kind=='video':valid_url(posters[key])
tree='\n\n'.join(b['name']+'\n'+'\n'.join(t['name']+' | '+' / '.join(l['name'] for l in t['kids']) for t in b['kids']) for b in root['kids'])
Path('marketing.txt').write_text(tree+'\n')
def contribute(n):
    links=[]
    for kind,title in [('edit','Suggest an edit'),('example','Submit an example'),('media','Suggest media'),('error','Report an error'),('topic','Propose a subtopic')]:
        query=urlencode(dict(template=kind+'.md',title=title+' — '+n['name'],body='Page: https://yoseabe.github.io/marketing-map/guide/'+n['url']+'\n\n'+read('.github/ISSUE_TEMPLATE/'+kind+'.md').split('---')[-1].strip()))
        links.append(f'<a href="{repo}/issues/new?{h(query)}">{title} ↗</a>')
    return '<details><summary>Improve this page</summary><p>Send a public suggestion on GitHub for review.</p>'+''.join(links)+f'<a href="{repo}/edit/main/{n["file"]}">Edit Markdown ↗</a></details>'
for field in ('name','case','primary'):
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
        if kind=='source':
            cards.append(f'<figure><a href="{h(url)}" target="_blank" rel="noopener noreferrer">{label} ↗</a></figure>')
            continue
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
    featured=('marketing','test-creative-variations','state-a-falsifiable-hypothesis','co-marketing')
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
            if kind=='source':url=''
            thumb=f'<img loading="lazy" referrerpolicy="no-referrer" alt="" src="{h(url)}" onerror="this.remove()">' if url else ''
            rows.append(f'<a href="guide/{n["url"]}#media"><div>{thumb}<small>{"▶ Video" if isvideo else ("Source" if kind=="source" else "Image")}</small></div><b>{h(n["name"])}</b>{h(label)}</a>')
        if rows:blocks.append(f'<h2>{h(branch["name"]) if branch else "Featured examples"}</h2><div class="cards">{"".join(rows)}</div>')
    Path('examples.html').write_text(f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Visual examples — Marketing</title><link rel="stylesheet" href="guide.css">
<header><a class="home" href="index.html">← Back to map</a> The map of marketing</header>
<main class="library"><h1>Visual examples</h1><p>Explore {len(art)} examples by branch. Open any example to see the full explanation and sources.</p>
{''.join(blocks)}</main></html>""",encoding='utf-8')
media_index()
def level(n):
    if len(n['path'])<2:return 'Beginner'
    if n['slug'] in advanced or any(x['slug'] in advanced for x in n['path']):return 'Advanced'
    return 'Intermediate' if len(n['path'])==3 else 'Beginner'
advanced=set('experimentation attribution customer-economics measurement-design campaign-economics pricing-research data-collection marketing-technology'.split())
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
    anchor=f'<a href="../index.html#{n["slug"]}">Locate on map</a>' if depth else ''
    page=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — The map of marketing</title><link rel="stylesheet" href="../guide.css"></head>
<body><header><a href="../index.html" class="home">← Back to map</a><a class="browse" href="../examples.html">Visual examples</a><small>{i+1} / {len(pages)}</small></header>
<main><nav aria-label="Parent sections">{trail}</nav>
<div class="layout"><article>
<small>{['Field guide','Branch','Topic','Practice'][depth]}</small>
<h1>{title}</h1>
<div class="tools"><small>{level(n)}</small>{anchor}<button data-id="{n['slug']}">☆ Save</button></div><script src="../reading.js" defer></script>
<p class="intro">{h(n['intro'])}</p>
<p class="detail">{h(n['extra'])}</p>
<section><h2>Real-world example</h2><p>{h(n['case'])}</p></section>
{media(keys[0])}
{exercise}
<div class="refs"><small>Sources</small>{cite}</div>
</article><aside>{contribute(n)}<h2>{related}</h2><ol>{links}</ol></aside></div>
<p class="credit">AI-assisted guide · <a href="https://github.com/yoseabe/marketing-map/blob/main/CONTENT-LICENSE.md">CC BY 4.0 · Media excluded</a></p><footer>{prev}{nxt}</footer></main></body></html>'''
    (folder/n['url']).write_text(page,encoding='utf-8')
Path('links.js').write_text('const guidePages = '+json.dumps([[p['name'],'guide/'+p['url']] for p in pages],ensure_ascii=False,indent=1)+';\n')
Path('search.js').write_text('const searchData = '+json.dumps([[p['slug'],' '.join([p['intro'],p['extra'],p['case'],sources[p['slug']][0]]),level(p),[r[0] for r in art.get(p['slug'],[])]] for p in pages],ensure_ascii=False)+';\n')
for old in folder.glob('*.html'):
    if old.stem not in visited:old.unlink()
index=Path('index.html')
page=index.read_text()
a=page.index('id="source">')+len('id="source">')
index.write_text(page[:a]+'\n'+read('marketing.txt')+'\n'+page[page.index('</script>',a):])
print('Pages:',len(pages))
