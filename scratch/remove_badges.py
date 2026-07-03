import re

file_path = r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Hero Badge
hero_badge = '(0,Nt.jsxs)("span",{className:"inline-flex items-center gap-2 rounded-full border border-yellow-400/30 bg-yellow-400/5 px-3 py-1 text-[10px] sm:text-xs font-bold tracking-[0.2em] uppercase text-yellow-400",children:[(0,Nt.jsx)(Jc,{className:"w-3 h-3"})," ",hc," \\xb7 ",mc]})'

# 2. Generic Section Badge (used in a ternary)
# t?(0,Nt.jsxs)("span",{className:"inline-flex items-center gap-2 rounded-full border border-yellow-400/30 bg-yellow-400/5 px-3 py-1 text-[10px] sm:text-xs font-bold tracking-[0.2em] uppercase text-yellow-400",children:[(0,Nt.jsx)("span",{className:"w-1.5 h-1.5 rounded-full bg-yellow-400"}),t]}):null
# We'll replace the whole ternary with null
generic_badge_ternary = 't?(0,Nt.jsxs)("span",{className:"inline-flex items-center gap-2 rounded-full border border-yellow-400/30 bg-yellow-400/5 px-3 py-1 text-[10px] sm:text-xs font-bold tracking-[0.2em] uppercase text-yellow-400",children:[(0,Nt.jsx)("span",{className:"w-1.5 h-1.5 rounded-full bg-yellow-400"}),t]}):null'

# 3. Hardcoded badges with text
# We'll search for the common prefix and then the text
hardcoded_prefix = '(0,Nt.jsx)("span",{className:"inline-flex items-center gap-2 rounded-full border border-yellow-400/30 bg-yellow-400/5 px-3 py-1 text-[10px] sm:text-xs font-bold tracking-[0.22em] uppercase text-yellow-400",children:'
# Note: some have tracking-[0.22em] instead of [0.2em]

def remove_pattern(c, p):
    if p in c:
        print(f"Found and removing: {p[:50]}...")
        return c.replace(p, 'null')
    return c

content = remove_pattern(content, hero_badge)
content = remove_pattern(content, generic_badge_ternary)

# Also check for variants of hardcoded ones
# Presencial \xb7 Foz do Igua\xe7u
presencial_badge = '(0,Nt.jsx)("span",{className:"inline-flex items-center gap-2 rounded-full border border-yellow-400/30 bg-yellow-400/5 px-3 py-1 text-[10px] sm:text-xs font-bold tracking-[0.22em] uppercase text-yellow-400",children:"Presencial \\xb7 Foz do Igua\\xe7u"})'
content = remove_pattern(content, presencial_badge)

# Online \xb7 Do seu jeito \xb7 No seu tempo
online_badge = '(0,Nt.jsx)("span",{className:"inline-flex items-center gap-2 rounded-full border border-yellow-400/30 bg-yellow-400/5 px-3 py-1 text-[10px] sm:text-xs font-bold tracking-[0.22em] uppercase text-yellow-400",children:"Online \\xb7 Do seu jeito \\xb7 No seu tempo"})'
content = remove_pattern(content, online_badge)

# Avalia\xe7\xf5es do Google
google_badge = '(0,Nt.jsx)("span",{className:"inline-flex items-center gap-2 rounded-full border border-yellow-400/30 bg-yellow-400/5 px-3 py-1 text-[10px] sm:text-xs font-bold tracking-[0.2em] uppercase text-yellow-400",children:"Avalia\\xe7\\xf5es do Google"})'
content = remove_pattern(content, google_badge)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
