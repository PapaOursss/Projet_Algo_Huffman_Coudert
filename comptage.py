def test_comptage(texte):
    #compte par lettre le taux d'apparition de chaque lettre dans le texte

    dico = {}
    for lettre in texte:
        if lettre in dico:
            dico[lettre] += 1
        else:
            dico[lettre] = 1

    total = sum(dico.values())

    with open("comptage_alice.txt", "w") as f:
        f.write(f"{total}\n")
        for lettre, count in dico.items():
            f.write(f"{lettre}_{count}\n")
    
    return dico


