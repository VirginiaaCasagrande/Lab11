from model.model import Model
from database.dao import DAO

model = Model()
model.build_graph(1960)
print(model.G)

nodi = model.get_nodes()  #restituisce oggetti Stazione

for nodo in nodi:  #nodo è un oggetto Stazione
    grado = model.get_num_neighbors(nodo)
    print(f'{nodo}: {grado} vicini')


componenti_connesse = model.get_num_connected_components()
print(f'Numero componenti connesse: {componenti_connesse}')