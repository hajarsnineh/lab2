class Client:

    def __init__(self, nom):
        self.nom = nom
        self.comptes = []

    def ajouter_compte(self, compte):
        self.comptes.append(compte)

    def afficher(self):
        print(f"\nClient : {self.nom}")

        for compte in self.comptes:
            print(
                f"Compte N° {compte.get_id()} "
                f"- Solde : {compte.get_solde()} €"
            )