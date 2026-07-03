import re

file_path = r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# I'll find the exact substring to avoid regex escape issues
old_str = '{id:"ouro",name:"Ouro",frequency:"4x por semana",sessions:"16 aulas no m\\xeas",features:["Treinos supervisionados","16 aulas no m\\xeas","Avalia\\xe7\\xe3o f\\xedsica peri\\xf3dica"],highlight:!0,badge:"Recomendado"}'
new_str = '{id:"ouro",name:"Ouro",frequency:"4x por semana",sessions:"16 aulas no m\\xeas",features:["Treinos supervisionados","16 aulas no m\\xeas","Avalia\\xe7\\xe3o f\\xedsica peri\\xf3dica"],highlight:!1,badge:null}'

if old_str in content:
    new_content = content.replace(old_str, new_str)
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Successfully updated Plano Ouro")
else:
    # Try with literal characters if the escaped ones don't match
    old_str_alt = '{id:"ouro",name:"Ouro",frequency:"4x por semana",sessions:"16 aulas no mês",features:["Treinos supervisionados","16 aulas no mês","Avaliação física periódica"],highlight:!0,badge:"Recomendado"}'
    if old_str_alt in content:
        new_str_alt = '{id:"ouro",name:"Ouro",frequency:"4x por semana",sessions:"16 aulas no mês",features:["Treinos supervisionados","16 aulas no mês","Avaliação física periódica"],highlight:!1,badge:null}'
        new_content = content.replace(old_str_alt, new_str_alt)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print("Successfully updated Plano Ouro (alt)")
    else:
        print("String not found in file")
        # Let's print a slice of where it might be to debug
        idx = content.find('{id:"ouro"')
        if idx != -1:
            print("Found '{id:\"ouro\"' at index", idx)
            print("Context:", content[idx:idx+300])
