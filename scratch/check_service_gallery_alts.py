with open('src/data/servicesData.ts', 'r', encoding='utf-8') as f:
    text = f.read()

import re
anatomy_alts = re.findall(r'detailImageAlt:\s*"([^"]+)"', text)
print("Anatomy detailImageAlts:", anatomy_alts)

gallery_alts = re.findall(r'gallery:\s*\[([\s\S]*?)\]\s*,', text)
for i, g in enumerate(gallery_alts):
    alts = re.findall(r'alt:\s*"([^"]+)"', g)
    print(f"Service #{i+1} gallery alts ({len(alts)}):", alts)
