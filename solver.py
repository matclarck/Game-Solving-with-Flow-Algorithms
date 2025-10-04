from grid import Grid
class Solver:
    """
    A solver class. 

    Attributes: 
    -----------
    self: self
        The self
    pairs: list[tuple[tuple[int]]]
        A list of pairs, each being a tuple ((i1, j1), (i2, j2))
    """

    def __init__(self, grid):
        """
        Initializes the solver.

        Parameters: 
        -----------
        self: self
            The self
        """
        self.grid = grid
        self.pairs = list()

    def score(self):
        """
        Computes the of the list of pairs in self.pairs
        """
        return "Method not implemented yet"

class SolverEmpty(Solver):
    def run(self):
        """
        Exécute l'algorithme glouton pour sélectionner les paires minimisant le coût.
        """
        self.pairs = []
        used_cells = set()
        
        # Récupérer toutes les paires valides et les trier par coût croissant
        valid_pairs = Grid.all_pairs(self.grid)
        sorted_pairs = sorted(valid_pairs, key=lambda pair: self.grid.cost(pair))
        
        for pair in sorted_pairs:
            (i1, j1), (i2, j2) = pair
            if (i1, j1) not in used_cells and (i2, j2) not in used_cells:
                self.pairs.append(pair)
                used_cells.add((i1, j1))
                used_cells.add((i2, j2))
        
    def score(self):
        """
        Calcule le score total basé sur les paires sélectionnées et les cellules non appariées.
        """
        total_score = sum(self.grid.cost(pair) for pair in self.pairs)
        used_cells = {cell for pair in self.pairs for cell in pair}
        # Ajouter les valeurs des cellules non appariées (sauf les noires)
        for i in range(self.grid.n):
            for j in range(self.grid.m):
                if (i, j) not in used_cells and not self.grid.is_forbidden(i, j):
                    total_score += self.grid.value[i][j]
        
        return total_score

class SolverFulkerson(Solver):

    """
    Implémente un solveur basé sur l'algorithme de Ford-Fulkerson pour trouver un appariement maximal.
    Cette approche fonctionne uniquement lorsque toutes les valeurs des cellules sont égales à 1.
    """
    def run(self):
        """
        Exécute l'algorithme de Ford-Fulkerson pour trouver un matching maximal dans le graphe biparti de la grille.
        """
        self.pairs = []
        
        # Construire le graphe biparti des paires valides
        even_cells = []  # Cellules paires
        adj_dict = {}  # Graphe biparti

        # Remplir les cellules paires et impaires
        for i in range(self.grid.n):
            for j in range(self.grid.m):
                if (i + j) % 2 == 0 and not self.grid.is_forbidden(i, j):
                    even_cells.append((i, j))

        # Construire les liens entre cellules paires et impaires
        for (i, j) in even_cells:
            L = []
            seen_pairs = set()
            valid_matches = {
                0: {0, 1, 2, 3},  # Blanc peut être apparié avec tout sauf noir
                1: {0, 1, 2},     # Bleu peut être apparié avec Blanc, Bleu et Rouge
                2: {0, 1, 2},     # Rouge peut être apparié avec Blanc, Bleu et Rouge 
                3: {0, 3}         # Vert peut être apparié avec Blanc et Vert
            }
            # Vérifier chaque direction et ajouter si elle est valide
            for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                ni, nj = i + di, j + dj
                if 0 <= ni < self.grid.n and 0 <= nj < self.grid.m:
                    if not self.grid.is_forbidden(ni, nj) and self.grid.color[ni][nj] in valid_matches[self.grid.color[i][j]]:
                        pair = tuple(sorted([(ni, nj),(i,j)]))
                        if pair not in seen_pairs:
                            seen_pairs.add(pair)
                            L.append((ni, nj))
            
            # Ajouter seulement si la cellule a des voisins valides
            if L:
                adj_dict[(i, j)] = L
        # Fonction récursive pour trouver un chemin augmentant
        def find_augmenting_path(cell, visited, matching):
            for neighbor in adj_dict[cell]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    if neighbor not in matching or find_augmenting_path(matching[neighbor], visited, matching):
                        matching[neighbor] = cell
                        matching[cell] = neighbor
                        return True
            return False
        
        # Trouver l'appariement maximal avec Ford-Fulkerson
        matching = {}
        for cell in adj_dict:
            if cell not in matching:
                find_augmenting_path(cell, set(), matching)

        # Extraire les paires de l'appariement
        seen_pairs = set()
        for cell in matching :
            pair = tuple(sorted([cell,matching[cell]]))
            if pair not in seen_pairs :
                self.pairs.append(pair)
                seen_pairs.add(pair)
    
    def score(self):
        """
        Puisque toutes les valeurs sont égales à 1, le score final est simplement le nombre de cellules non appariées.
        """
        used_cells = {cell for pair in self.pairs for cell in pair}
        total_unpaired = sum(1 for i in range(self.grid.n) for j in range(self.grid.m)
                             if (i, j) not in used_cells and not self.grid.is_forbidden(i, j))
        return total_unpaired

from scipy.optimize import linear_sum_assignment

class SolverHungarian(Solver):
    def run(self):
        self.pairs = []
        
        # Liste des cellules valides (non interdites)
        valid_cells = [(i, j) for i in range(self.grid.n) for j in range(self.grid.m) if not self.grid.is_forbidden(i, j)]
        n = len(valid_cells)
        
        if n ==0 :
            return
        
        # Dictionnaires pour indexer les cellules
        cell_to_index = {cell: idx for idx, cell in enumerate(valid_cells)}
        index_to_cell = {idx: cell for idx, cell in enumerate(valid_cells)}

        # Initialisation de la matrice des coûts
        cost_matrix = np.full((n, n), 0) # 1e9 nécessaire plutôt que +inf pour ne pas faire buger l'algo hongrois

        for (i1, j1), (i2, j2) in self.grid.all_pairs():
            idx1, idx2 = cell_to_index[(i1, j1)], cell_to_index[(i2, j2)]
            value1, value2 = self.grid.value[i1][j1], self.grid.value[i2][j2]
            
            # Transformation du coût
            cost_matrix[idx1, idx2] = -(value1 + value2 - abs(value1 - value2))
            cost_matrix[idx2, idx1] = cost_matrix[idx1, idx2]  # Matrice symétrique


        # Appliquer l'algorithme hongrois
        row_ind, col_ind = linear_sum_assignment(cost_matrix) 
        # fonction que je n'ai pas réussi à recoder de façon optimale, la fonction non optimale que j'ai codé est après ce code
        # et elle n'arrive pas à gérer des cas spécifiques où les coûts de deux paires sont les mêmes
        # mais la sélection d'une des deux paire isole une celule 

        # Filtrage des paires optimales
        seen_cells = set()
        for r, c in zip(row_ind, col_ind):
            if c in index_to_cell :  # Exclure les fausses paires
                c1,c2 = index_to_cell[r],index_to_cell[c]
                if c1 not in seen_cells and c2 not in seen_cells and ( (c1,c2) in self.grid.all_pairs() or (c2,c1) in self.grid.all_pairs()):
                    self.pairs.append((index_to_cell[r], index_to_cell[c]))
                    seen_cells.add(index_to_cell[r])
                    seen_cells.add(index_to_cell[c])


    def score(self):
        total_score = sum(self.grid.cost(pair) for pair in self.pairs)
        used_cells = {cell for pair in self.pairs for cell in pair}

        # Ajouter les cellules non appariées
        for i in range(self.grid.n):
            for j in range(self.grid.m):
                if (i, j) not in used_cells and not self.grid.is_forbidden(i, j):
                    total_score += self.grid.value[i][j]

        return total_score


import numpy as np

def hungarian_algorithm(cost_matrix):
    """
    Implémentation complète de l'algorithme hongrois pour résoudre le problème d'affectation de coût minimal.

    :param cost_matrix: Matrice de coût (numpy array).
    :return: Deux listes row_ind et col_ind indiquant l'affectation optimale.
    """
    n = len(cost_matrix)

    # Étape 1 : Soustraction du minimum de chaque ligne
    for i in range(n):
        cost_matrix[i] -= np.min(cost_matrix[i])

    # Étape 2 : Soustraction du minimum de chaque colonne
    for j in range(n):
        cost_matrix[:, j] -= np.min(cost_matrix[:, j])

    # Étape 3 : Couvrir tous les zéros avec un minimum de lignes et colonnes
    while True:
        # Trouver les zéros et leur affectation
        row_cover = np.zeros(n, dtype=bool)
        col_cover = np.zeros(n, dtype=bool)
        marked_zeros = np.zeros_like(cost_matrix, dtype=bool)
        
        for i in range(n):
            for j in range(n):
                if cost_matrix[i, j] == 0 and not row_cover[i] and not col_cover[j]:
                    marked_zeros[i, j] = True
                    row_cover[i] = True
                    col_cover[j] = True

        # Vérifier si la couverture est optimale
        total_cover = np.sum(row_cover) + np.sum(col_cover)
        if total_cover >= n:
            break  # L'affectation optimale est trouvée

        # Étape 4 : Ajustement des valeurs non couvertes
        uncovered_values = cost_matrix[~row_cover][:, ~col_cover]
        min_uncovered = np.min(uncovered_values)

        # Soustraire min_uncovered des valeurs non couvertes
        cost_matrix[~row_cover, :] -= min_uncovered
        cost_matrix[:, col_cover] += min_uncovered

    # Étape 5 : Construire la solution à partir des zéros marqués
    row_ind, col_ind = np.where(marked_zeros)
    row_ind = row_ind[row_ind < n]  # Filtrer les indices fictifs
    col_ind = col_ind[col_ind < n]

    return row_ind, col_ind
