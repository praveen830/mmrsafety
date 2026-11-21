with open('src/data/servicesData.ts', 'r', encoding='utf-8') as f:
    content = f.read()

replacements = {
    # Main service image alts
    'imageAlt:\n      "Modern luxury high-rise apartment balcony fitted with vertical stainless steel invisible grill safety cables overlooking city skyline",\n    altText:\n      "Modern luxury high-rise apartment balcony fitted with vertical stainless steel invisible grill safety cables overlooking city skyline",':
    'imageAlt:\n      "Invisible grill installation for apartment balconies in Bangalore with 316 stainless steel cables",\n    altText:\n      "Invisible grill installation in Bangalore for high-rise apartment balconies and open windows",',

    'imageAlt:\n      "Residential balcony fall protection safety net installation overlooking green city view",\n    altText:\n      "Residential balcony fall protection safety net installation overlooking green city view",':
    'imageAlt:\n      "Balcony safety net installation in Bangalore by MMR Safety for child and pet fall protection",\n    altText:\n      "Balcony safety nets in Bangalore with durable UV-treated polymer mesh and perimeter anchors",',

    'imageAlt:\n      "Apartment balcony protected by translucent pigeon safety net with birds deterred on exterior ledge",\n    altText:\n      "Apartment balcony protected by translucent pigeon safety net with birds deterred on exterior ledge",':
    'imageAlt:\n      "Pigeon protection net installation in Bangalore keeping apartment balconies bird-free and hygienic",\n    altText:\n      "Translucent pigeon safety nets installed on apartment balcony and utility duct in Bangalore",',

    'imageAlt:\n      "Professional outdoor cricket practice turf enclosure with heavy-duty safety sports netting",\n    altText:\n      "Professional outdoor cricket practice turf enclosure with heavy-duty safety sports netting",':
    'imageAlt:\n      "Outdoor cricket practice turf enclosure with heavy-duty sports safety nets in Bangalore",\n    altText:\n      "High-impact sports nets and cricket practice batting cage installation in Bangalore",',

    'imageAlt:\n      "Ceiling-mounted stainless steel pulley cloth drying hanger installed in a modern apartment balcony",\n    altText:\n      "Ceiling-mounted stainless steel pulley cloth drying hanger installed in a modern apartment balcony",':
    'imageAlt:\n      "Ceiling-mounted stainless steel pulley cloth drying hanger installation for Bangalore balconies",\n    altText:\n      "Ceiling cloth drying hanger system with smooth individual pulleys for Bangalore apartments",',

    'imageAlt:\n      "Close-up of stainless steel anti-perch bird spikes installed on building parapet wall ledge",\n    altText:\n      "Close-up of stainless steel anti-perch bird spikes installed on building parapet wall ledge",':
    'imageAlt:\n      "Stainless steel anti-perch bird spikes installed along apartment parapet wall ledge in Bangalore",\n    altText:\n      "Humane stainless steel bird spikes mounted on window sills and AC ledges in Bangalore",',

    # Subservices image alts
    'imageAlt: "Balcony Invisible Grills Installation Bengaluru",': 'imageAlt: "Balcony invisible grill installation in Bangalore for modern high-rise apartments by MMR Safety",',
    'imageAlt: "Terrace Invisible Grills Installation Bengaluru",': 'imageAlt: "Terrace invisible grill installation for open rooftop balconies in Bangalore",',
    'imageAlt: "Apartment Invisible Grills Bengaluru",': 'imageAlt: "Gated community apartment invisible grill installation in Bangalore compliant with society bylaws",',
    'imageAlt: "Window Invisible Grills Installation Bengaluru",': 'imageAlt: "Window invisible grill installation for sliding and casement windows in Bangalore",',
    'imageAlt: "Staircase Invisible Grills Installation Bengaluru Duplex",': 'imageAlt: "Duplex staircase invisible grill installation for open void protection in Bangalore",',

    'imageAlt: "Balcony Safety Nets Installation Bengaluru",': 'imageAlt: "Balcony safety net installation in Bangalore by MMR Safety for child and pet protection",',
    'imageAlt: "Children Safety Nets Installation Bengaluru",': 'imageAlt: "Child safety net installation for apartment balconies in Bangalore with heavy-duty mesh",',
    'imageAlt: "Construction Safety Nets Scaffolding Bengaluru",': 'imageAlt: "Construction safety net installation for building scaffolding and debris containment in Bangalore",',
    'imageAlt: "Window Safety Nets Installation Bengaluru",': 'imageAlt: "Window safety net installation for open sliding windows in Bangalore high-rise apartments",',
    'imageAlt: "Staircase Safety Nets Installation Bengaluru",': 'imageAlt: "Staircase safety net installation along central stairwell voids in Bangalore duplex homes",',
    'imageAlt: "Terrace Safety Nets Installation Bengaluru",': 'imageAlt: "Terrace safety net installation along rooftop parapet walls in Bangalore",',
    'imageAlt: "Swimming Pool Safety Nets Bengaluru",': 'imageAlt: "Swimming pool safety net cover installation for child drowning prevention in Bangalore",',

    'imageAlt: "Balcony Pigeon Safety Nets Installation Bengaluru",': 'imageAlt: "Pigeon safety net installation for apartment balconies in Bangalore keeping areas clean and bird-free",',
    'imageAlt: "Window Pigeon Safety Nets Installation Bengaluru",': 'imageAlt: "Window pigeon protection net installation in Bangalore without blocking airflow",',
    'imageAlt: "Duct Area Pigeon Nets Installation Bengaluru",': 'imageAlt: "Duct area and plumbing shaft pigeon safety net installation in Bangalore apartments",',
    'imageAlt: "Apartment Pigeon Safety Nets Installation Bengaluru",': 'imageAlt: "Apartment complex pigeon protection netting installed across utility balconies in Bangalore",',

    'imageAlt: "Sports Ground Enclosure Netting Bengaluru",': 'imageAlt: "Sports ground enclosure netting installation for turf facilities and stadiums in Bangalore",',
    'imageAlt: "School Sports Ground Netting Bengaluru",': 'imageAlt: "School sports ground safety net installation for football and cricket grounds in Bangalore",',
    'imageAlt: "Football Goal Nets Installation Bengaluru",': 'imageAlt: "Durable football goal post net and boundary netting installation in Bangalore",',
    'imageAlt: "Cricket Practice Nets Installation Bengaluru",': 'imageAlt: "Cricket practice nets installation for batting cages and rooftop turfs in Bangalore",',

    'imageAlt: "Ceiling-Mounted Cloth Hangers Installation Bengaluru",': 'imageAlt: "Ceiling-mounted stainless steel cloth drying hanger installation in Bangalore balconies",',
    'imageAlt: "Pulley Cloth Hangers Installation Bengaluru",': 'imageAlt: "Pulley operated cloth drying hanger system installed in Bangalore apartment balcony",',
    'imageAlt: "Wall-Mounted Retractable Cloth Hangers Bengaluru",': 'imageAlt: "Wall-mounted foldable stainless steel cloth drying rack in Bangalore",',
    'imageAlt: "Automatic Motorized Cloth Hangers Bengaluru",': 'imageAlt: "Remote-controlled motorized ceiling cloth drying hanger in Bangalore",',

    'imageAlt: "Stainless steel bird spikes on building parapet",': 'imageAlt: "Stainless steel anti-perch bird spikes installed on building parapet wall ledge in Bangalore",',
    'imageAlt: "Transparent polycarbonate bird spikes installation",': 'imageAlt: "Polycarbonate base bird spike strips installed on window sills and AC ledges in Bangalore",',
}

missing = []
for k in replacements:
    if k not in content:
        missing.append(k)

print(f"Total replacements to make: {len(replacements)}")
print(f"Missing targets: {len(missing)}")
if missing:
    for m in missing:
        print("  Missing:", repr(m[:60]))
else:
    for k, v in replacements.items():
        content = content.replace(k, v)
    with open('src/data/servicesData.ts', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Successfully updated src/data/servicesData.ts!")
