from Lista import*
import matplotlib.pyplot as plt
import matplotlib.animation as animation



lista = lista()
vector = ["A", "B", "C", "D","E","F","G","H","I","J","K","L","M","O","P","Q","R","S"]

lista.addVertice(vector[0], vector[1], 86, False) 
lista.addVertice(vector[0], vector[2], 240, False) 
lista.addVertice(vector[0], vector[3], 180, False) 
lista.addVertice(vector[0], vector[14], 350, 404)
lista.addVertice(vector[1], vector[0], 86, False)
lista.addVertice(vector[1], vector[9], 180, False)
lista.addVertice(vector[2], vector[0], 240, False)
lista.addVertice(vector[2], vector[6], 86, False)
lista.addVertice(vector[3], vector[0], 180, False)
lista.addVertice(vector[3], vector[4], 150, False)
lista.addVertice(vector[4], vector[3], 150, False)
lista.addVertice(vector[4], vector[5], 100, False)
lista.addVertice(vector[5], vector[4], 100, False)
lista.addVertice(vector[5], vector[6], 110, False)
lista.addVertice(vector[6], vector[2], 86, False)
lista.addVertice(vector[6], vector[5], 110, False)
lista.addVertice(vector[6], vector[7], 230, 304)
lista.addVertice(vector[7], vector[6], 230, False)
lista.addVertice(vector[7], vector[8], 200, False)
lista.addVertice(vector[8], vector[7], 200, 304)
lista.addVertice(vector[9], vector[1], 180, False)
lista.addVertice(vector[9], vector[11], 270, False)
lista.addVertice(vector[10], vector[11], 170, False)
lista.addVertice(vector[10], vector[12], 180, 204)
lista.addVertice(vector[11], vector[9], 270, False)
lista.addVertice(vector[11], vector[10], 170, False)
lista.addVertice(vector[11], vector[13], 100, False)
lista.addVertice(vector[12], vector[10], 180, False)
lista.addVertice(vector[13], vector[11], 100, False)
lista.addVertice(vector[13], vector[14], 170, 404)
lista.addVertice(vector[13], vector[15], 50, False)
lista.addVertice(vector[13], vector[17], 220, 104)
lista.addVertice(vector[14], vector[0], 350, False)
lista.addVertice(vector[14], vector[13], 170, False)
lista.addVertice(vector[15], vector[13], 50, False)
lista.addVertice(vector[15], vector[16], 110, False)
lista.addVertice(vector[16], vector[15], 110, False)
lista.addVertice(vector[16], vector[17], 270, 104)
lista.addVertice(vector[17], vector[13], 220, False)
lista.addVertice(vector[17], vector[16], 270, False)

grafo_tuplas = [
    ('A', 'B', 86),
    ('A', 'C', 240),
    ('A', 'D', 180),
    ('A', 'P', 350),
    ('B', 'A', 86),
    ('B', 'J', 180),
    ('C', 'A', 240),
    ('C', 'G', 86),
    ('D', 'A', 180),
    ('D', 'E', 150),
    ('E', 'D', 150),
    ('E', 'F', 100),
    ('F', 'E', 100),
    ('F', 'G', 110),
    ('G', 'C', 86),
    ('G', 'F', 110),
    ('G', 'H', 230),
    ('H', 'G', 230),
    ('H', 'I', 200),
    ('I', 'H', 200),
    ('J', 'B', 180),
    ('J', 'L', 270),
    ('K', 'L', 170),
    ('K', 'M', 180),
    ('L', 'J', 270),
    ('L', 'K', 170),
    ('L', 'O', 100),
    ('M', 'K', 180),
    ('O', 'L', 100),
    ('O', 'P', 170),
    ('O', 'Q', 50),
    ('O', 'S', 220),
    ('P', 'A', 350),
    ('P', 'O', 170),
    ('Q', 'O', 50),
    ('Q', 'R', 110),
    ('R', 'Q', 110),
    ('R', 'S', 270),
    ('S', 'O', 220),
    ('S', 'R', 270)
]

lista.ventana(grafo_tuplas)


'''
for nodo, adyacentes in lista.getListas().items():
    print(nodo)
    for adyacente, datos in adyacentes.items():
        print(f"  {adyacente}: {datos}")

lista.adyacencia()
'''

