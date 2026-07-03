import os

filepath = r'c:\Users\Vagner\Desktop\VMPerformanceBuild\static\js\main.82e0a9ce.js'
with open(filepath, 'rb') as f:
    content = f.read()

target = b'/([A-Z ]{5,})/g'
count = 0
index = content.find(target)
while index != -1:
    count += 1
    print(f"Occurrence {count} at {index}")
    print(f"Context: {content[index-50:index+100]}")
    index = content.find(target, index + 1)

print(f"Total: {count}")
