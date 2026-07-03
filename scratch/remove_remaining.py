import re

file_path = r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove the CREF badge on the photo
photo_badge = '(0,Nt.jsx)("div",{className:"absolute bottom-4 left-4 rounded-full bg-black/70 backdrop-blur border border-white/10 text-white text-[10px] sm:text-xs font-bold uppercase tracking-widest px-3 py-1.5",children:mc})'
if photo_badge in content:
    print("Removing photo badge...")
    content = content.replace(photo_badge, 'null')

# 2. Remove plan badges: "Mais Popular" and "Máximo Resultado"
# Elite plan
elite_badge_old = 'badge:"Mais Popular"'
elite_badge_new = 'badge:null'
if elite_badge_old in content:
    print("Removing Elite badge...")
    content = content.replace(elite_badge_old, elite_badge_new)

# Black plan
black_badge_old = 'badge:"M\\xe1ximo Resultado"'
black_badge_new = 'badge:null'
if black_badge_old in content:
    print("Removing Black badge...")
    content = content.replace(black_badge_old, black_badge_new)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
