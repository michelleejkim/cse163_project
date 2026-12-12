"""
Michelle Kim
CSE 163 AA
Test file for analysis.py.
"""

import pandas as pd
import analysis

TEST_FILE = 'files/test_file.csv'


# RQ1
def test_label_attack(file: pd.DataFrame) -> None:
    """
    Tests label_attack on analysis.py
    """
    labeled = analysis.label_attack(file)
    assert labeled.loc[0, 'Attack Type'] == 'Non-Attack'
    assert (labeled['Attack Type'] == 'Attack').sum() == 4


# RQ2
def test_spell_counts(file: pd.DataFrame) -> None:
    """
    Tests spell_counts on analysis.py
    """
    counts = analysis.spell_counts(file)
    assert counts[("Book 1: Philosopher's Stone", 'accio')] == 2
    assert counts[("Book 5: Order of the Phoenix", 'lumos')] == 1


def test_unique_spells(file: pd.DataFrame) -> None:
    """
    Tests unique_spells on analysis.py
    """
    unique = analysis.unique_spells(file)
    assert unique["Book 1: Philosopher's Stone"] == 2
    assert unique["Book 4: Goblet of Fire"] == 3


def test_total_spells(file: pd.DataFrame) -> None:
    """
    Tests total_spells on analysis.py
    """
    total = analysis.total_spells(file)
    assert total["Book 1: Philosopher's Stone"] == 3
    assert total["Book 2: Chamber of Secrets"] == 2
    assert total.sum() == 12


def test_spell_proportions(file: pd.DataFrame) -> None:
    """
    Tests spell_proportions on analysis.py
    """
    proportions = analysis.spell_proportions(file)
    assert proportions[('Book 4: Goblet of Fire', 'legilimens')] == 0.5
    assert proportions[('Book 2: Chamber of Secrets', 'accio')] == 0.5


def test_entropy_score(file: pd.DataFrame) -> None:
    """
    Tests entropy_score on analysis.py
    """
    entropy = analysis.entropy_score(file)
    assert entropy['Book 5: Order of the Phoenix'] == 1.0
    assert entropy["Book 3: Prisoner of Azkaban"] == 0


def test_attack_share_by_book(file: pd.DataFrame) -> None:
    """
    Tests attack_share_by_book on analysis.py
    """
    share = analysis.attack_share_by_book(file)
    assert share["Book 1: Philosopher's Stone"] == 0
    assert share["Book 3: Prisoner of Azkaban"] == 100
    assert share["Book 4: Goblet of Fire"] == 25


def test_book_summary(file: pd.DataFrame) -> None:
    """
    Tests book_summary on analysis.py
    """
    summary = analysis.book_summary(file)
    assert summary.shape == (5, 5)
    assert summary.loc[3, 'Total Spells'] == 4
    assert summary.loc[3, 'Unique Spells'] == 3
    assert summary.loc[3, 'Attack Share'] == 25


# RQ3
def test_top_char_variety(file: pd.DataFrame) -> None:
    """
    Tests top_char_variety on analysis.py
    """
    top = analysis.top_char_variety(file)
    assert top.loc[0, 'character'] == 'Michelle Kim'
    assert top.loc[0, 'House'] == 'Gryffindor'


def test_spell_house_table(file: pd.DataFrame) -> None:
    """
    Tests spell_house_table on analysis.py
    """
    table = analysis.spell_house_table(file)
    assert table.loc['accio', 'Gryffindor'] == 2
    assert table.loc['accio', 'Slytherin'] == 1


def main():
    file = pd.read_csv(TEST_FILE)
    test_label_attack(file)
    test_spell_counts(file)
    test_total_spells(file)
    test_spell_proportions(file)
    test_attack_share_by_book(file)
    test_book_summary(file)
    test_top_char_variety(file)
    test_spell_house_table(file)


if __name__ == '__main__':
    main()
