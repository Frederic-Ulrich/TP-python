age1=input("Entrer votre age ")
age=int(age1)
statut1=input("Entrer votre statut .Entrer 1 pour étudiant 2 pour salarié et 3 pour autre ")
statut=int(statut1)
if (age>18 and statut==1) or (age>25 and statut==2):
    print("Acces autorisé")
else:
    print("Acces refusé ")
    
import re
phrase=input('Entrer votre phrase ') 
if "spam" in phrase.lower() or "anarque" in phrase .lower() or "pub" in phrase.lower() :
    print("Alerte , vous n'etes pas autriser a acceder a ce site") 
else:
    print("Verification terminer")
#3
montant1=input("Entrer le montant de vos achats  ")
montant=float(montant1)
if montant>=100 and montant<=200:
    remise=montant*5/100
elif montant>200:
    remise=montant*10/100
else:
    remise=0
montantfinal=montant-remise
print("Le montant final est: ",montantfinal)


#4
note1=input('Entrer une note sur 20  ')
note=float(note1)
while note>20 or note<0:
    note1=input('Entrer une note sur 20  ')
    note=float(note1)


if note>=16:
    print('A')
elif note>=14 and note<16:
    print('B')
elif note>=12 and note<14:
    print('C')
elif note>=10 and note<12:
    print('D')
else:
    print('F')

#5
mpass=input("Entrer votre mot de passe  ")
mpass1=len(mpass)
if (mpass1>=8) and ("1" in mpass or '2' in mpass or '3' in mpass or '4' in mpass or '5' in mpass or '6' in mpass or '7' in mpass or '8' in mpass or '9' in mpass):
    print("Mot de passe  valide ")
else:
    print('Mot de passe invalide ')

#6
nbre1=input("Enter deux nombres séparés par des virgules  ")
nbre=list(eval(nbre1))
if nbre[0]==nbre[1]:
    print("Les deux nombres sont égaux ")
elif nbre[0]!=nbre[1]:
    print("Le plus grand des deux nombres est ",max(nbre[0],nbre[1]))
    if nbre[0]-nbre[1]==1 or nbre[0]-nbre[1]==-1:
        print("Les dux nombres sont a moins de 1 unité l'un de l'autre ")
    
#7
heure1=input("Entrer l'heurs qu'il fait ( entre 0 et 23) ")
heure=int(heure1)
if heure>=0 and heure<=6:
    print("Bnne nuit ")
elif heure>=7 and heure<=11:
    print("Bonjour")
elif heure>=12 and heure<=18:
    print("Bon apres-midi ")
elif heure>=19 and heure<=23:
    print("Bonsoir")

#Instructions répétitives
#1
i=1
while i<=20:
    print(i,end=" ")
    i=i+1

print()
#2
m=0
print("En utilisant la boucle while  la somme est :")
i=0
while i<=100:
    m=m+i
    i=i+1
    
    
print(m)
m1=0
print("En utilisant la boucle for  la somme est :")
for i in range(1,101):
    m1=m1+i
print(m1)


#3
print("boucle for")
n=0
for i in range(30):
    if n==10:
        break
    
    if i%2==0:
        print(i,end=" ")
        n=n+1
    else:
        continue

print()
print("En utilisant while ")


#4
nombre1=input('Entrer un nombre entier  positif ')
nombre=int(nombre1)
while nombre<0:
    nombre1=input('Entrer un nombre entier  positif ')
nombre=int(nombre1)
j=0
while j<=nombre:
    print(j,end=" ")
    j=j+1
    
print()

#5
nombre=int(input('Entrer le nombre dont vous voulez calculer le factorielle '))
factorielle=1
for i in range(1,nombre+1):
    factorielle*=i

print("Le factorielle du nombre est  ",factorielle)

#6
print()
print("Les dix premier termes de la suite de Fibonacci")
a=0
b=1
for i in range(2,12):
    c=b+a
    print(c,end=" ")
    a=b
    b=c
    
print()


#7
for i in range(1,11):
    for j in range(1,11):
        print(i*j,end=" ")
    print()


#8
t=[2]

for i in range(3,50):
    k=0
    m=len(t)
    for j in range(0,m):
        if i%t[j]!=0:
            k=k+1
        else:
            k=k+0
    if k==len(t):
        t.append(i)
    else:
        continue

print(t)
#9
from random import randint
n=randint(1,100)

print("Bienvenu dans le jeu de devinette.\n J'ai choisis un nombre entier  entre 1 et 100 a vous de devinez :....")
m=int(input("Entrer votre nombre...... "))
while(m!=n):
    if(m>n):
        m=int(input("Essayer un nombre plus petit "))
    else:
        m=int(input('Essayer un nombre plus grand '))

if m==n:
    print("Vous avez trouver")

#10
for i in range(1,6,1):
    for j in range(6-i):
        print(' ',end='')
    for j in range(i-1):
        print('*',end='')
    print('*',end='')
    for j in range(i-1):
        print('*',end='')
    print()
#11
solde=1000
historique=[]

print('Bienvenu dans le systeme bancaire ')
while True:
    print("Menu \n \n")
    print("1.Consulter le solde ")
    print('2.Effectuer un depot ')
    print("3.Effectuer un retrait ")
    print("4.Afficher l'historique des transaction ")
    print("5.Qutter")
    
    
    choix=float(input('Entrer le numero de votre choix(1-5)'))
    
    if choix==1:
        print("Votre solde est:.... ",solde,'FCFA')  
    elif choix==2:
        depot=float(input('Entrer le montant de votre depot '))
        solde=solde+depot
        h1=f"Vous aviez effectuer un depot de {depot} FCA"
        print (h1)
        historique.append(h1)
    elif choix==3:
        retrait=float(input("Entrer le montant que vous voulez retirer"))    
        if(retrait>solde):
            print("Fonds insuffisant. ")
        else:
            solde=solde-retrait
            h4=f"Vous avez reitrer{retrait} FCFA avec succes"
            print(h4)
            historique.append(h4)
    elif choix==4:
        print("Historique des transaction. \n")
        
       
        print(historique)
    elif choix==5:
        break