import os

files = [
    r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js',
    r'c:\Users\Vagner\Desktop\vmperformance\build\static\js\main.82e0a9ce.js'
]

personal_card_old = 'image:jc,testid:"home-card-personal"'
personal_card_new = 'image:"/personal-bg.png",testid:"home-card-personal"'

personal_hero_old = 'function gh(){return(0,Nt.jsxs)("div",{className:"relative",children:[(0,Nt.jsxs)("section",{className:"relative min-h-[92vh] flex items-end overflow-hidden",children:[(0,Nt.jsxs)("div",{className:"absolute inset-0 z-0",children:[(0,Nt.jsx)("img",{src:Cc'
personal_hero_new = 'function gh(){return(0,Nt.jsxs)("div",{className:"relative",children:[(0,Nt.jsxs)("section",{className:"relative min-h-[92vh] flex items-end overflow-hidden",children:[(0,Nt.jsxs)("div",{className:"absolute inset-0 z-0",children:[(0,Nt.jsx)("img",{src:"/personal-bg.png"'

for js_file in files:
    if os.path.exists(js_file):
        with open(js_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if personal_card_old in content and personal_hero_old in content:
            new_content = content.replace(personal_card_old, personal_card_new)
            new_content = new_content.replace(personal_hero_old, personal_hero_new)
            
            with open(js_file, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"{js_file} updated successfully.")
        else:
            print(f"Could not find patterns in {js_file}.")
    else:
        print(f"File {js_file} does not exist.")
