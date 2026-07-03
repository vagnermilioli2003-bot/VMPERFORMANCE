import os

files = [
    r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js',
    r'c:\Users\Vagner\Desktop\vmperformance\build\static\js\main.82e0a9ce.js'
]

# Instagram link classes
old_classes = 'className:"inline-flex items-center gap-2 text-xs font-medium text-neutral-400 hover:text-yellow-400 transition-colors"'
new_classes = 'className:"inline-flex items-center gap-2 text-sm font-bold text-yellow-400 hover:text-white transition-colors"'

for js_file in files:
    if os.path.exists(js_file):
        with open(js_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if old_classes in content:
            new_content = content.replace(old_classes, new_classes)
            with open(js_file, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"{js_file} updated successfully.")
        else:
            # Fuzzy match for the specific data-testid
            import re
            pattern = r'("data-testid":"home-instagram-cta",className:")[^"]*(")'
            match = re.search(pattern, content)
            if match:
                # Replace classes within the match
                # This is tricky because the classes are in the capture groups
                # Actually, I'll just find the className property for this specific data-testid
                print(f"Found home-instagram-cta in {js_file}, attempting regex replacement.")
                full_pattern = r'(,"data-testid":"home-instagram-cta",className:")[^"]*(")'
                replacement = r'\1inline-flex items-center gap-2 text-sm font-bold text-yellow-400 hover:text-white transition-colors\2'
                new_content = re.sub(full_pattern, replacement, content)
                with open(js_file, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"{js_file} updated successfully via regex.")
            else:
                print(f"Could not find home-instagram-cta pattern in {js_file}.")
