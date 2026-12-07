"""Klasa realizujaca rozwiazanie Zadania 1 (M = 3, N = 12)"""

import uklad, wykresy1
import iteracjaprosta
import numpy as np
from matplotlib import pyplot as plt

class Zadanie1:

    def __init__(self):
        """Konstruktor"""
        self.k = 5            # liczba pomiarow dla jednej wartosci parametru (>= 3)
        self.n = 100          # wymiar macierzy
        self.norma = 2        # norma 2 (Frobeniusa / euklidesowa)
        self.alfa = 0.3       # parametr losujacy uklad
        
    def testy(self):
        """Testy wstepne pozwalajace dobrac zakres parametru eps"""
        u1 = uklad.Uklad(wymiar = self.n)
        u1.losuj_uklad_symetryczny_dodatnio_okreslony(alfa = self.alfa)
        
        test1 = iteracjaprosta.IteracjaProsta(ukl = u1)
        test1.przygotuj()
        u1.wypisz_normy_macierzy(macierz = test1.D)
        
        # Dwie przykladowe wartosci parametru eps
        eps1 = 1e-3
        eps2 = 1e-12
        
        iter1 = test1.iteruj_roznica(eps = eps1, norma = self.norma, wyswietlaj = 0)
        seria1 = test1.normy.copy()
        niedokl1 = test1.sprawdz_rozwiazanie(self.norma)
        
        iter2 = test1.iteruj_roznica(eps = eps2, norma = self.norma, wyswietlaj = 0)
        seria2 = test1.normy.copy()
        niedokl2 = test1.sprawdz_rozwiazanie(self.norma)
        
        print(f"Dla eps = {eps1:.0e} -> liczba iteracji: {iter1}, niedokladnosc: {niedokl1:.6e}")
        print(f"Dla eps = {eps2:.0e} -> liczba iteracji: {iter2}, niedokladnosc: {niedokl2:.6e}")
        
        wykres_test = wykresy1.Wykresy()
        wykres_test.badaj_zbieznosc(
            tytul = "Zbieznosc norm przyblizen dla roznych wartosci eps",
            opis_OY = "Norma przyblizenia ||X||_2",
            dane1 = seria1,
            opis1 = f"eps = {eps1:.0e}",
            dane2 = seria2,
            opis2 = f"eps = {eps2:.0e}"
        )
        
    def badaj_zbieznosc(self):
        """Badam zbieznosc metody iteracji prostej dla N = 12 wartosci parametru eps"""
        # N = 12 wartosci parametru eps zmienianych w skali logarytmicznej
        param = [1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8, 1e-9, 1e-10, 1e-11, 1e-12]
        
        u1 = uklad.Uklad(wymiar = self.n)
        sr_norma_macierzy = []
        sr_liczba_iteracji = []
        sr_niedokladnosc = []
        
        for eps in param:
            norma_macierzy = 0.0
            liczba_iteracji = 0.0
            niedokladnosc = 0.0
            pomiary = 0
            
            while pomiary < self.k:
                u1.losuj_uklad_symetryczny_dodatnio_okreslony(alfa = self.alfa)
                test1 = iteracjaprosta.IteracjaProsta(ukl = u1)
                if test1.przygotuj() == 0:
                    continue
                
                norma_D = u1.norma_macierzy(typ = self.norma, macierz = test1.D)
                iter_wyk = test1.iteruj_roznica(eps = eps, norma = self.norma, wyswietlaj = 0)
                
                if iter_wyk == 0:
                    continue
                
                niedokl = test1.sprawdz_rozwiazanie(norma = self.norma)
                
                norma_macierzy += norma_D
                liczba_iteracji += iter_wyk
                niedokladnosc += niedokl
                pomiary += 1
                
            sr_norma_macierzy.append(norma_macierzy / self.k)
            sr_liczba_iteracji.append(liczba_iteracji / self.k)
            sr_niedokladnosc.append(niedokladnosc / self.k)
            
        # Wypisanie tabeli wynikow do raportu
        print("eps \t\t ||D||_2 \t Sr. iteracji \t Sr. niedokladnosc")
        print("-" * 68)
        for i in range(len(param)):
            print(f"{param[i]:.0e} \t\t {sr_norma_macierzy[i]:.6f} \t {sr_liczba_iteracji[i]:.2f} \t\t {sr_niedokladnosc[i]:.6e}")
            
        # Wykres zaleznosci sredniej liczby iteracji od parametru eps
        plt.figure(facecolor = "white")
        plt.semilogx(param, sr_liczba_iteracji, "ro-")
        plt.title("Zaleznosc sredniej liczby iteracji od parametru eps")
        plt.xlabel("Wartosc parametru eps (skala logarytmiczna)")
        plt.ylabel("Srednia liczba iteracji")
        plt.grid(True, which = "both")
        plt.show()