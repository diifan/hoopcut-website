#!/usr/bin/env python3
"""Keep owner-approved Studio pages indexable and included in the main sitemap."""
from pathlib import Path
from html.parser import HTMLParser
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://hoopcut.ai'
NS = '{http://www.sitemaps.org/schemas/sitemap/0.9}'

class Metadata(HTMLParser):
    def __init__(self, source):
        super().__init__(); self.canonicals = []; self.robots = []; self.feed(source)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'link' and a.get('rel') == 'canonical': self.canonicals.append(a.get('href'))
        if tag == 'meta' and a.get('name', '').lower() in ('robots', 'googlebot'): self.robots.append(a.get('content', ''))

def build(root=ROOT):
    files = sorted((root / 'studio').glob('*.html'))
    if not files: raise ValueError('Studio pages missing')
    urls = []
    for file in files:
        url = BASE + '/studio' + ('' if file.stem == 'index' else '/' + file.stem)
        source = file.read_text()
        def normalize(match):
            tag = match.group(0)
            if re.search(r'\bname=["\'](?:robots|googlebot)["\']', tag, re.I):
                return re.sub(r'\bcontent=["\'][^"\']*["\']', 'content="index,follow"', tag, flags=re.I)
            return tag
        source = re.sub(r'<meta\b[^>]*>', normalize, source, flags=re.I)
        meta = Metadata(source)
        if meta.canonicals != [url]: raise ValueError('Canonical mismatch: ' + str(file))
        if not meta.robots: source = source.replace('</head>', '<meta name="robots" content="index,follow"></head>')
        if any('noindex' in value.lower() or 'nofollow' in value.lower() for value in Metadata(source).robots):
            raise ValueError('Indexing directive not cleared: ' + str(file))
        file.write_text(source); urls.append(url)
    tree = ET.parse(root / 'sitemap.xml'); xml = tree.getroot()
    for node in list(xml):
        url = node.findtext(NS + 'loc', '')
        if url == BASE + '/studio' or url.startswith(BASE + '/studio/'): xml.remove(node)
    for url in urls: ET.SubElement(ET.SubElement(xml, NS + 'url'), NS + 'loc').text = url
    ET.register_namespace('', NS[1:-1]); tree.write(root / 'sitemap.xml', encoding='utf-8', xml_declaration=True)
    return urls

if __name__ == '__main__': print('Studio indexable sitemap URLs:', len(build()))
