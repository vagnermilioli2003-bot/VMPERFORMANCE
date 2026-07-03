import re

with open(r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js', 'r', encoding='utf-8') as f:
    content = f.read()
    
# Find the list containing Essencial
idx = content.find('{id:"essencial"')
if idx != -1:
    end_idx = content.find(']', idx)
    print(content[idx:end_idx+1])
