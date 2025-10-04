"""
This is the grid module. It contains the Grid class and its associated methods.
"""
import matplotlib.pyplot as plt
import numpy as np
class Grid():
    """
    A class representing the grid. 

    Attributes: 
    -----------
    n: int
        Number of lines in the grid
    m: int
        Number of columns in the grid
    color: list[list[int]]
        The color of each grid cell: value[i][j] is the value in the cell (i, j), i.e., in the i-th line and j-th column. 
        Note: lines are numbered 0..n-1 and columns are numbered 0..m-1.
    value: list[list[int]]
        The value of each grid cell: value[i][j] is the value in the cell (i, j), i.e., in the i-th line and j-th column. 
        Note: lines are numbered 0..n-1 and columns are numbered 0..m-1.
    colors_list: list[char]
        The mapping between the value of self.color[i][j] and the corresponding color
    """
    

    def __init__(self, n, m, color=[], value=[]):
        """
        Initializes the grid.

        Parameters: 
        -----------
        n: int
            Number of lines in the grid
        m: int
            Number of columns in the grid
        color: list[list[int]]
            The grid cells colors. Default is empty (then the grid is created with each cell having color 0, i.e., white).
        value: list[list[int]]
            The grid cells values. Default is empty (then the grid is created with each cell having value 1).
        
        The object created has an attribute colors_list: list[char], which is the mapping between the value of self.color[i][j] and the corresponding color
        """
        self.n = n
        self.m = m
        if not color:
            color = [[0 for j in range(m)] for i in range(n)]            
        self.color = color
        if not value:
            value = [[1 for j in range(m)] for i in range(n)]            
        self.value = value
        self.colors_list = ['w', 'r', 'b', 'g', 'k']

    def __str__(self): 
        """
        Prints the grid as text.
        """
        output = f"The grid is {self.n} x {self.m}. It has the following colors:\n"
        for i in range(self.n): 
            output += f"{[self.colors_list[self.color[i][j]] for j in range(self.m)]}\n"
        output += f"and the following values:\n"
        for i in range(self.n): 
            output += f"{self.value[i]}\n"
        return output

    def __repr__(self): 
        """
        Returns a representation of the grid with number of rows and columns.
        """
        return f"<grid.Grid: n={self.n}, m={self.m}>"

    def plot(self): 
        """
        Plots a visual representation of the grid.
        """
        fig, ax = plt.subplots()
        cmap = {0: 'white', 1: 'red', 2: 'blue', 3: 'green', 4: 'black'}
        
        for i in range(self.n):
            for j in range(self.m):
                color = cmap[self.color[i][j]]
                ax.add_patch(plt.Rectangle((j, self.n - i - 1), 1, 1, color=color, edgecolor='black'))
                ax.text(j + 0.5, self.n - i - 0.5, str(self.value[i][j]),
                        ha='center', va='center', fontsize=12, color='black' if self.color[i][j] != 4 else 'white')
        
        ax.set_xlim(0, self.m)
        ax.set_ylim(0, self.n)
        ax.set_xticks(range(self.m + 1))
        ax.set_yticks(range(self.n + 1))
        ax.set_xticklabels([])
        ax.set_yticklabels([])
        ax.grid(True)
        ax.set_frame_on(False)
        plt.show()


    def is_forbidden(self, i, j):
        """
        Returns True if the cell (i, j) is black and False otherwise
        """
        return self.color[i][j] == 4

    def cost(self, pair):
        """
        Returns the cost of a pair
 
        Parameters: 
        -----------
        pair: tuple[tuple[int]]
            A pair in the format ((i1, j1), (i2, j2))

        Output: 
        -----------
        cost: int
            the cost of the pair defined as the absolute value of the difference between their values
        """
        (i1, j1), (i2, j2) = pair
    
        return abs(self.value[i1][j1] - self.value[i2][j2])



    def all_pairs(self):
        """
        Retourne une liste des paires valides en respectant les règles de couleur, sans doublons.
        """
        L = []
        seen_pairs = set()
    
        # Règles d'appariement symétriques
        valid_matches = {
            0: {0, 1, 2, 3},  # Blanc peut être apparié avec tout sauf noir
            1: {0, 1, 2},     # Bleu peut être apparié avec Blanc, Bleu et Rouge
            2: {0, 1, 2},     # Rouge peut être apparié avec Blanc, Bleu et Rouge 
            3: {0, 3}         # Vert peut être apparié avec Blanc et Vert
        }
    
        # Déplacements possibles (haut, bas, gauche, droite)
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
        for i in range(self.n):
            for j in range(self.m):
                if not self.is_forbidden(i, j):
                    # Vérifier chaque direction et ajouter si elle est valide
                    for di, dj in directions:
                        ni, nj = i + di, j + dj
                        if 0 <= ni < self.n and 0 <= nj < self.m:
                            if not self.is_forbidden(ni, nj):
                                if self.color[ni][nj] in valid_matches[self.color[i][j]]:
                                    pair = tuple(sorted([(ni, nj),(i,j)]))
                                    if pair not in seen_pairs:
                                        seen_pairs.add(pair)
                                        L.append(pair)

        return L
  

    



    @classmethod
    def grid_from_file(cls, file_name, read_values=False): 
        """
        Creates a grid object from class Grid, initialized with the information from the file file_name.
        
        Parameters: 
        -----------
        file_name: str
            Name of the file to load. The file must be of the format: 
            - first line contains "n m" 
            - next n lines contain m integers that represent the colors of the corresponding cell
            - next n lines [optional] contain m integers that represent the values of the corresponding cell
        read_values: bool
            Indicates whether to read values after having read the colors. Requires that the file has 2n+1 lines

        Output: 
        -------
        grid: Grid
            The grid
        """
        with open(file_name, "r") as file:
            n, m = map(int, file.readline().split())
            color = [[] for i_line in range(n)]
            for i_line in range(n):
                line_color = list(map(int, file.readline().split()))
                if len(line_color) != m: 
                    raise Exception("Format incorrect")
                for j in range(m):
                    if line_color[j] not in range(5):
                        raise Exception("Invalid color")
                color[i_line] = line_color

            if read_values:
                value = [[] for i_line in range(n)]
                for i_line in range(n):
                    line_value = list(map(int, file.readline().split()))
                    if len(line_value) != m: 
                        raise Exception("Format incorrect")
                    value[i_line] = line_value
            else:
                value = []

            grid = Grid(n, m, color, value)
        return grid


import pygame
from solver import SolverHungarian


class GridGame:
    def __init__(self, grid):
        pygame.init()
        self.grid = grid
        self.cell_size = 100  
        self.width = self.grid.m * self.cell_size + 200  
        self.height = self.grid.n * self.cell_size + 100  
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Grid Matching Game")
        self.selected_cells = []
        self.used_cells = set()
        self.running = True
        self.score = sum(self.grid.value[i][j] for i in range(self.grid.n) for j in range(self.grid.m) if not self.grid.is_forbidden(i, j))
        self.solver = SolverHungarian(self.grid)
        self.solver.run()
        self.optimal_score = self.solver.score()
        self.font = pygame.font.Font(None, 40)
        self.valid_pairs = set(self.grid.all_pairs())

        # Position du bouton "Jeu fini"
        self.button_rect = pygame.Rect(self.grid.m * self.cell_size + 30, self.height - 80, 140, 50)

    def draw_grid(self):
        self.screen.fill((255, 255, 255))  

        # Dessiner la grille
        for i in range(self.grid.n):
            for j in range(self.grid.m):
                rect = pygame.Rect(j * self.cell_size, i * self.cell_size, self.cell_size, self.cell_size)

                if (i, j) in self.used_cells:
                    color = (128, 128, 128)  # Gris foncé pour les cellules utilisées
                else:
                    color = self.get_color(self.grid.color[i][j])

                pygame.draw.rect(self.screen, color, rect)
                pygame.draw.rect(self.screen, (0, 0, 0), rect, 2)  

                # Affichage du texte uniquement si la cellule n'est pas utilisée
                if (i, j) not in self.used_cells:
                    text = self.font.render(str(self.grid.value[i][j]), True, (0, 0, 0))
                    self.screen.blit(text, (j * self.cell_size + 35, i * self.cell_size + 35))

        # Affichage du score
        pygame.draw.rect(self.screen, (200, 200, 200), (self.grid.m * self.cell_size, 0, 200, self.height))
        score_text = self.font.render(f"Score: {self.score}", True, (0, 0, 0))
        optimal_text = self.font.render(f"Optimal: {self.optimal_score}", True, (0, 0, 0))
        self.screen.blit(score_text, (self.grid.m * self.cell_size + 20, 50))
        self.screen.blit(optimal_text, (self.grid.m * self.cell_size + 20, 100))

        # Dessiner le bouton "Jeu fini"
        pygame.draw.rect(self.screen, (0, 255, 0), self.button_rect)
        button_text = self.font.render("Jeu fini", True, (0, 0, 0))
        self.screen.blit(button_text, (self.grid.m * self.cell_size + 50, self.height - 70))

        pygame.display.flip()

    def get_color(self, cell_type):
        colors = {
            0 : (255, 255, 255),  
            4 : (0, 0, 0),        
            1 : (255, 0, 0),      
            2 : (0, 0, 255),      
            3 : (0, 255, 0)       
        }
        return colors.get(cell_type, (128, 128, 128))  

    def run(self):
        while self.running:
            self.draw_grid()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if self.button_rect.collidepoint(event.pos):  
                        self.end_game()
                    else:
                        self.handle_click(event.pos)

        pygame.quit()

    def handle_click(self, pos):
        j, i = pos[0] // self.cell_size, pos[1] // self.cell_size
        if (i, j) in self.used_cells:
            return  
        if (i, j) not in self.selected_cells:
            self.selected_cells.append((i, j))
        if len(self.selected_cells) == 2:
            self.make_pair()

    def make_pair(self):
        (i1, j1), (i2, j2) = self.selected_cells
        if (i2, j2) in self.used_cells or (i1, j1) in self.used_cells:
            self.selected_cells = []
            return  
        
        if ((i1, j1), (i2, j2)) not in self.valid_pairs and ((i2, j2), (i1, j1)) not in self.valid_pairs:
            print("Invalid pair!")
            self.selected_cells = []
            return  
        
        pair_cost = self.grid.cost(((i1, j1), (i2, j2)))
        self.score = self.score + pair_cost - self.grid.value[i1][j1] - self.grid.value[i2][j2]
        self.used_cells.add((i1, j1))
        self.used_cells.add((i2, j2))
        self.selected_cells = []

    def end_game(self):
        print(f"Partie terminée ! Votre score: {self.score} | Score optimal: {self.optimal_score}")
        self.screen.fill((255, 255, 255))
        end_text = self.font.render(f"Game Over! Score: {self.score} | Optimal: {self.optimal_score}", True, (255, 0, 0))
        self.screen.blit(end_text, (self.width // 6, self.height // 2))
        pygame.display.flip()
        pygame.time.wait(5000)
        self.running = False
