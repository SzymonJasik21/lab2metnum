"""Porownanie metod przyblizonych"""

import wielomian, wykresy2
import bisekcja, sieczne, styczne

class Zadanie2:
  
    def __init__(self):
        """Konstruktor klasy"""
        # dobor przedzialu
        # tworzymy wielomian wspisujac wspolczynniki a0, a1, a2, a3
        self.wsp = [0.0, 0.0, 0.0, 0.0]
        self.f = wielomian.Wielomian(self.wsp)
        # okreslamy krance przedzialu
        self.a = 0.0
        self.b = 0.0
        # okreslamy parametry eksperymentu
        self.n = 40
        self.epsilon = 1.0e-7
    
    def porownaj(self, war_stopu):
        """Metoda porownujaca metody przyblizone,
            parametr war_stopu okresla kryterium stopu:
            0 - zadana liczba iteracji
            1 - iteracje zatrzymywane, gdy dwa kolejne przyblizenia
                dostatecznie blisko siebie"""
        

        
    def warunki_zbieznosci(self):
        """Metoda obrazujaca warunki zbieznosci"""
        wykres1 = wykresy2.Wykresy()
        wykres1.wykres_wielomianow(
            f = self.f,
            a = self.a,
            b = self.b,
            opis = "Warunki zbieznosci")        