with open('src/data/servicesData.ts', 'r', encoding='utf-8') as f:
    text = f.read()

import re
subservices = re.findall(r'id:\s*"([^"]+)",\s*title:\s*"([^"]+)"[\s\S]*?imageAlt:\s*"([^"]+)"', text)
print(f'Total subservices found: {len(subservices)}')
for s in subservices:
    print(f'  {s[0]} ({s[1]}): "{s[2]}"')

service_alts = re.findall(r'slug:\s*"([^"]+)"[\s\S]*?imageAlt:\s*"([^"]+)"[\s\S]*?altText:\s*"([^"]+)"', text)
print(f'\nTotal service main image alts: {len(service_alts)}')
for sa in service_alts:
    print(f'  {sa[0]}:')
    print(f'    imageAlt: "{sa[1]}"')
    print(f'    altText:  "{sa[2]}"')
