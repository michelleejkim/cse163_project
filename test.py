"""
Michelle Kim
CSE 163 AA
Test file for eda.py.
"""

import pandas as pd
import eda


SPELL_TEST_FILE = 'files/spells_test.csv'
CHARACTERS_FILE = 'files/characters_test.csv'
BOOKS_FILE = 'files/books_test.csv'


# spells.csv test
def test_spells_size(spells: pd.DataFrame) -> None:
    """
    Tests spells_size on eda.py
    """
    assert eda.spells_size(spells) == (8, 5)


def test_find_missing_spells(spells: pd.DataFrame) -> None:
    """
    Tests find_missing_spells on eda.py
    """
    missing = eda.find_missing_spells(spells).to_dict()
    assert missing == {'Name': 0, 'Incantation': 1,
                       'Type': 0, 'Effect': 0, 'Light': 4}


def test_clean_spells(spells: pd.DataFrame) -> None:
    """
    Tests clean_spells on eda.py
    """
    clean = eda.clean_spells(spells)
    assert clean.shape == (7, 2)
    assert list(clean.columns) == ['Incantation', 'Type']
    assert list(clean['Incantation']) == ['Accio', 'Expecto Patronum',
                                          'Flintifors', 'Redactum Skullus',
                                          'Alohomora', 'Avada Kedavra',
                                          'Ferula']


def test_type_summary(spells: pd.DataFrame) -> None:
    """
    Tests type_summary on eda.py
    """
    clean = eda.clean_spells(spells)
    assert eda.type_summary(clean) == {'Charm': 4, 'Transfiguration': 1,
                                       'Hex': 1, 'Counter-curse': 1,
                                       'Curse': 1, 'Healing Spell': 1,
                                       'Conjuration': 1}


# Characters.csv test
def test_characters_size(characters: pd.DataFrame) -> None:
    """
    Tests spells_size on eda.py
    """
    assert eda.characters_size(characters) == (13, 15)


def test_find_missing(characters: pd.DataFrame) -> None:
    """
    Tests find_missing on eda.py
    """
    assert eda.find_missing(characters).to_dict() == {'Id': 0, 'Name': 0,
                                                      'Gender': 0, 'Job': 0,
                                                      'House': 0, 'Wand': 9,
                                                      'Patronus': 7,
                                                      'Species': 0,
                                                      'Blood status': 1,
                                                      'Hair colour': 2,
                                                      'Eye colour': 4,
                                                      'Loyalty': 6,
                                                      'Skills': 2, 'Birth': 0,
                                                      'Death': 8}


def test_clean_characters(characters: pd.DataFrame) -> None:
    """
    Tests clean_characters on eda.py
    """
    clean = eda.clean_characters(characters)
    assert clean.shape == (13, 2)
    assert list(clean.columns) == ['Name', 'House']
    assert list(clean['Name']) == ['Michelle Eunjin Kim', 'Josie EJ Kim',
                                   'Henry Jean Jwa', 'Florencia Chung',
                                   'Zoey Jang', 'Lily Kim Jang',
                                   'Helena Jwa', 'Eden Adams', 'Lolli Sprout',
                                   'Newton Scamm', 'Ashley Kim',
                                   '(Dory) Dorie Finch Kim',
                                   'Zach Jwa']


def test_house_summary(characters: pd.DataFrame) -> None:
    """
    Tests house_summary on eda.py
    """
    assert eda.house_summary(characters).to_dict() == {'Gryffindor': 3,
                                                       'Hufflepuff': 6,
                                                       'Slytherin': 1,
                                                       'Ravenclaw': 3}


# harry_potter_books.csv
def test_books_size(books: pd.DataFrame) -> None:
    """
    Tests books_size on eda.py
    """
    assert eda.books_size(books) == (30, 3)


def test_books_missing(books: pd.DataFrame) -> None:
    """
    Tests books_missing on eda.py
    """
    assert eda.books_missing(books).to_dict() == {'text': 0,
                                                  'book': 0,
                                                  'chapter': 0}


def test_combine_chapters(books: pd.DataFrame) -> None:
    """
    Tests combine_chapters on eda.py
    """
    chapters = eda.combine_chapters(books)
    assert chapters.shape == (8, 3)
    assert list(chapters['book']) == ['Book 1', 'Book 1', 'Book 1',
                                      'Book 2', 'Book 2',
                                      'Book 3', 'Book 3', 'Book 3']


def test_chapters_per_book(books: pd.DataFrame) -> None:
    """
    Tests chapters_per_book on eda.py
    """
    chapters = eda.combine_chapters(books)
    assert eda.chapters_per_book(chapters).to_dict() == {'Book 1': 3,
                                                         'Book 2': 2,
                                                         'Book 3': 3}


def test_clean_book(books: pd.DataFrame) -> None:
    """
    Tests clean_book on eda.py
    """
    chapters = eda.clean_book(eda.combine_chapters(books))
    expected = ('Dr Scamm asked, Where is the key? '
                'Henry shrugged. He did not know. '
                'The Kim family arrived late that evening.')
    assert chapters.loc[2, 'text'] == expected


def test_split_sentences(books: pd.DataFrame) -> None:
    """
    Tests split_sentences on eda.py
    """
    chapters = eda.clean_book(eda.combine_chapters(books))
    sentences = eda.split_sentences(chapters)
    assert len(sentences) == 34
    assert sentences.loc[2, 'sentence'] == 'it was dark.'


def test_sentences_per_book(books: pd.DataFrame) -> pd.Series:
    """
    Tests the sentences_per_book on eda.py
    """
    chapters = eda.clean_book(eda.combine_chapters(books))
    sentences = eda.split_sentences(chapters)
    assert eda.sentences_per_book(sentences).to_dict() == {'Book 1': 14,
                                                           'Book 2': 7,
                                                           'Book 3': 13}


def test_add_word_num(books: pd.DataFrame) -> None:
    """
    Tests the add_word_num on eda.py
    """
    chapters = eda.clean_book(eda.combine_chapters(books))
    sentences = eda.add_word_num(eda.split_sentences(chapters))
    assert sentences.loc[2, 'word_num'] == 3
    assert sentences.loc[5, 'word_num'] == 7


# process of creating a merged dataset for rq1

def test_words_only() -> None:
    """
    Tests the words_only on eda.py
    """
    assert eda.words_only('zach cried!') == 'zach cried'
    expected = 'hello this is michelle'
    assert eda.words_only('hello? this is michelle!') == expected


def test_clean_names(characters: pd.DataFrame) -> None:
    """
    Tests the clean_names on eda.py
    """
    eda.epilogue_names = ['Eden Adams']
    eda.nicknames = {'Ashley Kim': 'Ash Kim'}
    names = eda.clean_names(eda.clean_characters(characters))

    # first name, last name
    assert names.loc[0, 'Name'] == 'Michelle Kim'

    # remove epilogue
    assert names.loc[8, 'Name'] == 'Lolli Sprout'
    # replace with nickname
    assert names.loc[10, 'Name'] == 'Ash Kim'
    # remove parantheses
    assert names.loc[11, 'Name'] == 'Dorie Kim'


def test_family_houses(characters: pd.DataFrame) -> None:
    """
    Tests family_houses on eda.py
    """
    names = eda.clean_names(eda.clean_characters(characters))
    families = eda.family_houses(names)
    assert list(families['Name']) == ['Jwa', 'Jang']
    assert list(families['House']) == ['Ravenclaw', 'Hufflepuff']


def test_find_characters(sentences: pd.DataFrame, characters: pd.DataFrame,
                         families: pd.DataFrame) -> None:
    """
    Tests find_characters on eda.py
    """
    df = eda.find_characters(sentences, characters, families)
    assert df.loc[0, 'character'] == 'Michelle Kim'
    assert df.loc[1, 'character'] == 'Jwa'
    assert df.loc[12, 'character'] == ''


def test_find_spell(sentences: pd.DataFrame, spells: pd.DataFrame) -> None:
    """
    Tests find_spell on eda.py
    """
    df = eda.find_spell(sentences, spells)
    assert df.loc[6, 'spell'] == 'alohomora'
    assert df.loc[14, 'spell'] == 'expecto patronum'


def test_spell_character_events(sentences: pd.DataFrame) -> None:
    """
    Tests spell_character_events on eda.py
    """
    df = eda.spell_character_events(sentences)
    assert df.loc[0, 'character'] == 'Michelle Kim'
    assert df.loc[14, 'character'] == 'Zoey Jang'
    assert df.loc[0, 'spell'] == 'accio'
    assert df.shape == (3, 4)


def test_merge_house(events: pd.DataFrame, chars: pd.DataFrame,
                     families: pd.DataFrame) -> None:
    """
    Tests merge_house on eda.py
    """
    df = eda.merge_house(events, chars, families)
    assert df.loc[0, 'House'] == 'Gryffindor'
    assert df.loc[14, 'House'] == 'Hufflepuff'


def test_merge_type(events: pd.DataFrame, spells: pd.DataFrame) -> None:
    """
    Tests merge_type on eda.py
    """
    df = eda.merge_type(events, spells)
    assert df.loc[0, 'Type'] == 'Charm'
    assert list(df['Type']) == ['Charm',
                                'Charm',
                                'Healing Spell, Charm, Conjuration']


# merge_house_df EDA
def test_find_summary_house(house: pd.DataFrame) -> None:
    summary = eda.find_summary_house(house)
    assert summary['House'].to_dict() == {'Gryffindor': 2, 'Ravenclaw': 6,
                                          'Hufflepuff': 6, 'Slytherin': 1}
    assert summary['book'].to_dict() == {'Book 1': 8, 'Book 2': 2, 'Book 3': 5}


def test_find_summary_type(type: pd.DataFrame) -> None:
    summary = eda.find_summary_type(type)
    assert summary['House'].to_dict() == {'Hufflepuff': 2,
                                          'Gryffindor': 1}
    spell = 'Healing Spell, Charm, Conjuration'
    assert summary['Type'].to_dict() == {'Charm': 2,
                                         spell: 1}


def main():
    spells_test = eda.load_spells(SPELL_TEST_FILE)

    test_spells_size(spells_test)
    test_find_missing_spells(spells_test)
    test_clean_spells(spells_test)
    test_type_summary(spells_test)

    characters_test = eda.load_characters(CHARACTERS_FILE)
    test_characters_size(characters_test)
    test_find_missing(characters_test)
    test_clean_characters(characters_test)
    test_house_summary(characters_test)

    books_test = eda.load_books(BOOKS_FILE)
    test_books_size(books_test)
    test_books_missing(books_test)
    test_combine_chapters(books_test)
    test_chapters_per_book(books_test)
    test_clean_book(books_test)
    test_split_sentences(books_test)
    test_sentences_per_book(books_test)
    test_add_word_num(books_test)

    test_words_only()
    test_clean_names(characters_test)
    test_family_houses(characters_test)

    chapters = eda.combine_chapters(books_test)
    cleaned = eda.clean_book(chapters)
    split = eda.split_sentences(cleaned)
    sentences = eda.add_word_num(split)
    characters = eda.clean_names(eda.clean_characters(characters_test))
    families = eda.family_houses(characters)
    spells = eda.clean_spells(spells_test)
    with_chars = eda.find_characters(sentences, characters, families)
    with_chars_spells = eda.find_spell(with_chars, spells)
    merge_house = eda.merge_house(with_chars_spells, characters, families)
    merge_house_type = eda.merge_type(merge_house, spells)

    test_find_characters(sentences, characters, families)
    test_find_spell(with_chars, spells)
    test_spell_character_events(with_chars_spells)
    test_merge_house(with_chars_spells, characters, families)
    test_merge_type(merge_house, spells)
    test_find_summary_house(merge_house)
    test_find_summary_type(merge_house_type)


if __name__ == '__main__':
    main()
