# for i in "reicck":
#     print(i)

#pregunte al usuario su nombre y muestre sus letras
print("¿Cuál es tu nombre?")    
name=input()
vocales=0
conso=0
for i in name:
    print(i)   
    if i in "aeiouAEIOU":
        vocales=vocales+1
    elif i==" ":
        pass
    else:
        conso=conso+1
print(f"La cantidad de vocales es: {vocales}")
print(f"La cantidad de consonantes es: {conso}")