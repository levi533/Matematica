#========================#
#   Module Determinant   #
#   Version: 1.0         #
#   Date: 06-Juin-2026   #
#   Auteur: Levi Pombo   #
#========================#
# from Erreurs import ErreurMatrice

class Base:
    def __init__(self, matrice:list):
        self.matrice = matrice

    def __tailleDeMatrice__(self):
        element = int()
        tailleTotal = len(self.matrice)
        element = len(self.matrice[0])
        return f"{tailleTotal}X{element}"
    
    def __determinant__(self):
        try:
            if len(self.matrice) == 1:
                for i in range(len(self.matrice)):
                    if len(self.matrice[i]) == 1:
                        determinant = (self.matrice[i])[i]
                    return determinant

            if len(self.matrice) == 2:
                for i in range(len(self.matrice)):
                    if len(self.matrice[i]) == 2:
                        m1 = self.matrice[0]
                        m2 = self.matrice[1]
                        a = m1[0]
                        b = m1[1]
                        c = m2[0]
                        d = m2[1]
                return (a*d) - (b*c)

            elif len(self.matrice) == 3:
                for i in range(len(self.matrice)):
                    if len(self.matrice[i]) == 3:
                        m1 = self.matrice[0]
                        m2 = self.matrice[1]
                        m3 = self.matrice[2]
                        a = m1[0]
                        b = m1[1]
                        c = m1[2]
                        d = m2[0]
                        e = m2[1]
                        f = m2[2]
                        g = m3[0]
                        h = m3[1]
                        i = m3[2]
                return a*(f*h - e*i) - b*(d*i - g*f) + c*(d*h - e*g)
        except:
            return "Matrice Erreur"


# levi = Base([[1, 2], [2, 3]])
# pom = levi.__tailleDeMatrice__()
# print(pom)
# lele = levi.__determinant__()
# print(lele)