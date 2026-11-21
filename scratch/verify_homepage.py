from html.parser import HTMLParser
import re

with open('dist/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

class TagExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.current_tag = None
        self.current_text = []
        self.images = []

    def handle_starttag(self, tag, attrs):
        if tag in ['h1', 'h2', 'h3']:
            self.current_tag = tag
            self.current_text = []
        elif tag == 'img':
            attr_dict = dict(attrs)
            self.images.append({
                'src': attr_dict.get('src', ''),
                'alt': attr_dict.get('alt', '')
            })

    def handle_data(self, data):
        if self.current_tag:
            self.current_text.append(data)

    def handle_endtag(self, tag):
        if tag == self.current_tag:
            text = ' '.join(''.join(self.current_text).split())
            self.tags.append((tag, text))
            self.current_tag = None
            self.current_text = []

parser = TagExtractor()
parser.feed(html)

print("=== H1 HEADING ===")
for tag, text in parser.tags:
    if tag == 'h1':
        print(f"H1: {text}")

print("\n=== H2 HEADINGS ===")
for i, (tag, text) in enumerate([(t, x) for t, x in parser.tags if t == 'h2'], 1):
    print(f"H2 #{i}: {text}")

print("\n=== H3 HEADINGS (Sample) ===")
for i, (tag, text) in enumerate([(t, x) for t, x in parser.tags if t == 'h3'][:10], 1):
    print(f"H3 #{i}: {text}")

keywords = [
    'Safety Nets in Bangalore',
    'Invisible Grills in Bangalore',
    'Balcony Safety Nets in Bangalore',
    'Pigeon Safety Nets in Bangalore',
    'Child Safety Nets in Bangalore'
]

print("\n=== PRIMARY KEYWORD COUNTS ===")
for kw in keywords:
    matches = len(re.findall(re.escape(kw), html, re.IGNORECASE))
    print(f"- {kw}: {matches} matches")

intro = "MMR Safety provides professional safety solutions in Bangalore, including balcony safety nets, invisible grills, pigeon safety nets, child safety nets and customized protection systems. We focus on quality materials, reliable installation and customer satisfaction."
print(f"\nExact Introduction Present: {intro in html}")

total_imgs = len(parser.images)
missing_alts = [img for img in parser.images if not img['alt'].strip()]
print(f"\nTotal Images: {total_imgs}")
print(f"Images Missing Alt: {len(missing_alts)}")

