import os

files = [
    r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js',
    r'c:\Users\Vagner\Desktop\vmperformance\build\static\js\main.82e0a9ce.js'
]

# Old text with unicode escapes
old_text = 'children:"Dois m\\xe9todos, um s\\xf3 objetivo: te levar \\xe0 sua melhor vers\\xe3o com ci\\xeancia, estrat\\xe9gia e acompanhamento real."'
new_text = 'children:"Dois métodos, um único objetivo: levar você à sua melhor versão."'

for js_file in files:
    if os.path.exists(js_file):
        with open(js_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if old_text in content:
            new_content = content.replace(old_text, new_text)
            with open(js_file, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"{js_file} updated successfully.")
        else:
            # Fuzzy match
            import re
            pattern = r'children:"Dois m\\xe9todos, um s\\xf3 objetivo: te levar [^"]*"'
            match = re.search(pattern, content)
            if match:
                new_content = content.replace(match.group(0), new_text)
                with open(js_file, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"{js_file} updated successfully via fuzzy match.")
            else:
                print(f"Could not find exact text or pattern in {js_file}.")
