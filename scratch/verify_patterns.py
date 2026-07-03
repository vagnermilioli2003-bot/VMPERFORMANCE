content = open(r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js', 'r', encoding='utf-8').read()

home_card_pattern = 'image:Cc,testid:"home-card-online"'
online_hero_pattern = 'function Mh(){return(0,Nt.jsxs)("div",{className:"relative",children:[(0,Nt.jsxs)("section",{className:"relative min-h-[92vh] flex items-end overflow-hidden",children:[(0,Nt.jsxs)("div",{className:"absolute inset-0 z-0",children:[(0,Nt.jsx)("img",{src:jc'

print(f'Home card pattern found: {home_card_pattern in content}')
print(f'Online hero pattern found: {online_hero_pattern in content}')
