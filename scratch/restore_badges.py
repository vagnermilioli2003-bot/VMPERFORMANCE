import re

file_path = r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Restore Black plan badge
black_old = '{id:"black",name:"Black",frequency:"5x por semana",sessions:"20 aulas no m\\xeas",features:["Treinos supervisionados","20 aulas no m\\xeas","Avalia\\xe7\\xe3o f\\xedsica peri\\xf3dica"],highlight:!0,badge:null}'
black_new = '{id:"black",name:"Black",frequency:"5x por semana",sessions:"20 aulas no m\\xeas",features:["Treinos supervisionados","20 aulas no m\\xeas","Avalia\\xe7\\xe3o f\\xedsica peri\\xf3dica"],highlight:!0,badge:"M\\xe1ximo Resultado"}'

if black_old in content:
    print("Restoring Black badge...")
    content = content.replace(black_old, black_new)
else:
    print("Black plan old string not found")

# Restore Elite plan badge
# For Elite, I need to find where I put badge:null
# It was: {id:"elite",...,paymentLinks:{...},features:[...],badge:null}
# Let's find it by the features array which is unique
elite_features = 'features:["Treino Personalizado","Protocolo Alimentar","App MFIT","Suporte WhatsApp","Ajustes de treino semanal","Acompanhamento semanal","Suporte priorit\\xe1rio","V\\xeddeos Demonstrativos","Parcel\\xe1vel em at\\xe9 3x"],badge:null'
elite_features_restored = 'features:["Treino Personalizado","Protocolo Alimentar","App MFIT","Suporte WhatsApp","Ajustes de treino semanal","Acompanhamento semanal","Suporte priorit\\xe1rio","V\\xeddeos Demonstrativos","Parcel\\xe1vel em at\\xe9 3x"],badge:"Mais Popular"'

if elite_features in content:
    print("Restoring Elite badge...")
    content = content.replace(elite_features, elite_features_restored)
else:
    print("Elite features string not found")

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
