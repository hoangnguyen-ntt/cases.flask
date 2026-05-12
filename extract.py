import os
import shutil
from bs4 import BeautifulSoup
import re

proto_dir = 'd:/Training/shrimp/python_web/proto'
templates_dir = 'd:/Training/shrimp/python_web/templates'
static_img_dir = 'd:/Training/shrimp/python_web/static/images'

os.makedirs(templates_dir, exist_ok=True)
os.makedirs(static_img_dir, exist_ok=True)

# Copy logo
shutil.copy(os.path.join(proto_dir, 'logo.svg'), os.path.join(static_img_dir, 'logo.svg'))

with open(os.path.join(proto_dir, 'index.html'), 'r', encoding='utf-8') as f:
    index_soup = BeautifulSoup(f.read(), 'html.parser')

# Extract head
head = index_soup.head
for style in head.find_all('style'):
    style.decompose()

# Add CSS link
new_link = index_soup.new_tag('link', rel='stylesheet', href="{{ url_for('static', filename='css/style.css') }}")
head.append(new_link)

# Extract header and footer
header = index_soup.find('header')
footer = index_soup.find('footer')

# Construct base.html
base_html = f"""<!DOCTYPE html>
<html lang="en">
{str(head).replace('%7B%7B', '{{').replace('%7D%7D', '}}')}
<body class="bg-background-light dark:bg-background-dark text-text-light dark:text-text-dark font-sans antialiased transition-colors duration-300">
{str(header)}
<main>
{{% block content %}}{{% endblock %}}
</main>
{str(footer)}
</body>
</html>
"""

# replace base64 logos
base_html = re.sub(r'src="data:image/svg\+xml;base64,[^"]+"', 'src="{{ url_for(\'static\', filename=\'images/logo.svg\') }}"', base_html)
# fix potential url escaping
base_html = base_html.replace('%7B%7B', '{{').replace('%7D%7D', '}}')

with open(os.path.join(templates_dir, 'base.html'), 'w', encoding='utf-8') as f:
    f.write(base_html)

# Process all pages
for filename in ['index.html', 'about.html', 'products.html', 'infrastructure.html', 'certifications.html']:
    with open(os.path.join(proto_dir, filename), 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
        
        # Get content between header and footer
        body = soup.body
        content_elements = []
        for child in body.children:
            if child.name == 'header' or child.name == 'footer' or child.name == 'script':
                continue
            if child.name is not None or str(child).strip():
                content_elements.append(str(child))
                
        content = "".join(content_elements)
        
        # Replace images
        content = re.sub(r'src="data:image/svg\+xml;base64,[^"]+"', 'src="{{ url_for(\'static\', filename=\'images/logo.svg\') }}"', content)
        
        # Replace unsplash placeholders with our images
        if 'index.html' in filename or 'hero' in content.lower():
            content = re.sub(r'src="https://images\.unsplash\.com/photo-1544605436-[^"]+"', 'src="{{ url_for(\'static\', filename=\'images/hero.png\') }}"', content)
            
        content = re.sub(r'src="https://images\.unsplash\.com/[^"]*tiger[^"]*"', 'src="{{ url_for(\'static\', filename=\'images/black_tiger.png\') }}"', content, flags=re.IGNORECASE)
        content = re.sub(r'src="https://images\.unsplash\.com/[^"]*shrimp[^"]*"', 'src="{{ url_for(\'static\', filename=\'images/vannamei.png\') }}"', content, flags=re.IGNORECASE)
        content = re.sub(r'src="https://images\.unsplash\.com/[^"]*factory[^"]*"', 'src="{{ url_for(\'static\', filename=\'images/factory.png\') }}"', content, flags=re.IGNORECASE)
        
        # Replace remaining generic unsplash images just to be safe
        content = re.sub(r'src="https://images\.unsplash\.com/[^"]+"', 'src="{{ url_for(\'static\', filename=\'images/hero.png\') }}"', content)
        
        # fix url escaping
        content = content.replace('%7B%7B', '{{').replace('%7D%7D', '}}')
        
        # Write template
        template_content = f"{{% extends 'base.html' %}}\n{{% block content %}}\n{content}\n{{% endblock %}}"
        
        with open(os.path.join(templates_dir, filename), 'w', encoding='utf-8') as f:
            f.write(template_content)

print("Template extraction complete.")
