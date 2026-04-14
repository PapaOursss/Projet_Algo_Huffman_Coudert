def display_depth(self):
        if self.root.children is None:# cas ou l'arbre à 0 enfant
            return self.root.labels
        else:# cas ou l'arbre au moins 1 enfant
            profondeur = [self.root.labels]
            for child in self.root.children:
                profondeur.append(Rtree(child).display_depth())
        return profondeur