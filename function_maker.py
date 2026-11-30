with open('question sur le code de la route.txt', 'r', encoding = 'utf-8') as f:
    paquet = []
    u = 0
    for line in f:
        paquet.append(line.strip())#mettre les lignes dans la liste
        if len(paquet) == 10:
            with open('fonctions.txt', 'a', encoding = 'utf-8') as fonctions:
                fonctions.write(f"""def choice0{u}():
    print("{paquet[0]}")
    print("{paquet[1]}")
    print("{paquet[2]}")
    print("{paquet[3]}")
    print("{paquet[4]}")
    choix = input("quel choix est ce que tu choisis ?: ")
    if choix == "{paquet[5]}" or choix == "{paquet[6]}" or choix == "{paquet[7]}":
        print("faux, {paquet[9]}")
    elif choix == "{paquet[8]}":
        print("vrai, {paquet[9]}")
    else:
        print("réponse invalide")
        choice0{u}()\n
choix_possibles.append(choice0{u})\n""")
                u += 1
                paquet = []
