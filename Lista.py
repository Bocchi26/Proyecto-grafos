from vertice import*
import tkinter as tk
import matplotlib.pyplot as plt
import networkx as nx
from collections import defaultdict

class lista:
    def __init__(self) -> None:
        self.cabeza = None 
        self.size = 0
        pass
    
    def addVertice (self, vo, vd, peso, direcion):
        if self.cabeza == None:
            self.cabeza = vertice(vo, vd, peso)
            self.cabeza.direccion = direcion
        else:
            self.temp = self.cabeza
            self. nuevo = vertice(vo,vd,peso)
            self.nuevo.direccion = direcion
            self.nuevo.siguiente = self.temp
            self.cabeza = self.nuevo 
            self.size +=1 
        
    def getListas(self):
        listaAdyacencia = {}
        self.temp = self.cabeza
        while self.temp != None:
            if self.temp.verticeOrigen not in listaAdyacencia:
                listaAdyacencia[self.temp.verticeOrigen] = {}
            listaAdyacencia[self.temp.verticeOrigen][self.temp.verticeDestino] = {'peso': self.temp.peso, 'direccion': self.temp.direccion}
            self.temp = self.temp.siguiente
        return listaAdyacencia
                      

    def camino_peso_minimo(self, destino):
        lista_adyacencia = self.getListas()
        inicio = 'A'
        visitados = set()
        peso_total = 0
        nodo_actual = inicio
        camino = [inicio]

        while nodo_actual != destino:
            visitados.add(nodo_actual)
            vecinos = lista_adyacencia[nodo_actual]
            vecino_peso_minimo = None
            peso_minimo = float('inf')

            for vecino, info in vecinos.items():
                peso = info['peso']
                if vecino not in visitados and peso < peso_minimo:
                    vecino_peso_minimo = vecino
                    peso_minimo = peso

            if vecino_peso_minimo is not None:
                camino.append(vecino_peso_minimo)
                peso_total += peso_minimo
                nodo_actual = vecino_peso_minimo
            else:
                return None, None

        return camino, peso_total


    
    def ventana (self, tupla):
        self.venta = tk.Tk()
        self.venta.title("Grafo")
        
        self.G = nx.Graph()
        self.G.add_weighted_edges_from(tupla, weight='weight')
        #G.add_edges_from((u, v, {'weight': w}) for u, v, w in tupla) 
    
        self.label = tk.Label(self.venta, text='Tenemos los siguientes domicilios \nH, I, M, P, S\n por favor ingrese alguno de estos nodos que desea visitar')
        self.label.pack()
        self.entradanodo = tk.Entry(self.venta)
        self.entradanodo.pack()
        self.btnBuscar = tk.Button(self.venta, text="Buscar", command=self.animacion)
        self.btnBuscar.pack()  

        # Configurar la visualización del grafo
        self.fig = plt.figure(figsize=(12, 8))
        ax = self.fig.add_subplot(111)
        
        
        self.pos = {
            'A': (0, 0),    # Centro
            'B': (5, -18),
            'C': (-10, 10),
            'D': (-15, -20),
            'E': (-25, -10),
            'F': (-30, 5),
            'G': (-15, 15),
            'H': (-8, 20),
            'I': (-18, 25),
            'J': (12, -20),
            'K': (20, -13),
            'L': (15, 3),
            'M': (25, -2),
            'O': (18, 13),
            'P': (5, 15),
            'Q': (23, 12),
            'R': (25, 25),
            'S': (15, 25)
        }
        self.img = plt.imread(r"C:\Users\roron\Documents\proyectoyo\imagen\Dorada Caldas_page-0001.png")
        ax.imshow(self.img, extent=[-40, 40, -40, 40], aspect='auto')
        nx.draw_networkx_nodes(self.G, self.pos, nodelist=['A'], node_color='yellow', node_size=800, ax=ax)
        nx.draw_networkx_nodes(self.G, self.pos, nodelist=['H', 'M', 'P', 'S'], node_color='green', node_size=800, ax=ax)
        nx.draw_networkx_nodes(self.G, self.pos, nodelist=[node for node in self.G.nodes() if node not in ['A', 'H', 'M', 'P', 'S']], node_color='lightblue', node_size=800, ax=ax)

        # Dibujar aristas
        nx.draw_networkx_edges(self.G, self.pos, ax=ax)
        
        # Dibujar etiquetas de nodos
        nx.draw_networkx_labels(self.G, self.pos, labels={node: node for node in self.G.nodes()}, ax=ax, font_size=10, font_color='black')

        edge_labels = nx.get_edge_attributes(self.G, 'weight')
        nx.draw_networkx_edge_labels(self.G, self.pos, edge_labels=edge_labels, ax=ax, font_size=8, label_pos=0.5)  # label_pos=0.5 para mostrar las etiquetas en el centro
    
        
        
        # Agregar el grafo a la ventana
        plt.axis('off')
        plt.show()
        ax.clear()
        self.venta.mainloop()
        
    def animacion (self):
        destino = self.entradanodo.get()
        camino, peso_total = self.camino_peso_minimo(destino)    
        
        # Colorear los nodos del camino de rojo
        if camino == None:
            self.label.config(text='No hay un camino')
        else:
            color_map = ['red' if node in camino else 'lightblue' for node in self.G.nodes()]

            # Dibujar el grafo con los colores modificados
            
            ax = self.fig.add_subplot(111) 
            ax.imshow(self.img, extent=[-40, 40, -40, 40], aspect='auto')
            nx.draw_networkx_nodes(self.G, self.pos, node_color=color_map, node_size=800, ax=ax)
            # aristas
            nx.draw_networkx_edges(self.G, self.pos, ax=ax)
            
            # etiquetas de nodos
            nx.draw_networkx_labels(self.G, self.pos, labels={node: node for node in self.G.nodes()}, ax=ax, font_size=14, font_color='black')
            
            edge_labels = nx.get_edge_attributes(self.G, 'weight')
            nx.draw_networkx_edge_labels(self.G, self.pos, edge_labels=edge_labels, ax=ax, font_size=8, label_pos=0.5)  # label_pos=0.5 para mostrar las etiquetas en el centro
        
            # Actualizar el label
            self.label.config(text=f"Camino: {camino}\nPeso Total: {peso_total}")

            # Actualizar la ventana
            plt.axis('off')
            plt.show() 
      



            
        
          
        
           
        
      
        