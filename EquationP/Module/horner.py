#========================#
#   Module Horner        #
#   Version: 1.0         #
#   Date: 24-mai-2026    #
#   Auteur: Levi Pombo   #
#========================#

from valeur_absolue import ValeurAbsolue
class Horn:
    def __init__(self, coef:list, degre:int):
        self.coef = coef
        self.degre = degre

    def __DiviseurTermeIndependant__(self):
        resultat = list()
        dernier = len(self.coef)
        inde = self.coef[dernier-1]
        inde = ValeurAbsolue(inde)
        for i in range(1, inde+1):
            if inde % i == 0 and inde % -i == 0:
                    resultat.append(-i)
                    resultat.append(i)
                    resultat.sort()
        return resultat
    
    def __annulation__(self, annulateur:list):
        valeur = float()
        for i in range(len(annulateur)-1):
            for x in range(len(self.coef)-1, 1):
                equation = (self.coef[x] * (i**(self.degre)))
                self.degre -= 1
                valeur += equation
        return valeur 


levi = Horn(coef=[1, -1, -9], degre=2)
minz = levi.__DiviseurTermeIndependant__()
print(minz)
pombo = levi.__annulation__(minz)
print(pombo)