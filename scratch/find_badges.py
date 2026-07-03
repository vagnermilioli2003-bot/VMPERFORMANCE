import re

with open(r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Pattern 1: hc," \u2022 ",mc
pattern1 = 'hc," \\u2022 ",mc'
# Pattern 2: hc," \xb7 ",mc
pattern2 = 'hc," \\xb7 ",mc'

for p in [pattern1, pattern2]:
    idx = content.find(p)
    while idx != -1:
        print(f"Match for {p} at {idx}:")
        print(content[idx-500:idx+500])
        print("-" * 20)
        idx = content.find(p, idx + 1)
