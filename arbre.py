class Node:
    def __init__(self, freq, char=None, gauche=None, droite=None):
        self.freq = freq
        self.char = char
        self.gauche = gauche
        self.droite = droite

    def __repr__(self):
        return f"Node(freq={self.freq}, char={self.char})"


def construire_arbre(frequences):
    # Création des nœuds feuilles
    nœuds = [Node(freq, char) for char, freq in frequences.items()]
    
    # Tant qu'il y a plus d'un nœud
    while len(nœuds) > 1:
        # Tri des nœuds par fréquence
        nœuds.sort(key=lambda x: x.freq)
        
        # Prendre les deux nœuds les plus fréquents
        gauche = nœuds.pop(0)
        droite = nœuds.pop(0)
        
        # Créer un nouveau nœud avec la somme des fréquences
        nouveau_noeud = Node(gauche.freq + droite.freq, gauche=gauche, droite=droite)
        
        # Ajouter le nouveau nœud à la liste
        nœuds.append(nouveau_noeud)
    
    # Retourner le nœud racine
    return nœuds[0]