from html.parser import HTMLParser
import json
import re

with open('dist/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Check JSON-LD schemas
schemas = re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', html)
print(f"Total JSON-LD script blocks in index.html: {len(schemas)}")

faq_schemas = []
for s in schemas:
    try:
        data = json.loads(s.strip())
        if data.get('@type') == 'FAQPage':
            faq_schemas.append(data)
    except Exception as e:
        print("JSON parse error:", e)

print(f"FAQPage schemas found: {len(faq_schemas)}")
if faq_schemas:
    faq = faq_schemas[0]
    questions = faq.get('mainEntity', [])
    print(f"Questions in FAQ schema ({len(questions)}):")
    for i, q in enumerate(questions, 1):
        print(f"  {i}. {q.get('name')}")
        ans = q.get('acceptedAnswer', {}).get('text', '')
        print(f"     Answer: {ans[:70]}...")

# Check visible questions in HTML
visible_questions = [
    "What are balcony safety nets?",
    "Are safety nets suitable for high-rise apartments?",
    "What are invisible grills?",
    "Are invisible grills suitable for children and pets?",
    "How long does safety net installation take?",
    "How do pigeon safety nets protect balconies?",
    "Which safety net is suitable for apartment balconies?",
    "How can customers request a free quotation?",
    "What areas does MMR Safety serve?"
]

print("\nVerifying visible questions in HTML:")
for vq in visible_questions:
    present = vq in html
    print(f"  - '{vq}': {'FOUND' if present else 'MISSING'}")

# Check H2 headings in index.html
class H2Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h2s = []
        self.cur = False
        self.buf = []
    def handle_starttag(self, tag, attrs):
        if tag == 'h2':
            self.cur = True
            self.buf = []
    def handle_data(self, data):
        if self.cur:
            self.buf.append(data)
    def handle_endtag(self, tag):
        if tag == 'h2' and self.cur:
            self.h2s.append(' '.join(''.join(self.buf).split()))
            self.cur = False

h2p = H2Parser()
h2p.feed(html)
print(f"\nAll H2 Headings in dist/index.html ({len(h2p.h2s)}):")
for i, h2 in enumerate(h2p.h2s, 1):
    print(f"  {i}. {h2}")
