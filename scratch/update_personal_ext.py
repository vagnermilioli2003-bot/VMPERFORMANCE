import os

files = [
    r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js',
    r'c:\Users\Vagner\Desktop\vmperformance\build\static\js\main.82e0a9ce.js'
]

old_path = '/personal-bg.png'
new_path = '/personal-bg.jpg'

for js_file in files:
    if os.path.exists(js_file):
        with open(js_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if old_path in content:
            new_content = content.replace(old_path, new_path)
            
            with open(js_file, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"{js_file} updated to use {new_path}.")
        else:
            print(f"Could not find {old_path} in {js_file}.")
