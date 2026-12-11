
from datetime import datetime
class CompteBancaire2:

    compteur = 0

    def __init__(self, solde_initial=0.0):
        CompteBancaire2.compteur += 1
        self.__id = CompteBancaire2.compteur
        self.__solde = solde_initial
        self.__operations = []

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self.__operations.append(
                (datetime.now(), f"Depot de {montant} €")
            )
        else:
            print("Montant invalide.")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self.__operations.append(
                (datetime.now(), f"Retrait de {montant} €")
            )
        else:
            print("Fonds insuffisants ou montant invalide.")

    def get_solde(self):
        return self.__solde

    def get_id(self):
        return self.__id

    def afficher_releve(self):
        print(f"\nReleve du compte {self.__id} :")

        for date, operation in self.__operations:
            print(date.strftime("%d/%m/%Y %H:%M:%S"), "-", operation)