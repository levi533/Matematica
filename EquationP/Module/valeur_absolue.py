#========================#
#   Module Delta         #
#   Version: 1.0         #
#   Date: 24-mai-2026    #
#   Auteur: Levi Pombo   #
#========================#
nombre = "0123456789."
def ValeurAbsolue(x:float):
    sortie = str(x)
    m = str()
    for i in range(len(sortie)):
        for j in range(len(nombre)):
            if sortie[i] == nombre[j]:
                m += nombre[j]
    return float(m)