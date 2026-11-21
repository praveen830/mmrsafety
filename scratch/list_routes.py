import os

for root, dirs, files in os.walk('src/pages'):
    for file in files:
        if file.endswith('.astro'):
            print(os.path.join(root, file))
