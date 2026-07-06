#========================#
#   Module Delta         #
#   Version: 1.0         #
#   Date: 24-mai-2026    #
#   Auteur: Levi Pombo   #
#========================#

class Del:
    def __init__(self, coef:list):
        self.coef = coef

    def __delta__(self):
        if len(self.coef) == 3:
            a = float(self.coef[0])
            b = float(self.coef[1])
            c = float(self.coef[2])
            return (b**2) - (4*a*c)
        else:
            return "Erreur de saisie"
        
    def __r2delta__(delta):
        return delta**(1/2)
    
    def __racine__(self, r2delta, delta):
        a = float(self.coef[0])
        b = float(self.coef[1])
        c = float(self.coef[2])
        if delta < 0:
            return complex(real= -b / (2*a), imag= +r2delta / (2*a)), complex(real= -b / (2*a), imag= -r2delta / (2*a))
        elif delta == 0:
            return -b / (2*a)
        elif delta > 0:  
            return (-b - r2delta )/(2*a), (-b + r2delta )/(2*a)
        
def Delta(coefficient:list):
    a = Del(coefficient)
    b = a.__delta__()
    c = Del.__r2delta__(b)
    return a.__racine__(c, b)