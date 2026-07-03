import os

files = [
    r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js',
    r'c:\Users\Vagner\Desktop\vmperformance\build\static\js\main.82e0a9ce.js'
]

# 1. Update Consulting Page Hero Text
hero_old = 'children:"Transforma\\xe7\\xe3o de onde voc\\xea estiver. M\\xe9todo cient\\xedfico, suporte direto comigo e resultado garantido \\u2014 com app MFIT no seu bolso."'
hero_new = 'children:"Transformação com método comprovado, acesso ao treino via aplicativo (MFIT) e suporte direto comigo pelo whatsapp."'

# 2. Fix Home Page Card Text (add period)
card_old = 'subtitle:"Transformação com método comprovado, acesso ao treino via aplicativo (MFIT) e suporte direto comigo pelo whatsapp"'
card_new = 'subtitle:"Transformação com método comprovado, acesso ao treino via aplicativo (MFIT) e suporte direto comigo pelo whatsapp."'

for js_file in files:
    if os.path.exists(js_file):
        with open(js_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        changed = False
        if hero_old in content:
            content = content.replace(hero_old, hero_new)
            changed = True
        
        if card_old in content:
            content = content.replace(card_old, card_new)
            changed = True
            
        if changed:
            with open(js_file, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"{js_file} updated successfully.")
        else:
            # Check if hero text is already updated or has slightly different escapes
            if 'MFIT no seu bolso.' in content:
                 print(f"Found hero part in {js_file}, attempting fuzzy match.")
                 import re
                 pattern = r'children:"Transforma\\xe7\\xe3o de onde voc\\xea estiver\.[^"]*MFIT no seu bolso\."'
                 match = re.search(pattern, content)
                 if match:
                     content = content.replace(match.group(0), hero_new)
                     with open(js_file, 'w', encoding='utf-8') as f:
                        f.write(content)
                     print(f"{js_file} hero updated via fuzzy match.")
                 else:
                     print(f"Could not find hero pattern in {js_file}.")
            else:
                print(f"Could not find patterns in {js_file}.")
