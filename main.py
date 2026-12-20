#sistema predictivo academico
def calcular_promedio(notas):
    return sum(notas)/len(notas)

notas=[75,80,65,90,77]
obj=calcular_promedio(notas)
print("promedio academico:",obj)