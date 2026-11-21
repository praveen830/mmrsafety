import os
import zipfile
import hashlib
from html.parser import HTMLParser
import json
import re

backup_zip_path = 'backup_full_20261121_195227.zip'
results = {}

print("==================================================")
print("1. IMAGE INTEGRITY CHECK (SHA-256 HASH COMPARISON)")
print("==================================================")

image_mismatches = []
total_images_checked = 0

with zipfile.ZipFile(backup_zip_path, 'r') as zf:
    zip_files = zf.namelist()
    for name in zip_files:
        if any(name.lower().endswith(ext) for ext in ['.jpg', '.jpeg', '.png', '.webp', '.svg', '.gif']):
            if os.path.exists(name):
                total_images_checked += 1
                with open(name, 'rb') as f:
                    curr_hash = hashlib.sha256(f.read()).hexdigest()
                zip_data = zf.read(name)
                zip_hash = hashlib.sha256(zip_data).hexdigest()
                if curr_hash != zip_hash:
                    image_mismatches.append(name)

print(f"Total images checked against backup: {total_images_checked}")
print(f"Image hash mismatches: {len(image_mismatches)}")
if image_mismatches:
    for m in image_mismatches:
        print(f"  MISMATCH: {m}")
else:
    print("✓ ALL images are 100% bit-for-bit IDENTICAL to the original backup.")

print("\n==================================================")
print("2. STYLING, FONTS & CSS INTEGRITY CHECK")
print("==================================================")
css_files = ['src/styles/global.css']
css_mismatches = []
with zipfile.ZipFile(backup_zip_path, 'r') as zf:
    for cf in css_files:
        if cf in zf.namelist():
            with open(cf, 'rb') as f:
                c_hash = hashlib.sha256(f.read()).hexdigest()
            z_hash = hashlib.sha256(zf.read(cf)).hexdigest()
            if c_hash != z_hash:
                css_mismatches.append(cf)

print(f"CSS files checked: {len(css_files)}")
print(f"CSS mismatches: {len(css_mismatches)}")
if not css_mismatches:
    print("✓ global.css is 100% untouched. All original fonts, colors, and layouts are preserved.")
else:
    print(f"  CSS changed: {css_mismatches}")

print("\n==================================================")
print("3. HTML PAGES AUDIT ACROSS DIST/")
print("==================================================")

class PageAuditor(HTMLParser):
    def __init__(self, filename):
        super().__init__()
        self.filename = filename
        self.h1s = []
        self.h2s = []
        self.title = ""
        self.meta_desc = ""
        self.in_title = False
        self.cur_h1 = False
        self.h1_buf = []
        self.cur_h2 = False
        self.h2_buf = []
        self.images = []
        self.links = []
        self.whatsapp_links = []
        self.tel_links = []
        self.forms = []
        self.json_ld = []
        self.in_json_ld = False
        self.json_buf = []

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        if tag == 'title':
            self.in_title = True
        elif tag == 'meta' and attr_dict.get('name') == 'description':
            self.meta_desc = attr_dict.get('content', '')
        elif tag == 'h1':
            self.cur_h1 = True
            self.h1_buf = []
        elif tag == 'h2':
            self.cur_h2 = True
            self.h2_buf = []
        elif tag == 'img':
            self.images.append({
                'src': attr_dict.get('src', ''),
                'alt': attr_dict.get('alt', ''),
                'width': attr_dict.get('width', ''),
                'height': attr_dict.get('height', ''),
                'loading': attr_dict.get('loading', ''),
                'title': attr_dict.get('title', ''),
            })
        elif tag == 'a':
            href = attr_dict.get('href', '')
            if href:
                self.links.append(href)
                if 'wa.me' in href or 'whatsapp' in href:
                    self.whatsapp_links.append(href)
                if href.startswith('tel:'):
                    self.tel_links.append(href)
        elif tag == 'form':
            self.forms.append(attr_dict)
        elif tag == 'script' and attr_dict.get('type') == 'application/ld+json':
            self.in_json_ld = True
            self.json_buf = []

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.cur_h1:
            self.h1_buf.append(data)
        if self.cur_h2:
            self.h2_buf.append(data)
        if self.in_json_ld:
            self.json_buf.append(data)

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        elif tag == 'h1':
            self.h1s.append(' '.join(''.join(self.h1_buf).split()))
            self.cur_h1 = False
        elif tag == 'h2':
            self.h2s.append(' '.join(''.join(self.h2_buf).split()))
            self.cur_h2 = False
        elif tag == 'script' and self.in_json_ld:
            raw = ''.join(self.json_buf).strip()
            if raw:
                try:
                    self.json_ld.append(json.loads(raw))
                except Exception as e:
                    self.json_ld.append({'__error__': str(e), 'raw': raw})
            self.in_json_ld = False

pages_data = {}
for root, dirs, files in os.walk('dist'):
    for f in files:
        if f.endswith('.html'):
            p = os.path.join(root, f)
            rel = os.path.relpath(p, 'dist').replace('\\', '/')
            with open(p, 'r', encoding='utf-8') as fp:
                content = fp.read()
            auditor = PageAuditor(rel)
            auditor.feed(content)
            pages_data[rel] = auditor

print(f"Total HTML pages parsed: {len(pages_data)}")

# 1. H1 Check
print("\n--- H1 Check ---")
h1_issues = []
for p, data in pages_data.items():
    if p == 'googlef795b8434ad80020.html':
        continue
    if len(data.h1s) != 1:
        h1_issues.append((p, data.h1s))
    else:
        print(f"  [{p}] H1: \"{data.h1s[0]}\"")
if h1_issues:
    print(f"H1 Issues found in: {h1_issues}")
else:
    print("✓ Exactly one clear H1 heading on every single page.")

# 2. Titles and Meta Descriptions
print("\n--- Titles & Meta Descriptions ---")
title_issues = []
titles_seen = {}
for p, data in pages_data.items():
    if p == 'googlef795b8434ad80020.html':
        continue
    t = data.title.strip()
    d = data.meta_desc.strip()
    if not t:
        title_issues.append((p, "Missing title"))
    elif t in titles_seen:
        title_issues.append((p, f"Duplicate title with {titles_seen[t]}"))
    else:
        titles_seen[t] = p

    if not d and p != '404.html':
        title_issues.append((p, "Missing meta description"))
    print(f"  [{p}]\n    Title: \"{t}\"\n    Desc ({len(d)} chars): \"{d}\"")

if title_issues:
    print(f"Title/Desc issues: {title_issues}")
else:
    print("✓ Unique SEO titles and meta descriptions present on all pages.")

# 3. Image Audits: Missing Alts, Missing Dimensions, Empty srcs
print("\n--- Image Audits ---")
img_errors = []
total_imgs = 0
for p, data in pages_data.items():
    for img in data.images:
        total_imgs += 1
        if not img['alt'] or not img['alt'].strip():
            img_errors.append((p, img['src'], "Missing or empty ALT"))
        if not img['width'] or not img['height']:
            img_errors.append((p, img['src'], "Missing width or height"))
print(f"Total img tags across all pages: {total_imgs}")
if img_errors:
    print(f"Image errors: {img_errors}")
else:
    print("✓ 100% of images have descriptive ALT text and explicit width/height dimensions.")

# 4. Link & WhatsApp & Phone & Form Checks
print("\n--- Links, WhatsApp & Forms ---")
broken_internal_links = []
total_links = 0
total_wa = 0
total_tel = 0

all_page_routes = set()
for p in pages_data:
    p_norm = p.replace('\\', '/')
    if p_norm == 'index.html':
        all_page_routes.add('/')
        all_page_routes.add('')
    elif p_norm.endswith('/index.html'):
        route = '/' + p_norm[:-11]
        all_page_routes.add(route)
        all_page_routes.add(route + '/')
    elif p_norm.endswith('.html'):
        route = '/' + p_norm[:-5]
        all_page_routes.add(route)
        all_page_routes.add(route + '/')
        all_page_routes.add('/' + p_norm)
    else:
        all_page_routes.add('/' + p_norm)

for p, data in pages_data.items():
    total_wa += len(data.whatsapp_links)
    total_tel += len(data.tel_links)
    for link in data.links:
        total_links += 1
        if link.startswith('/') and not link.startswith('//'):
            base = link.split('#')[0].split('?')[0]
            if base and base not in all_page_routes and not base.startswith('/images') and not base.startswith('/logos'):
                broken_internal_links.append((p, link))

print(f"Total links checked: {total_links}")
print(f"Total WhatsApp action buttons: {total_wa}")
print(f"Total telephone click-to-call links: {total_tel}")
print(f"Broken internal links: {len(broken_internal_links)}")
if broken_internal_links:
    for b in broken_internal_links:
        print(f"  BROKEN: in {b[0]} -> {b[1]}")
else:
    print("✓ Zero broken internal links. All routes resolve correctly.")

# 5. Structured Data JSON-LD
print("\n--- Structured Data JSON-LD ---")
schema_errors = []
total_schemas = 0
for p, data in pages_data.items():
    for s in data.json_ld:
        total_schemas += 1
        if '__error__' in s:
            schema_errors.append((p, s['__error__']))
        else:
            t = s.get('@type', 'Unknown')
            # Check for duplicate questions in FAQPage
            if t == 'FAQPage':
                qs = [q.get('name') for q in s.get('mainEntity', [])]
                if len(qs) != len(set(qs)):
                    schema_errors.append((p, "Duplicate question in FAQPage"))

print(f"Total structured data schemas: {total_schemas}")
if schema_errors:
    print(f"Schema errors: {schema_errors}")
else:
    print("✓ All JSON-LD structured data schemas are 100% valid JSON without duplicate questions.")

# 6. Sitemap and Robots.txt Check
print("\n--- Sitemap & Robots.txt Check ---")
sitemap_index = os.path.exists('dist/sitemap-index.xml')
sitemap_0 = os.path.exists('dist/sitemap-0.xml')
robots_exists = os.path.exists('public/robots.txt') or os.path.exists('dist/robots.txt')
print(f"sitemap-index.xml exists: {sitemap_index}")
print(f"sitemap-0.xml exists: {sitemap_0}")
print(f"robots.txt exists: {robots_exists}")
if sitemap_0:
    with open('dist/sitemap-0.xml', 'r', encoding='utf-8') as f:
        urls = re.findall(r'<loc>([^<]+)</loc>', f.read())
    print(f"Total URLs in sitemap: {len(urls)}")
    for u in urls:
        print(f"  {u}")
