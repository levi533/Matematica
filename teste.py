def Determinant(matrice:list):
    if len(matrice) == 1:
        for i in range(len(matrice)):
            if len(matrice[i]) == 1:
                determinant = (matrice[i])[i]
            return determinant
    if len(matrice) == 2:
        for i in range(len(matrice)):
            if len(matrice[i]) == 2:
                m1 = matrice[0]
                m2 = matrice[1]
                a = m1[0]
                b = m1[1]
                c = m2[0]
                d = m2[1]
                determinant = (a*d) - (b*c)
        return determinant

    elif len(matrice) == 3:
        """Écrit avec la méthodde de SARRUS"""
        for i in range(len(matrice)):
            if len(matrice[i]) == 3:
                m1 = matrice[0]
                m2 = matrice[1]
                m3 = matrice[2]
                a = m1[0]
                b = m1[1]
                c = m1[2]
                d = m2[0]
                e = m2[1]
                f = m2[2]
                g = m3[0]
                h = m3[1]
                i = m3[2]
                determinant = a*(f*h - e*i) - b*(d*i - g*f) + c*(d*h - e*g)
        return determinant

    elif len(matrice) == 4:
        """Écrit avec la méthodde de Cofacteur"""
        for i in range(len(matrice)):
            if len(matrice[i]) == 4:
                m1 = matrice[0]
                m2 = matrice[1]
                m3 = matrice[2]
                m4 = matrice[3]
                a = m1[0]
                b = m1[1]
                c = m1[2]
                d = m1[3]
                e = m2[0]
                f = m2[1]
                g = m2[2]
                h = m2[3]
                i = m3[0]
                j = m3[1]
                k = m3[2]
                l = m3[3]
                m = m4[0]
                n = m4[1]
                o = m4[2]
                p = m4[3]
                a1 = Determinant([[f, g, h], [j, k, l], [n, o, p]])
                a2 = Determinant([[e, g, h], [i, k, l], [m, o, p]])
                a3 = Determinant([[e, f, h], [i, j, l], [m, n, p]])
                a4 = Determinant([[e, f, g], [i, j, k], [m, n, o]])
                
                return (a*a1) + (b*a2) + (c*a3) + (d*a4)
levi = Determinant(
    [[1, 2, 3, 1], 
     [0, -1, 2, 3], 
     [1, 2, -3, 1], 
     [2, -1, 0, 3]])
print(levi)