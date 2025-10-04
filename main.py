from grid import Grid
from solver import *

grid1 = Grid(2, 3)
print(grid1)

data_path = "../input/"

file_name = data_path + "grid01.in"
grid2 = Grid.grid_from_file(file_name)
print(grid2)

file_name = data_path + "grid01.in"
grid03 = Grid.grid_from_file(file_name, read_values=True)
print(grid03)
"""
solver = SolverEmpty(grid03)
solver.run()
print("The final score of SolverEmpty is:", solver.score())

gridceglouton1 = Grid.grid_from_file( data_path + "gridceglouton1", read_values = True)
Grid.plot(gridceglouton1)
solver = SolverEmpty(gridceglouton1)
solver.run()
print("The final score of SolverEmpty is:", solver.score())
# ici l'algo glouton renvoie 5 alors que le score optimal est 3, ici car il commence arbitrairement en cas d'égalité entre les coûts des paires par (0,0), d'autres contres exemples 
# sont aussi possible sans jouer sur ce détail comme une grille 2x2 comme ci dessous :
# 0 4
# 0 0
# 5 8
# 2 1
# l'algo glouton renverra 6 alors que le score optimal est 4
gridceglouton2 = Grid.grid_from_file( data_path + "gridceglouton2", read_values = True)
Grid.plot(gridceglouton2)
solver = SolverEmpty(gridceglouton2)
solver.run()
print("The final score of SolverEmpty is:", solver.score())
# pour la complexité de cet algorithme glouton, il se décompose en 3 parties :
# 1) Génération des paires valides (all_pairs()) ; complexité en O(nxm)
# 2) Tri des paires par coût croissant (sorted()) ; complexité en O((nxm)log(nxm))
# 3) Sélection des paires sans réutiliser de cellules ; complexité linéaire en O(nxm)
# soit une complexité finale en O((nxm)log(nxm))

# tests pour le méthode Fulkerson
Grid.plot(grid2)
solver = SolverFulkerson(grid2)
solver.run()
print("The final score of SolverFulkerson is:", solver.score())


grid03 = Grid.grid_from_file(data_path + "grid03.in")
solver = SolverFulkerson(grid03)
solver.run()
print("The final score of SolverFulkerson is:", solver.score())
Grid.plot(grid03)

grid15 = Grid.grid_from_file(data_path + "grid15.in")
solver = SolverFulkerson(grid15)
solver.run()
print("The final score of SolverFulkerson is:", solver.score())
Grid.plot(grid15)



solver = SolverHungarian(grid03)
solver.run()
print("The final score of SolverHungarian is:", solver.score())
Grid.plot(grid03)

# complexité en O(n^3)
"""


file_name = data_path + "grid15.in"
grid15 = Grid.grid_from_file(file_name, read_values=True)
solver1 = SolverHungarian(grid15)
solver1.run()
print("The final score of SolverHungarian is:", solver1.score())

# malheuresement, le code ne renvoie pas le score optimal à partir du grid21 et je n'ai pas réussi à résoudre le problème.

"""

#pour finir, voivi l'implémentation d'un jeu où cette fois on nous donne la grille, on choisit nos paires, on voit le score évoluer au fur 
#et à mesure (de la somme de toutes les valeurs des cellules valides puis on met à jour à chaque paire choisie) et le but est de se rapprocher
#le plus possible du score optimal.

from grid import GridGame
file_name = data_path + "grid05.in"
grid = Grid.grid_from_file(file_name, read_values=True)
game = GridGame(grid)
game.run()
"
"""