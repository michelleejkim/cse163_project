import eda as eda
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pycirclize import Circos


#RQ1
attack_types = ['curse', 'hex', 'jinx', 'dark charm', 'dark arts']

def plot_house_spell_use(file: pd.DataFrame) -> None:
    """
    """
    counts = file.groupby(['House', 'Type']).size()
    totals = file.groupby('House').size()
    percents = counts / totals * 100

    table = percents.unstack(fill_value=0)
    table.plot(kind = 'barh', stacked = True,
               title = 'Spell Type Breakdown by House',)
    plt.legend(title='Spell Type', loc='upper right', bbox_to_anchor=(1.4,1))
    plt.savefig('plot_house_spell_use.png', bbox_inches='tight')

def label_attack(file: pd.DataFrame) -> pd.DataFrame:
    """
    """
    labels = []
    file = file.copy()
    clean_spell = file['Type'].str.strip().str.lower()
    for spell_type in clean_spell:
        if spell_type in attack_types:
            labels.append('Attack')
        else:
            labels.append('Non-Attack')
    file['Attack Type'] = labels
    return file

def plot_attack_share(file: pd.DataFrame) -> None:
    """
    """
    counts = file.groupby(['House', 'Attack Type']).size()
    totals = file.groupby('House').size()
    percents = counts / totals * 100
    chord = percents.unstack(fill_value=0)

    colors = {"Gryffindor": "#740001", "Ravenclaw": "#222F5B",
              "Hufflepuff": "#ecb939", "Slytherin": "#2a623d"}
    circos = Circos.chord_diagram(chord, space=5, cmap=colors,
                                  label_kws=dict(size=12),
                                  link_kws=dict(ec="black",
                                  lw=0.5, direction=1))
    fig = circos.plotfig()
    fig.suptitle('Percentage of Attack vs. Non-Attack Spells by House')
    fig.savefig('plot_attack_share.png')

#RQ2









def main():
    file = pd.read_csv('rq1_merge_df.csv')
    plot_house_spell_use(file)
    attack_file = label_attack(file)
    plot_attack_share(attack_file)


if __name__ == '__main__':
    main()