import os

js_file = r'c:\Users\Vagner\Desktop\vmperformance\build\static\js\main.82e0a9ce.js'
with open(js_file, 'r', encoding='utf-8') as f:
    content = f.read()

# Home card consulting background
home_card_old = 'image:Cc,testid:"home-card-online"'
home_card_new = 'image:"/consultoria-bg.jpg",testid:"home-card-online"'

# Online page hero background
online_hero_old = 'function Mh(){return(0,Nt.jsxs)("div",{className:"relative",children:[(0,Nt.jsxs)("section",{className:"relative min-h-[92vh] flex items-end overflow-hidden",children:[(0,Nt.jsxs)("div",{className:"absolute inset-0 z-0",children:[(0,Nt.jsx)("img",{src:jc'
online_hero_new = 'function Mh(){return(0,Nt.jsxs)("div",{className:"relative",children:[(0,Nt.jsxs)("section",{className:"relative min-h-[92vh] flex items-end overflow-hidden",children:[(0,Nt.jsxs)("div",{className:"absolute inset-0 z-0",children:[(0,Nt.jsx)("img",{src:"/consultoria-bg.jpg"'

if home_card_old in content and online_hero_old in content:
    new_content = content.replace(home_card_old, home_card_new)
    new_content = new_content.replace(online_hero_old, online_hero_new)
    
    with open(js_file, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("JS file updated successfully.")
else:
    print("Could not find patterns in JS file.")
