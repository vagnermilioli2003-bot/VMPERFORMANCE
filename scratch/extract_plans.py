import re

with open(r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js', 'r', encoding='utf-8') as f:
    content = f.read()
    
plans = re.findall(r'\{id:\"[^\"]+\",name:\"[^\"]+\"[^}]+\}', content)
for plan in plans:
    print(plan)
