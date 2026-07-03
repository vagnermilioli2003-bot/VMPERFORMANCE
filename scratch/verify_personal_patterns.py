content = open(r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js', 'r', encoding='utf-8').read()

personal_card_pattern = 'image:jc,testid:"home-card-personal"'
personal_hero_pattern = 'function gh(){return(0,Nt.jsxs)("div",{className:"relative",children:[(0,Nt.jsxs)("section",{className:"relative min-h-[92vh] flex items-end overflow-hidden",children:[(0,Nt.jsxs)("div",{className:"absolute inset-0 z-0",children:[(0,Nt.jsx)("img",{src:Cc'

print(f'Personal card pattern found: {personal_card_pattern in content}')
print(f'Personal hero pattern found: {personal_hero_pattern in content}')
