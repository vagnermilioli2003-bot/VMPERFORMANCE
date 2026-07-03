import re

file_path = r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Pattern for the kicker div in rd component
kicker_div = '(0,Nt.jsxs)("div",{className:"absolute top-6 left-6 flex items-center gap-2 rounded-full border border-white/15 bg-black/60 backdrop-blur px-3 py-1.5 text-[10px] sm:text-xs font-bold tracking-[0.18em] uppercase text-yellow-400",children:[(0,Nt.jsx)(Kc,{className:"w-3 h-3"})," ",r]})'

if kicker_div in content:
    print("Found kicker div, removing...")
    content = content.replace(kicker_div, 'null')
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Successfully removed kicker badges.")
else:
    print("Kicker div not found.")
    # Search for variations
    idx = content.find('className:"absolute top-6 left-6')
    if idx != -1:
        print("Found possible kicker div at index", idx)
        print("Context:", content[idx:idx+300])
