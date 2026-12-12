"""
Michelle Kim
CSE 163 AA
Runs the analysis for RQ1-3 using the merged spell event
dataset made in eda.py. Overall, it compares spell types
and attack share by house for RQ1. Compares spell counts,
variety and attack share across books for RQ2. Compares
character variety and shared spells across houses for RQ3.
Lastly, It saves all the plots used in the report.
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pycirclize import Circos
from scipy.stats import entropy


# RQ1
attack_types = ['curse', 'hex', 'jinx', 'dark charm', 'dark arts']
colors = {"Gryffindor": "#740001", "Ravenclaw": "#222F5B",
          "Hufflepuff": "#ecb939", "Slytherin": "#2a623d"}


def plot_house_spell_use(file: pd.DataFrame) -> None:
    """
    Takes the file and plots a stacked bar chart of the percentage
    of each spell type for each house.
    """
    counts = file.groupby(['House', 'Type']).size()
    totals = file.groupby('House').size()
    percents = counts / totals * 100

    table = percents.unstack(fill_value=0)
    table.plot(kind='barh', stacked=True,
               title='Spell Type Breakdown by House')
    plt.legend(title='Spell Type', loc='upper right', bbox_to_anchor=(1.4, 1))
    plt.savefig('plot_house_spell_use.png', bbox_inches='tight')


def label_attack(file: pd.DataFrame) -> pd.DataFrame:
    """
    Takes the file and returns a copy with a new "Attack Type" column
    that labels each spell as attack or non-attack based on its type.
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
    Takes the file and plots a chord diagram of the percentage of
    attack and non-attack spells for each house.
    """
    counts = file.groupby(['House', 'Attack Type']).size()
    totals = file.groupby('House').size()
    percents = counts / totals * 100
    chord = percents.unstack(fill_value=0)
    circos = Circos.chord_diagram(chord, space=5, cmap=colors,
                                  label_kws=dict(size=12),
                                  link_kws=dict(ec="black",
                                                lw=0.5, direction=1))
    fig = circos.plotfig()
    fig.suptitle('Percentage of Attack vs. Non-Attack Spells by House')
    fig.savefig('plot_attack_share.png')


# RQ2
def spell_counts(file: pd.DataFrame) -> pd.Series:
    """
    Takes the file and returns a series of how many times
    each spell was cast in each book.
    """
    return file.groupby(['book', 'spell']).size()


def unique_spells(file: pd.DataFrame) -> pd.Series:
    """
    Takes the file and returns the number of different
    spells cast in each book.
    """
    return file.groupby('book')['spell'].nunique()


def total_spells(file: pd.DataFrame) -> pd.Series:
    """
    Takes the file and returns the total number
    of spells cast in each book.
    """
    return file.groupby('book').size()


def spell_proportions(file: pd.DataFrame) -> pd.Series:
    """
    Takes the file and returns each spells's share of
    the total spells cast in its book from 0 to 1.
    """
    return spell_counts(file) / total_spells(file)


def entropy_score(file: pd.DataFrame) -> pd.Series:
    """
    Takes the file and returns the shannon entropy score
    of the spells cast in each book.
    """
    proportions = spell_proportions(file)
    return proportions.groupby('book').apply(entropy, base=2)


def attack_share_by_book(file: pd.DataFrame) -> pd.Series:
    """
    Takes the file and returns the percentage of attack spells
    cast in each book.
    """
    labeled = label_attack(file)
    attacks = labeled[labeled['Attack Type'] == 'Attack']
    attack_counts = attacks.groupby('book').size()
    share = attack_counts / total_spells(file) * 100
    return share.fillna(0)


def book_summary(file: pd.DataFrame) -> pd.DataFrame:
    """
    Takes the file and returns a table with one row per book,
    showing its total, unique spells, attack share and
    shannon entropy score.
    """
    summary = pd.DataFrame({
        'Total Spells': total_spells(file),
        'Unique Spells': unique_spells(file),
        'Attack Share': attack_share_by_book(file),
        'Shannon Entropy Score': entropy_score(file)
    })
    return summary.reset_index()


def plot_total_unique_spells(file: pd.DataFrame) -> None:
    """
    Takes the file and plots a bar chart of the total
    and unique number of spells cast in each book.
    """
    summary = book_summary(file)
    summary.plot(x='book', y=['Total Spells', 'Unique Spells'], kind='bar')
    plt.title('Total vs. Unique Spells Cast per Book')
    plt.xlabel('Book')
    plt.ylabel('Number of Spells')
    plt.savefig('plot_total_unique_spells.png', bbox_inches='tight')


def line_plot_entropy(file: pd.DataFrame) -> None:
    """
    Takes the file and plots a line plot of the shannon
    entropy score of spells over all books.
    """
    summary = book_summary(file)
    summary['book'] = summary['book'].str.split(':').str[0]
    summary.plot(x='book', y='Shannon Entropy Score',
                 kind='line', legend=False)
    plt.title('Spell Variety (Shannon Entropy Score) per Book')
    plt.xlabel('Book')
    plt.ylabel('Entropy Score')
    plt.savefig('line_plot_entropy.png', bbox_inches='tight')


def plot_book_attack_chord(file: pd.DataFrame) -> None:
    """
    Takes the file and plots a chord diagram of the
    percentage of attack and non-attack spells for
    each book, with each book's arc scaled to 100%.
    """
    share = attack_share_by_book(file)
    chord = pd.DataFrame({'Attack Spells': share,
                          'Non-Attack Spells': 100 - share})
    chord.index = chord.index.str.split(':').str[0]

    colors = {'Book 1': '#DEEBF7', 'Book 2': '#C6DBEF',
              'Book 3': '#9ECAE1', 'Book 4': '#6BAED6',
              'Book 5': '#4292C6', 'Book 6': '#2171B5',
              'Book 7': '#08519C'}
    link_colors = []
    for book in chord.index:
        link_colors.append((book, 'Attack Spells', '#FF0000'))
        link_colors.append((book, 'Non-Attack Spells', '#D3D3D3'))
    circos = Circos.chord_diagram(chord, space=5, cmap=colors,
                                  link_cmap=link_colors,
                                  label_kws=dict(size=12),
                                  link_kws=dict(ec="black",
                                                lw=0.5, direction=1))
    fig = circos.plotfig()
    fig.suptitle('Percentage of Attack vs. Non-Attack Spells by Book')
    fig.savefig('plot_book_attack_chord.png')


# RQ3
def top_char_variety(file: pd.DataFrame) -> pd.Series:
    """
    Takes the file and returns the top 10 characters who
    cast the most different spells, with their house, sorted
    from most to least.
    """
    variety = file.groupby('character')['spell'].nunique()
    sorted_variety = variety.sort_values(ascending=False)
    top_10 = sorted_variety[:10]
    top_df = top_10.reset_index(name='Unique Spells')
    house = file[['character', 'House']].drop_duplicates()
    return top_df.merge(house, on='character')


def spell_house_table(file: pd.DataFrame) -> pd.DataFrame:
    """
    Takes the file and returns a table of the 15 most common
    spells by house where each cell is how many times house cast
    that spell.
    """
    top_spells = file['spell'].value_counts()
    top_spells = top_spells[:15].index
    top_df = file[file['spell'].isin(top_spells)]
    counts = top_df.groupby(['spell', 'House']).size()
    top_df = counts.reset_index(name='Count')
    table = top_df.pivot(index='spell', columns='House', values='Count')
    return table


def plot_top_chars(file: pd.DataFrame) -> None:
    """
    Takes the file and plots a bar chart of the top 10 characters
    by number of different spells.
    """
    top = top_char_variety(file)
    sns.catplot(data=top, x='Unique Spells', y='character',
                kind='bar', hue='House', palette=colors, dodge=False)
    plt.title('Top 10 Characters by Number of Different Spells')
    plt.xlabel('Number of Different Spells')
    plt.ylabel('Character')
    plt.savefig('plot_top_chars.png', bbox_inches='tight')
    plt.close()


def spell_house_heatmap(file: pd.DataFrame) -> None:
    """
    Takes the file and plots a heatmap of how many times
    each house cast the 15 most common spells.
    """
    table = spell_house_table(file)
    plt.figure(figsize=(10, 10))
    sns.heatmap(table, annot=True, cmap='crest',
                linewidths=0.5, linecolor='lightgray')
    plt.title('Casts of the 15 Most Common Spells by House')
    plt.xlabel('House')
    plt.ylabel('Spell')
    plt.savefig('spell_house_heatmap.png', bbox_inches='tight')
    plt.close()


def main():
    file = pd.read_csv('files/rq1_merge_df.csv')
    plot_house_spell_use(file)
    attack_file = label_attack(file)
    plot_attack_share(attack_file)
    spell_counts(file)
    unique_spells(file)
    total_spells(file)
    entropy_score(file)
    attack_share_by_book(file)
    book_summary(file)
    plot_total_unique_spells(file)
    line_plot_entropy(file)
    plot_book_attack_chord(file)
    top_char_variety(file)
    spell_house_table(file)
    plot_top_chars(file)
    spell_house_heatmap(file)


if __name__ == '__main__':
    main()
