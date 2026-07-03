import os

files = [
    r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js',
    r'c:\Users\Vagner\Desktop\vmperformance\build\static\js\main.82e0a9ce.js'
]

# The string in the minified JS uses unicode escapes for special characters
# "Transformação com método científico"
old_text = 'subtitle:"Transforma\\xe7\\xe3o com m\\xe9todo cient\\xedfico, app MFIT no celular e suporte direto comigo pelo WhatsApp."'
new_text = 'subtitle:"Transformação com método comprovado, acesso ao treino via aplicativo (MFTIT) e suporte direto comigo pelo whatsapp"'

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
            # Try searching without the escapes in case my escape sequence is wrong
            # Actually, I'll just search for a unique part of it
            search_part = 'app MFIT no celular e suporte direto comigo pelo WhatsApp.'
            if search_part in content:
                print(f"Found part of the string in {js_file}, attempting fuzzy replacement.")
                # We need to find the whole subtitle property
                import re
                pattern = r'subtitle:"[^"]*app MFIT no celular e suporte direto comigo pelo WhatsApp\."'
                match = re.search(pattern, content)
                if match:
                    new_content = content.replace(match.group(0), new_text)
                    with open(js_file, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    print(f"{js_file} updated successfully via fuzzy match.")
                else:
                    print(f"Could not find exact subtitle pattern in {js_file}.")
            else:
                print(f"Could not find the text in {js_file}.")
