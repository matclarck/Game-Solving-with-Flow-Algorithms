# This will work if ran from the root folder (the folder in which there is the subfolder code/)
import sys 
sys.path.append("code/")

import unittest 
from grid import Grid
from solver import *

class Test_GridLoading(unittest.TestCase):
    def test_grid0(self):
        grid = Grid.grid_from_file("input/grid00.in",read_values=True)
        self.assertEqual(grid.n, 2)
        self.assertEqual(grid.m, 3)
        self.assertEqual(grid.color, [[0, 0, 0], [0, 0, 0]])
        self.assertEqual(grid.value, [[5, 8, 4], [11, 1, 3]])

    def test_grid0_novalues(self):
        grid = Grid.grid_from_file("input/grid00.in",read_values=False)
        self.assertEqual(grid.n, 2)
        self.assertEqual(grid.m, 3)
        self.assertEqual(grid.color, [[0, 0, 0], [0, 0, 0]])
        self.assertEqual(grid.value, [[1, 1, 1], [1, 1, 1]])

    def test_grid1(self):
        grid = Grid.grid_from_file("input/grid01.in",read_values=True)
        self.assertEqual(grid.n, 2)
        self.assertEqual(grid.m, 3)
        self.assertEqual(grid.color, [[0, 4, 3], [2, 1, 0]])
        self.assertEqual(grid.value, [[5, 8, 4], [11, 1, 3]])

class Test_Grid(unittest.TestCase):

    def test_grid01(self):

        grid = Grid.grid_from_file("input/grid01.in",read_values=True)

        self.assertEqual(grid.is_forbidden(0, 1), True)

        self.assertEqual(grid.is_forbidden(0, 0), False)

        self.assertEqual(grid.is_forbidden(2, 2), False)

        self.assertEqual(grid.cost((0,0), (1,0)), 6)

        self.assertEqual(grid.cost((0,2), (1,2)), 1)

        self.assertEqual(grid.cost((1,0), (1,1)), 10)

        self.assertEqual(grid.cost((1,1), (1,2)), 2)

        self.assertEqual(grid.is_valid_pair((0,0), (1,0)), True)

        self.assertEqual(grid.is_valid_pair((1,0), (1,1)), True)

        self.assertEqual(grid.is_valid_pair((0,0), (0,1)), False)

        self.assertEqual(grid.all_pairs(), [((0, 0), (1, 0)), ((0, 2), (1, 2)), ((1, 0), (1, 1)), ((1, 1), (1, 2))])

        

class Test_Solver(unittest.TestCase):

    def test_grid01(self):

        grid = Grid.grid_from_file("input/grid01.in",read_values=True)

        self.assertEqual(set(grid.all_cells()), {(0,0), (0,2), (1,0), (1,1), (1,2)})

        self.assertEqual(grid.is_forbidden(2, 2), False)

        self.assertEqual(grid.cost((0,0), (1,0)), 6) 

    def test_grid2(self):

        data_path = "../input/"
        file_name = data_path + "grid01.in"
        grid2 = Grid.grid_from_file(file_name)
        solver = SolverFulkerson(grid2)
        self.assertEqual(solver.score(), 1)

    def test_grid3(self):

        data_path = "../input/"    
        file_name = data_path + "grid01.in"
        grid3 = Grid.grid_from_file(file_name, read_values=True)
        solver = SolverEmpty(grid3)
        self.assertEqual(solver.score(),8)




if __name__ == '__main__':
    unittest.main()

