# Basic sanity tests compatible with FCC-style project
import os
import unittest
import pandas as pd

import medical_data_visualizer as mdv

class MedicalVisualizerTests(unittest.TestCase):
    def test_overweight_added_and_binary(self):
        self.assertIn('overweight', mdv.df.columns)
        self.assertTrue(set(mdv.df['overweight'].unique()).issubset({0,1}))

    def test_cholesterol_gluc_normalized(self):
        self.assertTrue(set(mdv.df['cholesterol'].unique()).issubset({0,1}))
        self.assertTrue(set(mdv.df['gluc'].unique()).issubset({0,1}))

    def test_draw_cat_plot_saves_file(self):
        fig = mdv.draw_cat_plot()
        self.assertTrue(os.path.exists('catplot.png'))
        self.assertIsNotNone(fig)

    def test_draw_heat_map_saves_file(self):
        fig = mdv.draw_heat_map()
        self.assertTrue(os.path.exists('heatmap.png'))
        self.assertIsNotNone(fig)

if __name__ == '__main__':
    unittest.main()
