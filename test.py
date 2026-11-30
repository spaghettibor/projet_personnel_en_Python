import random

choix_possibles = []

#ensemble des questions

def choice00():
    print("À une intersection sans signalisation (pas de panneau, pas de feu), quelle règle générale s'applique ?")
    print("A) Priorité à gauche.")
    print("B) Priorité à droite.")
    print("C) Le véhicule le plus rapide passe en premier.")
    print("D) Le véhicule venant de la route la plus large a toujours priorité.")
    choix = input("quel choix est ce que tu choisis ?: ")
    if choix == "A" or choix == "C" or choix == "D":
        print("faux, • Explication : Correct ! Sauf indication contraire par une signalisation, vous devez céder le passage à tout véhicule venant de la droite.")
    elif choix == "B":
        print("vrai, • Explication : Correct ! Sauf indication contraire par une signalisation, vous devez céder le passage à tout véhicule venant de la droite.")
    else:
        print("réponse invalide")
        choice00()

choix_possibles.append(choice00)
def choice01():
    print("Sur une autoroute en Belgique (hors signalisation spécifique), quelle est la vitesse maximale autorisée pour une voiture particulière ?")
    print("A) 100 km/h")
    print("B) 130 km/h")
    print("C) 120 km/h")
    print("D) 110 km/h")
    choix = input("quel choix est ce que tu choisis ?: ")
    if choix == "A" or choix == "B" or choix == "D":
        print("faux, • Explication : Correct ! La vitesse maximale générale sur les autoroutes belges est fixée à 120 km/h pour les voitures particulières.")
    elif choix == "C":
        print("vrai, • Explication : Correct ! La vitesse maximale générale sur les autoroutes belges est fixée à 120 km/h pour les voitures particulières.")
    else:
        print("réponse invalide")
        choice01()

choix_possibles.append(choice01)
def choice02():
    print("Quel est le taux d'alcoolémie maximal (dans l'air expiré) toléré pour un conducteur ordinaire en Belgique ?")
    print("A) 0,22 mg d'alcool par litre d'air expiré")
    print("B) 0,50 mg d'alcool par litre d'air expiré")
    print("C) 0,00 mg d'alcool par litre d'air expiré")
    print("D) 0,35 mg d'alcool par litre d'air expiré")
    choix = input("quel choix est ce que tu choisis ?: ")
    if choix == "B" or choix == "C" or choix == "D":
        print("faux, • Explication : Correct ! Pour un conducteur standard, la limite légale est de 0,22 mg/L d'air expiré (ce qui correspond à 0,5 g/L de sang).")
    elif choix == "A":
        print("vrai, • Explication : Correct ! Pour un conducteur standard, la limite légale est de 0,22 mg/L d'air expiré (ce qui correspond à 0,5 g/L de sang).")
    else:
        print("réponse invalide")
        choice02()

choix_possibles.append(choice02)
def choice03():
    print("À quelle distance minimale d'un carrefour est-il interdit de s'arrêter ou de stationner (sauf signalisation contraire) ?")
    print("A) 10 mètres")
    print("B) 3 mètres")
    print("C) 5 mètres")
    print("D) 15 mètres")
    choix = input("quel choix est ce que tu choisis ?: ")
    if choix == "A" or choix == "B" or choix == "D":
        print("faux, • Explication : Correct ! Il est interdit de s'arrêter ou de stationner à moins de 5 mètres en amont d'un carrefour pour préserver la visibilité.")
    elif choix == "C":
        print("vrai, • Explication : Correct ! Il est interdit de s'arrêter ou de stationner à moins de 5 mètres en amont d'un carrefour pour préserver la visibilité.")
    else:
        print("réponse invalide")
        choice03()

choix_possibles.append(choice03)
def choice04():
    print("Lequel de ces équipements est obligatoirement présent à bord d'une voiture particulière immatriculée en Belgique ?")
    print("A) Une corde de remorquage")
    print("B) Un extincteur")
    print("C) Des chaînes à neige en permanence")
    print("D) Un éthylotest anti-démarrage")
    choix = input("quel choix est ce que tu choisis ?: ")
    if choix == "A" or choix == "C" or choix == "D":
        print("faux, • Explication : Correct ! En Belgique, tout véhicule immatriculé au pays doit être équipé d'un extincteur contrôlé et valide.")
    elif choix == "B":
        print("vrai, • Explication : Correct ! En Belgique, tout véhicule immatriculé au pays doit être équipé d'un extincteur contrôlé et valide.")
    else:
        print("réponse invalide")
        choice04()

choix_possibles.append(choice04)
def choice05():
    print("Que signifie un panneau octogonal rouge comportant le mot "STOP" ?")
    print("A) Céder le passage uniquement si un véhicule approche de la gauche.")
    print("B) Ralentir fortement et passer si la voie est libre sans obligation d'arrêt total.")
    print("C) S'arrêter obligatoirement et céder le passage aux usagers circulant sur l'autre route, même si elle semble déserte.")
    print("D) Interdiction de tourner à droite.")
    choix = input("quel choix est ce que tu choisis ?: ")
    if choix == "A" or choix == "B" or choix == "D":
        print("faux, • Explication : Correct ! Le panneau STOP impose un temps d'arrêt complet à la hauteur de la ligne d'effet ou du bord de la chaussée.")
    elif choix == "C":
        print("vrai, • Explication : Correct ! Le panneau STOP impose un temps d'arrêt complet à la hauteur de la ligne d'effet ou du bord de la chaussée.")
    else:
        print("réponse invalide")
        choice05()

choix_possibles.append(choice05)
def choice06():
    print("À un carrefour giratoire muni du signal B1 (Cédez le passage) à l'entrée, qui a priorité ?")
    print("A) Les conducteurs qui s'engagent dans le rond-point en venant de droite.")
    print("B) Les conducteurs qui circulent déjà sur l'anneau du rond-point.")
    print("C) Toujours les transports en commun.")
    print("D) Le premier véhicule arrivé à la hauteur de l'insertion.")
    choix = input("quel choix est ce que tu choisis ?: ")
    if choix == "A" or choix == "C" or choix == "D":
        print("faux, • Explication : Correct ! Le panneau "Cédez le passage" à l'entrée impose de laisser la priorité à ceux qui sont déjà engagés sur l'anneau.")
    elif choix == "B":
        print("vrai, • Explication : Correct ! Le panneau "Cédez le passage" à l'entrée impose de laisser la priorité à ceux qui sont déjà engagés sur l'anneau.")
    else:
        print("réponse invalide")
        choice06()

choix_possibles.append(choice06)
def choice07():
    print("Sur une autoroute à trois bandes de circulation, par quelle bande devez-vous circuler normalement ?")
    print("A) La bande du milieu pour rouler à vitesse constante.")
    print("B) La bande de gauche pour rouler plus vite.")
    print("C) La bande la plus à droite possible.")
    print("D) N'importe laquelle selon votre préférence de confort.")
    choix = input("quel choix est ce que tu choisis ?: ")
    if choix == "A" or choix == "B" or choix == "D":
        print("faux, • Explication : Correct ! En Belgique, il faut toujours circuler sur la bande la plus à droite dès qu'elle est libre.")
    elif choix == "C":
        print("vrai, • Explication : Correct ! En Belgique, il faut toujours circuler sur la bande la plus à droite dès qu'elle est libre.")
    else:
        print("réponse invalide")
        choice07()

choix_possibles.append(choice07)
def choice08():
    print("À l'approche d'un passage pour piétons, que devez-vous faire si un piéton montre clairement l'intention de traverser ?")
    print("A) Klaxonner pour lui indiquer de patienter.")
    print("B) Accélérer pour passer avant lui.")
    print("C) Maintenir votre vitesse s'il n'est pas encore engagé sur la chaussée.")
    print("D) Céder le passage et vous arrêter si nécessaire.")
    choix = input("quel choix est ce que tu choisis ?: ")
    if choix == "A" or choix == "B" or choix == "C":
        print("faux, • Explication : Correct ! Vous devez marquer l'arrêt et laisser traverser le piéton qui manifeste clairement son intention de s'engager.")
    elif choix == "D":
        print("vrai, • Explication : Correct ! Vous devez marquer l'arrêt et laisser traverser le piéton qui manifeste clairement son intention de s'engager.")
    else:
        print("réponse invalide")
        choice08()

choix_possibles.append(choice08)
def choice09():
    print("Quelle est la vitesse maximale autorisée par défaut en agglomération en Région de Bruxelles-Capitale, sauf indication contraire par des panneaux ?")
    print("A) 50 km/h")
    print("B) 30 km/h")
    print("C) 70 km/h")
    print("D) 40 km/h")
    choix = input("quel choix est ce que tu choisis ?: ")
    if choix == "A" or choix == "C" or choix == "D":
        print("faux, • Explication : Correct ! Depuis le 1er janvier 2021, la vitesse maximale autorisée par défaut dans toute l'agglomération bruxelloise est fixée à 30 km/h (sauf sur les grands axes aménagés à 50 ou 70 km/h).")
    elif choix == "B":
        print("vrai, • Explication : Correct ! Depuis le 1er janvier 2021, la vitesse maximale autorisée par défaut dans toute l'agglomération bruxelloise est fixée à 30 km/h (sauf sur les grands axes aménagés à 50 ou 70 km/h).")
    else:
        print("réponse invalide")
        choice09()

choix_possibles.append(choice09)


#Le choix des questions
question = []

while choix_possibles != []:
    question_choised = random.choice(choix_possibles)
    question.append(question_choised)
    del choix_possibles[choix_possibles.index(question_choised)]

#execution des questions

for Q in question:
    Q()