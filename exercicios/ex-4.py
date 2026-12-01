import math

areaAserPintada = float(input("Qual o tamanho da area a ser pintada em Metros quadrados 'M²'?"))
tintaNecessária = areaAserPintada / 3
quantLitrosBaldeTinta = 18
BaldeDeTintaNecessarios = round(tintaNecessária / quantLitrosBaldeTinta,2)
precoTotal = BaldeDeTintaNecessarios * 80

if BaldeDeTintaNecessarios <= 1:
    precoTotal = 80.00 
    print("você vai precisar de", math.ceil(BaldeDeTintaNecessarios), "Balde de tinta")

else:
    
    print("você vai precisar de", math.ceil(BaldeDeTintaNecessarios), "Baldes de tinta")

print("Preço total de:", precoTotal, "Reais")