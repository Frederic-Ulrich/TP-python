import matplotlib.pyplot as plt 
import numpy as np
x=[0,1,2,3,4,5,6,7,8,9,10]
y=[2+xi*3 for xi in x]
plt.plot(x,y)
plt.xlabel('x')
plt.ylabel('y')
plt.grid('True')
plt.title('Courbes de la fonction f(X)=3x+2')
x=np.linspace(-5,5,100)
y1=[xi**2 for xi in x]
y2=[xi**3 for xi in x]
plt.plot(x,x,label='x')
plt.plot(x,y1,label='x^2')
plt.plot(x,y2,label='x^3')
plt.legend()
plt.show()


notes=[12,14,15,13,16,18,14,15,17,16]
plt.hist(notes,bins=5,color='red',edgecolor='yellow')
plt.title('Repartion des notes ')
plt.xlabel('Notes')
plt.ylabel('Mois')

plt.show()


distance=[2, 5, 7, 3, 10, 4]
duree = [5, 12, 15, 7, 22, 9]
plt.scatter(distance,duree,marker='*')
plt.xlabel('distances')
plt.ylabel('durees')
plt.show()


jours=[1,2,3,4,5,6,7]
hauteurs=[3,4.5,6,7,9,10,12]
plt.plot(jours,hauteurs,color='green',marker='+')
plt.show()
 
 
x=[1,2,3,4,5,6,7]
y=[xi**3+xi**2 for xi in x]
plt.plot(x,y,color='red')
plt.show()


import numpy as np


# EXERCICE 1 
print("--- EXERCICE 1 ---")

tab = np.arange(0, 21, 2)
print("Tableau :", tab)

somme = np.sum(tab)
moyenne = np.mean(tab)
ecart_type = np.std(tab)
variance = np.var(tab)

print("Somme :", somme)
print("Moyenne :", moyenne)
print("Écart-type :", ecart_type)
print("Variance :", variance)
print()


# ==========================================
# EXERCICE 2 : Carré d'un tableau
# ==========================================
print("--- EXERCICE 2 ---")
def carre_tableau(tab_entree):
    return tab_entree ** 2

# Test de la fonction
tableau_test = np.array([1, 2, 3, 4, 5])
resultat_carre = carre_tableau(tableau_test)
print("Tableau original :", tableau_test)
print("Tableau au carré :", resultat_carre)
print()



#EXERCICE 3 
print("--- EXERCICE 3 ---")
# Matrice 4x4 de nombres décimaux aléatoires (entre 0 et 1)
matrice_4x4 = np.random.rand(4, 4)
print("Matrice 4x4 :\n", matrice_4x4)

# Somme de chaque ligne (axe 1)
somme_lignes = np.sum(matrice_4x4, axis=1)

moyenne_colonnes = np.mean(matrice_4x4, axis=0)

print("Somme de chaque ligne :", somme_lignes)
print("Moyenne de chaque colonne :", moyenne_colonnes)
print()



# EXERCICE 4 : Produit scalaire
print("--- EXERCICE 4 ---")
def produit_scalaire(u, v):
    return np.dot(u, v)

# Test de la fonction
u = np.array([1, 2, 3])
v = np.array([-1, 0, 1])
resultat_scalaire = produit_scalaire(u, v)

print("Vecteur u :", u)
print("Vecteur v :", v)
print("Produit scalaire u . v :", resultat_scalaire)
print()


# EXERCICE 5 : Matrice identité et inverse

print("--- EXERCICE 5 ---")
# Matrice identité 5x5
I = np.eye(5)
# Matrice aléatoire 5x5
A = np.random.rand(5, 5)
# Somme des deux matrices
somme_matrice = I + A

print("Matrice (I + A) :\n", somme_matrice)

# Calcul de l'inverse (avec gestion d'erreur si elle n'existe pas)
try:
    inverse_matrice = np.linalg.inv(somme_matrice)
    print("Inverse de la matrice :\n", inverse_matrice)
except np.linalg.LinAlgError:
    print("La matrice n'est pas inversible.")
print()



# EXERCICE 6 : Tri de lignes d'une matrice

print("--- EXERCICE 6 ---")
# Matrice 3x3 d'entiers aléatoires de 0 à 9 compris
matrice_3x3 = np.random.randint(0, 10, size=(3, 3))
print("Matrice originale :\n", matrice_3x3)

# Tri des valeurs sur chaque ligne (axe 1)
matrice_triee = np.sort(matrice_3x3, axis=1)
print("Matrice avec lignes triées :\n", matrice_triee)
print()

# EXERCICE 7 : 

print("--- EXERCICE 7 ---")
def filtre_positifs(A):
    
    masque = A > 0
    return A[masque]

# Test de la fonction
matrice_test = np.array([
    [-1,  2, -3],
    [ 0,  5, -4],
    [ 9, -2,  3]
])
positifs = filtre_positifs(matrice_test)

print("Matrice de test :\n", matrice_test)
print("Éléments strictement positifs :", positifs)
print()




print("--- EXERCICE 8 ---")
# 100 valeurs espacées entre -2pi et 2pi
x = np.linspace(-2 * np.pi, 2 * np.pi, 100)

y_sin = np.sin(x)
y_cos = np.cos(x)

print("10 premières valeurs de x :", x[:10])
print("10 premières valeurs de sin(x) :", y_sin[:10])
print("10 premières valeurs de cos(x) :", y_cos[:10])

# Optionnel : Tracé avec matplotlib
try:
    import matplotlib.pyplot as plt
    plt.plot(x, y_sin, label='sin(x)')
    plt.plot(x, y_cos, label='cos(x)', linestyle='--')
    plt.axhline(0, color='black', linewidth=0.5)
    plt.axvline(0, color='black', linewidth=0.5)
    plt.title("Tracé de sin(x) et cos(x)")
    plt.legend()
    plt.show()
except ImportError:
    print("\n Installez matplotlib pour tracer le graphique.")