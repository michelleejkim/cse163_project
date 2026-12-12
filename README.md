# Spell Use Across Hogwarts

The project can be run locally in the CSE 163 Anaconda environment.

Download all of the three required data sets
- https://www.kaggle.com/datasets/gulsahdemiryurek/harry-potter-dataset?select=Spells.csv
- https://www.kaggle.com/datasets/gulsahdemiryurek/harry-potter-dataset
- https://github.com/gastonstat/harry-potter-data/blob/main/csv-data-file/harry_potter_books.csv

To install the required pyCirclize library:
- Install pyCirclize by running pip install pycirclize in the terminal.
- (pandas, matplotlib, seaborn and scipy are already in the CSE 163 environment.)


To run the project's Python code files (in this order):
- eda.py: reads "spells.csv, characters.csv and harry_potter_books.csv", cleans and merges them and creates a new csv file named "rq1_merge_df.csv".
- analysis.py: reads in "rq1_merge_df.csv", runs the analysis for RQ1-3 and saves all the visualizations.

To run the test: 
- eda_test.py: reads in small test files (spells_test.csv, characters_test.csv and books_test.csv) to test eda.py
- analysis_test.py: reads in small test file (test_file.csv) to test analysis.py
