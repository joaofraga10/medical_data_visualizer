from medical_data_visualizer import draw_cat_plot, draw_heat_map

if __name__ == "__main__":
    draw_cat_plot()
    draw_heat_map()

    # Run tests if available
    try:
        import unittest
        import test_module
        unittest.main(module=test_module, exit=False)
    except Exception as e:
        print("Unit tests not executed:", e)
