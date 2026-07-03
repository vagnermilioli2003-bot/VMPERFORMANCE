import re

with open(r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Look for common image patterns
images = re.findall(r'["\']([^"\']+\.(?:png|jpg|jpeg|webp|svg))["\']', content)

# Also look for URLs
urls = re.findall(r'["\'](https?://[^"\']+)["\']', content)

print("--- IMAGES ---")
for img in set(images):
    print(img)

print("\n--- URLs ---")
for url in set(urls):
    print(url)
