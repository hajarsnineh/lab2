
class CompteEpargne(CompteBancaire):

    def __init__(self, titulaire, solde_initial, taux_interet):
        super().__init__(titulaire, solde_initial)
        self.taux_interet = taux_interet

    def calculer_interet(self):
        interet = self.solde * self.taux_interet / 100
        self.deposer(interet)
        print("Interet calcule :", interet, "€")


# Test de la classe CompteEpargne
epargne = CompteEpargne("Sara", 2000, 5)

epargne.calculer_interet()

print(epargne)
epargne.afficher_historique()
