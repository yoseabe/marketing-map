"""Verify the published graph and optionally check external destinations."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json,sys

external=set()
class Links(HTMLParser):
    def handle_starttag(self,tag,attrs):
        for attr,url in attrs:
            if attr not in ('href','src','poster'):continue
            u=urlsplit(url)
            if u.scheme:
                assert u.scheme=='https' and u.hostname,(page,url)
                if u.hostname!='github.com':external.add(url.split('#')[0])
            elif u.path:
                assert (page.parent/u.path).is_file(),(page,url)

pages=list(Path('guide').glob('*.html'))
for page in pages+[Path('index.html'),Path('examples.html')]:
    text=page.read_text()
    Links().feed(text)
    if page in pages:
        assert text.count('/issues/new?')==5 and '/edit/main/content/' in text,page
        assert text.count('<h2>Real-world example</h2>')==1,page
articles={p.stem for p in Path('content').rglob('*.md')}
assert articles=={p.stem for p in pages}
for slug in json.loads(Path('content/media.json').read_text()):
    assert f'guide/{slug}.html#media' in Path('examples.html').read_text()
    assert 'id="media"' in Path('guide',slug+'.html').read_text()
print(f'{len(pages)} articles and all local links checked')
if '--external' in sys.argv:
    from concurrent.futures import ThreadPoolExecutor
    from urllib.request import urlopen,Request
    from urllib.error import HTTPError
    def check(url):
        try:
            with urlopen(Request(url,method='HEAD'),timeout=10):pass
        except HTTPError as e:
            if e.code in (404,410):
                try:
                    with urlopen(Request(url,headers={'User-Agent':'MarketingMap-LinkCheck/1.0 (+https://github.com/yoseabe/marketing-map)'}),timeout=12):return
                except HTTPError as retry:
                    if retry.code in (404,410):return f'{retry.code} {url}'
                except OSError:pass
            print('Unconfirmed',e.code,url)
        except OSError as e:print('Unconfirmed',url,e)
    with ThreadPoolExecutor(5) as pool:
        missing=list(filter(None,pool.map(check,sorted(external))))
    if missing:sys.exit('\n'.join(missing))
