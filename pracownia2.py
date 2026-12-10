"""Zbieznosc metod iteracyjnych"""

import przyklad0, przyklad1, zadanie, zadanie1, zadanie2

def testy(typ):
    if typ == 1:    
        # porownanie metod iteruj_roznica oraz iteruj_twierdzenie
        test1 = przyklad0.Przyklad0(wymiar = 100)
        test1.porownaj(1)
    elif typ == 2:
        # porownanie metod iteracji prostej i Seidela
        test2 = przyklad0.Przyklad0(wymiar = 100)
        test2.porownaj(2)
    elif typ == 3:
        # zbieznosc/rozbieznosc metod iteracyjnych
        test3 = przyklad0.Przyklad0(wymiar = 3)
        test3.badaj_zbieznosc(typ = 1, iteracje = 100)
    elif typ == 4:
        # realizacja przykladowego zadania - sprawdzamy wplyw skali wektora
        # poczatkowego na zbieznosc metody iteracji prostej
        # wykonujemy najpierw test - wybieramy 2 przykladowe wart. parametru
        test4 = zadanie.Zadanie()
        test4.testy()
    elif typ == 5:
        z1 = zadanie1.Zadanie1()
        z1.testy()

    elif typ == 6:
        z1 = zadanie1.Zadanie1()
        z1.badaj_zbieznosc()

    elif typ == 7:
        z2 = zadanie2.Zadanie2()
        z2.warunki_zbieznosci()

    elif typ == 8:
        z2 = zadanie2.Zadanie2()
        z2.porownaj()
    
if __name__ == '__main__':
    testy(5)