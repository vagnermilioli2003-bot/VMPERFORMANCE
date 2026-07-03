import os, re

filepath = r'c:\Users\Vagner\Desktop\VMPerformanceBuild\static\js\main.82e0a9ce.js'
with open(filepath, 'rb') as f:
    content = f.read()

# Search for the section title
target = b'Regras claras'
index = content.find(target)
if index != -1:
    print(f"Found at {index}")
    snippet = content[index-100:index+1500]
    print(f"Snippet: {snippet}")
else:
    print("Not found")
