import os, re

filepath = r'c:\Users\Vagner\Desktop\VMPerformanceBuild\static\js\main.82e0a9ce.js'
with open(filepath, 'rb') as f:
    content = f.read()

# Search for the definition of $c
# It's likely an array of strings.
target = b'$c=['
index = content.find(target)
if index == -1:
    # Try with spaces
    target = b'$c = ['
    index = content.find(target)

if index != -1:
    print(f"Found $c at {index}")
    snippet = content[index:index+1000]
    print(f"Snippet: {snippet}")
else:
    # Search for the text content to find the array
    target = b'Presta\xe7\xe3o de servi\xe7os'
    index = content.find(target)
    if index != -1:
        print(f"Found text at {index}")
        snippet = content[index-100:index+1000]
        print(f"Snippet: {snippet}")
    else:
        print("Not found")
