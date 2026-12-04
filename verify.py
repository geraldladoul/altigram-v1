"""Contrôle hors ligne des routes publiques, des cibles et des métadonnées."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit,unquote
from xml.etree import ElementTree as ET
import collections,json,sys
class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.tags=collections.defaultdict(list);self.ids=set();self.links=[]
    def handle_starttag(self,tag,attributes):
        a=dict(attributes);self.tags[tag].append(a)
        if 'id' in a:
            assert a['id'] not in self.ids,a['id']
            self.ids.add(a['id'])
        if tag in ('img','script','source') and a.get('src'):self.links.append(a['src'])
        if tag=='a' or (tag=='link' and a.get('rel')!='canonical'):self.links.append(a['href'])
        if a.get('srcset'):self.links.extend(item.strip().split()[0] for item in a['srcset'].split(','))
def verify(root):
    pages={};refs=0; titles=set(); descriptions=set()
    for f in root.rglob('index.html'):
        url='/'+f.parent.relative_to(root).as_posix().strip('.')+'/';url=url.replace('//','/')
        content=f.read_text(encoding='utf-8'); doc=Document();doc.feed(content);pages[url]=doc
        assert 'altigrame' not in content.lower(),url
        assert len(doc.tags['h1'])==1 and content.partition('</head>')[0].count('<title>')==1,url
        import re
        title=re.search('<title>(.*?)</title>',content)[1];assert title not in titles; titles.add(title)
        meta=next(m['content'] for m in doc.tags['meta'] if m.get('name')=='description');assert meta not in descriptions;descriptions.add(meta)
        canonical=next(m['href'] for m in doc.tags['link'] if m.get('rel')=='canonical')
        assert canonical.startswith('https://') and urlsplit(canonical).path==url
        assert any(m.get('property')=='og:image' for m in doc.tags['meta'])
        for val in re.findall(r'<script type="application/ld\+json">(.*?)</script>',content):json.loads(val)
    for url,doc in pages.items():
        for dest in doc.links:
            target=urlsplit(urljoin('https://site.test'+url,dest))
            if target.hostname!='site.test':continue
            local=unquote(target.path); f=root/local.lstrip('/')
            assert local in pages or f.is_file(),(url,dest)
            if target.fragment:assert target.fragment in pages[local].ids,(url,dest)
            refs+=1
    assert len(ET.parse(root/'sitemap.xml').getroot())==len(pages)
    print(f'{len(pages)} routes · {refs} références et ancres résolues · métadonnées validées')
if __name__=='__main__':verify(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent/'dist')
