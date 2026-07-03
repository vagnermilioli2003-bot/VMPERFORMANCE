import os

files = [
    r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js',
    r'c:\Users\Vagner\Desktop\vmperformance\build\static\js\main.82e0a9ce.js'
]

# Silvia Roberta's comment text
# Muscle: \ud83d\udcaa\ud83c\udffb
# Clap: \ud83d\udc4f
# Violin: \ud83c\udfbb
old_comment = 'text:"\\ud83d\\udcaa\\ud83c\\udffb\\ud83d\\udc4f\\ud83c\\udfbb"'
new_comment = 'text:"\\ud83d\\udcaa\\ud83c\\udffb\\ud83d\\udc4f"'

for js_file in files:
    if os.path.exists(js_file):
        with open(js_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if old_comment in content:
            new_content = content.replace(old_comment, new_comment)
            with open(js_file, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"{js_file} updated successfully.")
        else:
            # Try searching for the literal characters if the file is interpreted as UTF-8
            # The violin emoji is 🎻
            if 'Silvia Roberta' in content:
                print(f"Found Silvia Roberta in {js_file}, attempting regex replacement.")
                import re
                # Match the text property specifically for Silvia
                pattern = r'({name:"Silvia Roberta",rating:5,text:")[^"]*(\\ud83c\\udfbb|🎻)([^"]*")'
                match = re.search(pattern, content)
                if match:
                    # Remove the violin emoji from the text
                    # We can just replace the whole text if we know what it should be
                    # But let's be safe and just remove the specific emoji
                    text_content = content[match.start():match.end()]
                    new_text_content = text_content.replace('\\ud83c\\udfbb', '').replace('🎻', '')
                    content = content.replace(text_content, new_text_content)
                    with open(js_file, 'w', encoding='utf-8') as f:
                        f.write(content)
                    print(f"{js_file} updated successfully via regex.")
                else:
                    print(f"Could not find violin emoji in Silvia's comment in {js_file}.")
            else:
                 print(f"Could not find Silvia Roberta in {js_file}.")
