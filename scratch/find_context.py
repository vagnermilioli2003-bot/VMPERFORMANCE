with open(r'c:\Users\Vagner\Desktop\vmperformance\static\js\main.82e0a9ce.js', 'r', encoding='utf-8') as f:
    content = f.read()
    idx = content.find('Recomendado')
    if idx != -1:
        print(content[max(0, idx-500):idx+500])
    else:
        print("Not found")
