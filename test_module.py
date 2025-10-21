# test_module.py

import unittest
import pandas as pd
from sea_level_predictor import draw_plot

class SeaLevelPredictorTestCase(unittest.TestCase):

    def setUp(self):
        # Verifica que el CSV exista y pueda cargarse
        self.df = pd.read_csv("epa-sea-level.csv")

    def test_columns_exist(self):
        # Comprobamos que las columnas necesarias estén
        expected_cols = ['Year', 'CSIRO Adjusted Sea Level']
        for col in expected_cols:
            self.assertIn(col, self.df.columns)

    def test_plot_generated(self):
        # Comprobamos que la función draw_plot genere una figura
        fig = draw_plot()
        self.assertIsNotNone(fig)

if __name__ == '__main__':
    unittest.main()
