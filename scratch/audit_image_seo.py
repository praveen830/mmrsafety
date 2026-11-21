import os
from html.parser import HTMLParser
from collections import defaultdict
import re

class ImgTagParser(HTMLParser):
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
                'alt': attr_dict.get('alt', None),
                'width': attr_dict.get('width', None),
                'height': attr_dict.get('height', None),
                'loading': attr_dict.get('loading', None),
                'title': attr_dict.get('title', None),
            })

dist_images = []
for root, dirs, files in os.walk('dist'):
    for f in files:
        if f.endswith('.html'):
            path = os.path.join(root, f)
            with open(path, 'r', encoding='utf-8') as fp:
                content = fp.read()
            p = ImgTagParser(os.path.relpath(path, 'dist'))
            p.feed(content)
            dist_images.extend(p.images)

print(f"Total img tags in dist HTML files: {len(dist_images)}")

# Check missing alts
missing_alts = [img for img in dist_images if img['alt'] is None or img['alt'].strip() == '']
print(f"Images with missing/empty alt: {len(missing_alts)}")
for m in missing_alts[:10]:
    print(f"  [{m['file']}] src={m['src']}")

# Check missing width or height
missing_dims = [img for img in dist_images if not img['width'] or not img['height']]
print(f"\nImages missing width or height: {len(missing_dims)}")
for m in missing_dims[:10]:
    print(f"  [{m['file']}] src={m['src']} (w={m['width']}, h={m['height']})")

# Check duplicate alts across unique images
alt_counts = defaultdict(set)
for img in dist_images:
    alt = (img['alt'] or '').strip()
    if alt:
        alt_counts[alt].add(img['src'])

duplicates = {alt: srcs for alt, srcs in alt_counts.items() if len(srcs) > 1}
print(f"\nDuplicate ALTs used for multiple distinct image sources: {len(duplicates)}")
for alt, srcs in list(duplicates.items())[:10]:
    print(f"  ALT: \"{alt}\" -> used on {len(srcs)} sources: {list(srcs)[:3]}")

# Check hero images loading="lazy"
print("\nChecking hero images loading attributes:")
for img in dist_images:
    if 'hero' in img['src'].lower() or 'hero' in img['file'].lower() or img['file'] == 'index.html' and ('desktop/' in img['src'] or 'hero' in img['src']):
        print(f"  [{img['file']}] src={img['src']} loading={img['loading']} alt=\"{img['alt']}\"")
