import os
from html.parser import HTMLParser

class DetailedImgParser(HTMLParser):
    def __init__(self, filename):
        super().__init__()
        self.filename = filename
        self.images = []

    def handle_starttag(self, tag, attrs):
        if tag == 'img':
            attr_dict = dict(attrs)
            self.images.append({
                'file': self.filename,
                'src': attr_dict.get('src', ''),
                'alt': attr_dict.get('alt', ''),
                'loading': attr_dict.get('loading', ''),
                'width': attr_dict.get('width', ''),
                'height': attr_dict.get('height', ''),
                'title': attr_dict.get('title', ''),
                'fetchpriority': attr_dict.get('fetchpriority', ''),
            })

for root, dirs, files in os.walk('dist/services'):
    for f in files:
        if f.endswith('.html'):
            path = os.path.join(root, f)
            with open(path, 'r', encoding='utf-8') as fp:
                content = fp.read()
            p = DetailedImgParser(os.path.relpath(path, 'dist'))
            p.feed(content)
            print(f"\n=== {p.filename} ({len(p.images)} images) ===")
            for img in p.images:
                print(f"  src: {img['src']}")
                print(f"    alt: {img['alt']}")
                print(f"    loading: {img['loading']} | dims: {img['width']}x{img['height']}")
