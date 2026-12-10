"""Klasa realizujaca rozwiazanie Zadania 1 (M = 3, N = 12)"""

import uklad, wykresy1
import iteracjaprosta
import numpy as np
from matplotlib import pyplot as plt

class Zadanie1:

    def __init__(self):
        """Konstruktor"""
        self.k = 5          # liczba pomiarow dla jednej wartosci
        self.n = 100        # wymiar macierzy
        self.norma = 2      # norma 2 (Frobeniusa / euklidesowa)
        self.alfa = 0.3     # parametr losujacy uklad

    def badaj_zbieznosc(self):
        """Badam zbieznosc metody iteracji prostej"""
        param = [
            1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6,
            1e-7, 1e-8, 1e-9, 1e-10, 1e-11, 1e-12
        ]

        u1 = uklad.Uklad(wymiar=self.n)
        sr_norma_macierzy = []
        sr_liczba_iteracji = []
        sr_niedokladnosc = []

        for eps in param:
            norma_macierzy = 0.0
            liczba_iteracji = 0.0
            niedokladnosc = 0.0
            pomiary = 0

            while pomiary < self.k:
                u1.losuj_uklad_symetryczny_dodatnio_okreslony(
                    alfa=self.alfa
                )
                test1 = iteracjaprosta.IteracjaProsta(ukl=u1)
                if test1.przygotuj() == 0:
                    continue

                norma_D = u1.norma_macierzy(
                    typ=self.norma, macierz=test1.D
                )
                iter_wyk = test1.iteruj_roznica(
                    eps=eps, norma=self.norma, wyswietlaj=0
                )

                if iter_wyk == 0:
                    continue

                niedokl = test1.sprawdz_rozwiazanie(
                    norma=self.norma
                )

                norma_macierzy += norma_D
                liczba_iteracji += iter_wyk
                niedokladnosc += niedokl
                pomiary += 1

            sr_norma_macierzy.append(norma_macierzy / self.k)
            sr_liczba_iteracji.append(liczba_iteracji / self.k)
            sr_niedokladnosc.append(niedokladnosc / self.k)

        print("eps\t\t||D||_2\t\tSr. iteracji\tSr. niedokl.")
        print("-" * 64)
        for i in range(len(param)):
            print(
                f"{param[i]:.0e}\t\t"
                f"{sr_norma_macierzy[i]:.6f}\t"
                f"{sr_liczba_iteracji[i]:.2f}\t\t"
                f"{sr_niedokladnosc[i]:.6e}"
            )

        plt.figure(facecolor="white")
        plt.semilogx(param, sr_liczba_iteracji, "ro-")
        plt.title("Zaleznosc sredniej liczby iteracji od eps")
        plt.xlabel("Wartosc parametru eps (skala logarytmiczna)")
        plt.ylabel("Srednia liczba iteracji")
        plt.grid(True, which="both")
        plt.show()

