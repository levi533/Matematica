#========================#
#   Module Facto         #
#   Version: 1.0         #
#   Date: 26-mai-2026    #
#   Auteur: Levi Pombo   #
#========================#

def Facto(x:int):
    compte = 1
    for i in range(1, x+1):
        compte *= i 
    return compte