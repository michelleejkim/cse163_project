import pandas as pd
import analysis

TEST_FILE = 'test_file.csv'

#RQ1
def test_label_attack(file):
    labeled = analysis.label_attack(file)
    assert labeled.loc[0, 'Attack Type'] == 'Non-Attack'
    assert (labeled['Attack Type'] == 'Attack').sum() == 2



def main():
    file = pd.read_csv(TEST_FILE)
    test_label_attack(file)




if __name__ == '__main__':
    main()