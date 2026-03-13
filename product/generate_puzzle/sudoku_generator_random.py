"""
This file generates random sudoku puzzles for the GUI. They are valid but not-unique as I am simlpy testing if the solver can find a solution.
The way I do this is by using full sudoku board configurations (a seed) then remove random cells until the puzzle has reached its set number of clues.
"""

import random
import numpy as np


class SudokuMutator:
    def __init__(self):
        # This is a list of random seeds, complete sudoku solutions I will use to randomly generate new sudoku puzzles.
        self.list_of_seeds = ["192835476754692183836417259613948527547263918928751364279584631481326795365179842",
                              "851326947679814253243579861384957126196238475725641398568493712912785634437162589",
                              "216948375974532681835176492127654839549823167368719524493285716752361948681497253",
                              "531742896298136457674985312357629148149378265862514973413857629726493581985261734",
                              "462837951371569248895142637723684519586913724914725863647291385158376492239458176",
                              "924387561751926348683541972412869753579134826836752194348295617165473289297618435",
                              "568493271921587643437612589152864937786359124394271865275136498849725316613948752",
                              "254719638678354129193268475432586917719432586586971243945823761821697354367145892",
                              "561392487987415263423786195319864572742539816658271349836127954174953628295648731",
                              "216983457945276813378541692634128579859734261721695348462819735183457926597362184",
                              "123768945765493218948512367436285791281976534597341826674829153852134679319657482",
                              "831295647527468319469317825715849263293671584648523791356184972984732156172956438",
                              "572863914489157263316924785291375648638412597754689321925748136863591472147236859",
                              "913765428826394571745182936568249713431578692279613854394851267157426389682937145",
                              "536814729249567381817392465962435178751286934483179652395748216124653897678921543"]

    def generate_new_puzzle(self, target_clues):
        """
        Creates a randomized puzzle by:
        1. Choosing a random solution configuration
        2. Removing cells randomly until target_clues is reached

        Args:
            target_clues (int): desired number of cells populated in the puzzle

        Returns:
            grid: sudoku puzzle from string into grid format
        """

        seed_string = random.choice(self.list_of_seeds)
        tot_num_of_cells = len(seed_string)

        flat_list = [int(char) for char in seed_string]
        grid = np.array(flat_list).reshape(
            int(np.sqrt(tot_num_of_cells)), int(np.sqrt(tot_num_of_cells)))

        cells = [(r, c) for r in range(int(np.sqrt(tot_num_of_cells)))
                 for c in range(int(np.sqrt(tot_num_of_cells)))]
        random.shuffle(cells)

        holes_to_dig = tot_num_of_cells - target_clues
        for i in range(holes_to_dig):
            r, c = cells[i]
            grid[r, c] = 0

        return grid
