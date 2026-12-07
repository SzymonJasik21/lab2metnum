"""Porownanie metod przyblizonych dla wielomianu W(x) = x^3 + 5x^2 + 4x + 3"""

import wielomian, wykresy2
import bisekcja, sieczne

class Zadanie2:
  
    def __init__(self):
        """Konstruktor klasy"""
        # W(x) = x^3 + 5x^2 + 4x + 3 -> wspolczynniki od wyrazu wolnego [a0, a1, a2, a3]
        self.wsp = [3.0, 4.0, 5.0, 1.0]
        self.f = wielomian.Wielomian(self.wsp)
        # Zawezony przedzial spelniajacy warunki zbieznosci (pierwiastek ok. -4.220693)
        self.a = -4.5
        self.b = -4.0
        # Parametr stopu dla metody iteruj_roznica
        self.epsilon = 1.0e-7
    
    def porownaj(self):
        """Metoda porownujaca metode bisekcji i metode siecznych
            z wykorzystaniem kryterium stopu iteruj_roznica"""
        # 1. Metoda bisekcji
        print("Metoda bisekcji")
        test1 = bisekcja.Bisekcja(
            wiel = self.f,
            lewy_kp = self.a,
            prawy_kp = self.b)
        iter1 = test1.iteruj_roznica(eps = self.epsilon, wyswietlaj = 1)
        print(f"Liczba iteracji (bisekcja): {iter1}")
        if iter1 > 0:
            test1.sprawdz_rozwiazanie()
            
        # 2. Metoda siecznych
        print("-" * 30)
        print("Metoda siecznych")
        test2 = sieczne.Sieczne(
            wiel = self.f,
            lewy_kp = self.a,
            prawy_kp = self.b)
        iter2 = test2.iteruj_roznica(eps = self.epsilon, wyswietlaj = 1)
        print(f"Liczba iteracji (sieczne): {iter2}")
        if iter2 > 0:
            test2.sprawdz_rozwiazanie()
            
        # Obrazujemy zbieznosc obu metod na wykresie
        wykres = wykresy2.Wykresy()
        if iter2 == 0:
            test2.x = []
        wykres.badaj_zbieznosc(
            tytul = "Porownanie zbieznosci metody bisekcji i metody siecznych",
            opis_OY = "Przyblizenia rozwiazania",
            dane1 = test1.x,
            opis1 = "Metoda bisekcji",
            dane2 = test2.x,
            opis2 = "Metoda siecznych"
        )
        
    def warunki_zbieznosci(self):
        """Metoda obrazujaca warunki zbieznosci"""
        wykres1 = wykresy2.Wykresy()
        wykres1.wykres_wielomianow(
            f = self.f,
            a = self.a,
            b = self.b,
            opis = "Warunki zbieznosci na przedziale [-4.5, -4.0]")