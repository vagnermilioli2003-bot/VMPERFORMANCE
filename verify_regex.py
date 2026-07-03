import os, re

filepath = r'c:\Users\Vagner\Desktop\VMPerformanceBuild\static\js\main.82e0a9ce.js'
with open(filepath, 'rb') as f:
    content = f.read()

target = b'replace(/([A-Z\\xc3\\xc7 ]{3,})/g'
index = content.find(target)
if index != -1:
    print(f"Found updated regex at {index}")
    print(f"Snippet: {content[index-20:index+100]}")
else:
    print("Not found")
