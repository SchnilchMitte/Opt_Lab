import math
from collections.abc import Callable

import numpy as np
from matplotlib import pyplot as plt


# Gegeben sei die Rosenbrockfunktion f (x, y) = 100(y − x^2)^2 + (1 − x)^2.


def teil_aufgabe_a(x: float, y: float) -> float:
    f = 100 * (y - x**2)**2 + (1 - x)**2
    return f


def teil_aufgabe_b(func : Callable[[float, float], float] ) -> None:
    x = np.linspace(-1.0, 1, 100)
    y = np.linspace(-1, 1, 100)

    X, Y = np.meshgrid(x, y)

    Z = func(X, Y)

    fig = plt.figure(figsize=(9, 6))
    ax = fig.add_subplot( projection="3d")

    surf = ax.plot_surface(X, Y, Z)
    plt.show()


def teil_aufgabe_c_x(x, y):
    # Erster Term: 100 * (y - x^2)^2 -> Kettenregel: äußere Ableitung mal innere Ableitung
    # innere funktion: y - x^2 abgeleitet nach x -> -2x
    # äußere Funktion: 2u
    # 100 * 2(y - x^2) * (-2x)
    # -400x (y - x^2)
    # = -400xy + 400 x^3
    # Zweiter Term: (1 -x)^2 innere Ableitung= -1 äußere Ableitung= 2 * u
    # 2*(1-x) * (-1) = -2 (1-x) = -2 + 2x
    f_strich = 400 * x ** 3 - 400 * x * y + 2*x-2
    return f_strich

def teil_aufgabe_c_y(x, y):
    return 200*y - 200*x**2

def teil_aufgabe_d(x,y):
    # p = (1, 1), Folie Analysis Seite 24 -> Gradient aus den partiellen ableitungen
    # partielle Ableitung x * px + partielle Ableitung y * py
    f_grad = teil_aufgabe_c_x(x,y) *1  + teil_aufgabe_c_y(x,y) * 1
    return f_grad


def teil_aufgabe_e(x,y ):

    h = 1
    p1 = 1
    p2 = 1
# Wieso bei h > 0 unter 1802?
    while h > 0.001:
        fx0 = teil_aufgabe_a(x, y)
        fx0_plus_hp = teil_aufgabe_a(x + h * p1, y + h * p2)
        Q = (fx0_plus_hp - fx0) / h
        h = h - 0.0001
        print(Q)
    print("Finales Ergebnis: ", Q)

if __name__ == '__main__':

    print(teil_aufgabe_a(1,2))
    teil_aufgabe_b(teil_aufgabe_a)
    print(teil_aufgabe_d(2, 1))
    teil_aufgabe_e(2, 1)