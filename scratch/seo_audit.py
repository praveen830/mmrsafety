import os, glob, json
from html.parser import HTMLParser

class SEOParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ''
        self.in_title = False
        self.description = None
        self.canonical = None
        self.h1s = []
        self.in_h1 = False
        self.cur_h1 = ''
        self.schemas = []
        self.in_schema = False
        self.cur_schema = ''
        self.robots = None
        self.og_title = None
        self.og_desc = None
        self.og_image = None
        self.h2s = []
        self.in_h2 = False
        self.cur_h2 = ''
        self.images_without_alt = []
        self.images_total = 0

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        if tag == 'title':
            self.in_title = True
        elif tag == 'meta':
            name = attr_dict.get('name', '').lower()
            prop = attr_dict.get('property', '').lower()
            if name == 'description':
                self.description = attr_dict.get('content')
            elif name == 'robots':
                self.robots = attr_dict.get('content')
            elif prop == 'og:title':
                self.og_title = attr_dict.get('content')
            elif prop == 'og:description':
                self.og_desc = attr_dict.get('content')
            elif prop == 'og:image':
                self.og_image = attr_dict.get('content')
        elif tag == 'link' and attr_dict.get('rel') == 'canonical':
            self.canonical = attr_dict.get('href')
        elif tag == 'h1':
            self.in_h1 = True
            self.cur_h1 = ''
        elif tag == 'h2':
            self.in_h2 = True
            self.cur_h2 = ''
        elif tag == 'script' and attr_dict.get('type') == 'application/ld+json':
            self.in_schema = True
            self.cur_schema = ''
        elif tag == 'img':
            self.images_total += 1
            alt = attr_dict.get('alt')
            src = attr_dict.get('src', '')
            if alt is None or alt.strip() == '':
                self.images_without_alt.append(src)

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        elif tag == 'h1':
            self.in_h1 = False
            self.h1s.append(self.cur_h1.strip())
        elif tag == 'h2':
            self.in_h2 = False
            self.h2s.append(self.cur_h2.strip())
        elif tag == 'script' and self.in_schema:
            self.in_schema = False
            self.schemas.append(self.cur_schema.strip())

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        elif self.in_h1:
            self.cur_h1 += data
        elif self.in_h2:
            self.cur_h2 += data
        elif self.in_schema:
            self.cur_schema += data

html_files = sorted(glob.glob('dist/**/*.html', recursive=True))
print(f'Total HTML pages scanned: {len(html_files)}\n')

for html_file in html_files:
    with open(html_file, encoding='utf-8') as f:
        parser = SEOParser()
        parser.feed(f.read())
    
    rel_path = os.path.relpath(html_file, 'dist').replace('\\', '/')
    print(f'=== {rel_path} ===')
    print(f'  Title ({len(parser.title)} chars): {parser.title}')
    desc_str = parser.description if parser.description else ''
    print(f'  Desc ({len(desc_str)} chars): {desc_str}')
    print(f'  Canonical: {parser.canonical}')
    print(f'  Robots: {parser.robots}')
    print(f'  OG Image: {parser.og_image}')
    print(f'  H1s ({len(parser.h1s)}): {parser.h1s}')
    print(f'  H2 count: {len(parser.h2s)}')
    print(f'  Images Total: {parser.images_total}, Images without Alt: {len(parser.images_without_alt)}')
    if parser.images_without_alt:
        print(f'    Missing Alt on: {parser.images_without_alt[:3]}')
    print(f'  Schema JSON-LD ({len(parser.schemas)}):')
    for s in parser.schemas:
        try:
            sd = json.loads(s)
            stype = sd.get('@type', 'Unknown')
            sname = sd.get('name', '')
            print(f'    - @type: {stype} ({sname})')
        except Exception:
            print(f'    - [Raw string]: {s[:50]}...')
    print()

