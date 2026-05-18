

with open ('names.txt', 'w') as f:
    f.write('''Slim Shady

Bibi Blocksberg
Thomas; Dean
Potter; Harry
 Weasley  ; Ginny
Draco Malfoy

Rubeous Hagrid ''')

with open ('names.txt', 'r') as file:
    namelist = file.readlines()

with open('formatted.txt', 'w') as fmtted:
    for item in namelist:
        if item == '\n':
            continue
        if item.find(';') == -1:
            first_last = item[:-1].split(' ')
            first, last = first_last[0].strip(), first_last[1].strip()
        else: 
            last_first = item[:-1].split(';')
            last, first = last_first[0].strip(), last_first[1].strip()
        fmtted.write(f'{last}, {first}\n')
          







