import re

file_path = r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Elite plan
idx = content.find('{id:"elite"')
if idx != -1:
    end_idx = content.find('}', idx)
    print("Elite plan:", content[idx:end_idx+1])

# Black plan
idx = content.find('{id:"black"')
if idx != -1:
    end_idx = content.find('}', idx)
    print("Black plan:", content[idx:end_idx+1])
