import arbre 
import os
import comptage

# codage de huffman avec \n et \x1a non pris en compte
def codage_huffman(racine, code="", dico_code=None):
    if dico_code is None:
        dico_code = {}

    if racine.char is not None:
        dico_code[racine.char] = code
    else:
        codage_huffman(racine.gauche, code + "0", dico_code)
        codage_huffman(racine.droite, code + "1", dico_code)

    return dico_code

# Calcule frq de chaque caractère 
def test_comptage(texte):
    #compte par lettre le taux d'apparition de chaque lettre dans le texte

    dico = {}
    for lettre in texte:
        if lettre in dico:
            dico[lettre] += 1
        # else:
        elif lettre != "\n" and lettre != "\x1a":
            dico[lettre] = 1

    total = sum(dico.values())

    with open("comptage_alice.txt", "w") as f:
        f.write(f"{total}\n")
        for lettre, count in dico.items():
            f.write(f"{lettre}: {count}\n")
    
    return dico

# Convertit une chaîne de bits en un tableau de bytes
def bits_to_bytes(bit_string):
    # compléter avec des 0 pour avoir un multiple de 8
    padding = 8 - len(bit_string) % 8
    padding = (8 - len(bit_string) % 8) % 8

    bytes_array = bytearray()

    for i in range(0, len(bit_string), 8):
        byte = bit_string[i:i+8]
        bytes_array.append(int(byte, 2))

    return bytes_array, padding

# Calcule le taux de compression en pourcentage
def calcul_taux_compression(texte_originale, texte_code): #calule en bits
    taille_originale = os.path.getsize(texte_originale) * 8  
    taille_compressee = os.path.getsize(texte_code) * 8 

    taux_compression = (taille_compressee / taille_originale) * 100
    return taux_compression

# Calcule la taille moyenne par caractère du texte compressé en bits
def calcul_taille_moyenne_cara_compress(texte_code, nb_caractere):
    nb_1_0 = len(texte_code)
    taille_moyenne_cara_compress = nb_1_0/nb_caractere
    return taille_moyenne_cara_compress


#main

text_originale = "Data/alice.txt"
text_code = "texte_code.bin"

with open(text_originale, "r") as f:
    texte = f.read()

# texte = texte.replace('\x1a', '')
# Comptage de la frq des cara 
dico = {}
dico = test_comptage(texte)

# Construction de l'arbre de Huffman
racine = arbre.construire_arbre(dico)

# Codage de Huffman
dico_code = {}
dico_code = codage_huffman(racine, "")

with open ("dico_code.txt", "w") as f:
    for lettre, code in dico_code.items():
        f.write(f"{lettre}: {code}\n")

# codage du texte 
texte_code = ""

for char in texte:
    if char in dico_code:
        texte_code += dico_code[char]

with open("texte_code.txt", "w") as f:
    f.write(texte_code)


# ecriture code en binaire
#1. packet de 8 bits
with open("texte_code.txt", "r") as f:
    texte_code = f.read()
bytes_array, padding = bits_to_bytes(texte_code)

#2. ecriture dans un fichier binaire
with open("texte_code.bin", "wb") as f:
    f.write(bytes_array)

# calcul du taux de compression

taux_compression = calcul_taux_compression(text_originale, text_code)
print(f"Taux de compression: {taux_compression:.2f}%")

# calcul de la taille moyenne par caractère du texte compressé
nb_caractere = racine.freq
taille_moyenne_cara_compress = calcul_taille_moyenne_cara_compress(texte_code, nb_caractere)
print(f"Taille moyenne par caractère du texte compressé: {taille_moyenne_cara_compress:.2f} bits")   

