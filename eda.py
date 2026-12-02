"""
Michelle Kim
CSE 163 AA
Exploratory data anlaysis for the Harry Potter Spells, 
Characters and Books Dataset. 
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import re

###EDA for Spells.csv 

def load_spells(path: str) -> pd.DataFrame:
    """
    Reads the spell file adn treats unknown as missing values.
    """
    spells = pd.read_csv(path, sep=';', na_values = ['Unknown'])
    return spells

#How large is your dataset?
def spells_size(spells: pd.DataFrame) -> tuple[int, int]:
    """
    Returns the number of rows and columns and the column names.
    """
    return spells.shape

#Does your dataset have any missing data?
def find_missing_spells(spells: pd.DataFrame) -> pd.Series:
    """
    Returns the number of missing values in each column
    """
    missing_per_column = spells.isnull().sum()
    return missing_per_column

#What are the variables of interest for your research questions?
def clean_spells(spells: pd.DataFrame) -> pd.DataFrame:
    """
    Returns the spells with incantation without missing values
    and drops columns like name, effect and light. 
    """
    clean_incantation = spells['Incantation'].notnull()
    spells = spells[clean_incantation]
    spells = spells.drop(columns= ['Name', 'Effect', 'Light'])
    return spells

#Give a summary of each variable of interest.
def type_summary(spells: pd.DataFrame) -> dict[str, int]:
    """
    Returns a dictionary counting each spell type.
    Spells with more than one type is counted once for each type.
    """
    counts = {}
    for types in spells['Type'].str.split(','):
        for type in types:
            type = type.strip()
            if type not in counts:
                counts[type] = 0
            counts[type]+= 1
    return counts

#Create at least 2 visualizations
def bar_plot_type_counts(spells: pd.DataFrame) -> None:
    """
    Creates a bar plot of number of spells of each type.
    """
    counts = type_summary(spells)
    counts_df = pd.DataFrame({'Type': list(counts.keys()),
                              'Count':list(counts.values())})
    sns.catplot(data = counts_df, x='Count', y='Type', kind='bar')
    plt.title('Types of Spells in Harry Potter')
    plt.xlabel('Counts')
    plt.ylabel('Types')
    plt.savefig('bar_plot_type_counts.png', bbox_inches='tight')
    plt.close()

def pie_plot_type_counts(spells: pd.DataFrame) -> None:
    """
    Creates a pie plot comparing the number of attack spells
    and non-attack spells. 
    """
    counts = type_summary(spells)
    attack_types = ['curse', 'hex', 'jinx', 'dark charm', 'dark arts']
    attack = 0
    non_attack = 0
    for spell_type, count in counts.items():
        if spell_type.lower() in attack_types:
            attack += count
        else:
            non_attack += count

    labels = ['Attack', 'Non-attack']
    sizes = [attack, non_attack]

    fig, ax = plt.subplots()
    ax.pie(sizes, labels=labels)
    ax.set_title("Attack Spells vs. Non-attack Spells")
    fig.savefig('pie_plot_type_counts.png', bbox_inches='tight')
    plt.close(fig)

###EDA for Characters.csv
def load_characters (path: str) -> pd.DataFrame:
    """
    Reads the characters file and treats unknown as missing values.
    """
    characters = pd.read_csv(path, sep=';', na_values = ['Unknown'])
    return characters

#How large is your dataset?
def characters_size(characters: pd.DataFrame) -> tuple[int, int]:
    """
    Returns the number of rows and columns and the column names.
    """
    return characters.shape


#Does your dataset have any missing data?
def find_missing(characters: pd.DataFrame) -> pd.Series:
    """
    Returns the number of missing values in each column.
    """
    missing_per_column = characters.isnull().sum()
    return missing_per_column

#Clean the data
def clean_characters(characters: pd.DataFrame) -> pd.DataFrame:
    """
    Returns the clean characters data with only name and house column.
    """
    return characters[['Name', 'House']]

def house_summary(characters: pd.DataFrame) -> pd.Series:
    #print(characters['House'].value_counts())
    """
    Returns the character counts of each house.
    """
    return characters['House'].value_counts()

def bar_plot_house_counts(characters: pd.DataFrame) -> None:
    """
    Creates the bar plot with the number of characters in
    each house.
    """
    counts = house_summary(characters)
    counts_df = pd.DataFrame({'House': counts.index,
                              'Count': counts.values})
    sns.catplot(data = counts_df, x='Count', y='House', kind='bar')
    plt.title('Number of Characters in Each House')
    plt.xlabel('Count')
    plt.ylabel('House')
    plt.savefig('bar_plot_house_counts.png', bbox_inches='tight')
    plt.close()

def plot_shared_name(characters: pd.DataFrame) -> None:
    """
    Creates a bar plot with last names that are
    shared more than once.
    """
    name = characters['Name'].str.split()
    last_name = name.str[-1]
    counts = last_name.value_counts()
    shared = counts[counts > 1]
    shared_df = pd.DataFrame({'Last name': shared.index,
                              'Count': shared.values})

    sns.catplot(data = shared_df, x='Count', y='Last name', kind='bar')
    plt.title('Last Names Shared More Than One Character')
    plt.xlabel('Number of Characters')
    plt.ylabel('Last name')
    plt.savefig('plot_shared_name.png', bbox_inches='tight')
    plt.close()
    
###EDA for harry_potter_books.csv
def load_books(path: str) -> pd.DataFrame:
    """
    Reads the book file.
    """
    books = pd.read_csv(path)
    return books

def books_size(books: pd.DataFrame) -> None:
    """
    Returns the number of rows and columns and the column names.
    """
    return books.shape

def books_missing(books: pd.DataFrame) -> None:
    """
    Returns the number of missing values in each column.
    """
    return books.isnull().sum()

def combine_chapters(books: pd.DataFrame) -> pd.DataFrame:
    """
    Returns a table with one row per chapter, where all the paragraph in the same
    chapter are joined into one text. Text are kept in the order they appear in the books.
    """
    chapters = books.groupby(['book', 'chapter'], sort=False)['text'].apply(' '.join)
    chapters = chapters.reset_index()
    return chapters

def chapters_per_book(chapters: pd.DataFrame) -> pd.Series:
    """
    Returns the number of chapters in each book
    """
    return chapters['book'].value_counts()

def clean_book(chapters: pd.DataFrame) -> pd.DataFrame:
    """
    Returns a copy of the chapters with the text cleaned for 
    sentence splitting, removing the period after Mr, Mrs,
    Dr so they are not treated as end of the sentence.
    Replaces (') with space and replace
    repeated spaces into one.
    """
    text = chapters['text']
    text = text.str.replace('Mr.', 'Mr')
    text = text.str.replace('Mrs.', 'Mrs')
    text = text.str.replace('Dr.', 'Dr')
    text = text.str.replace("`", ' ')
    chapters['text'] = text.str.split().str.join(' ')
    return chapters

def split_sentences(chapters: pd.DataFrame) -> pd.DataFrame:
    """
    Returns a table with one row per sentence, with columns
    book, chapter, sentence_num and sentence. Text is split
    after (.,!,?) followed by a space and each sentence is
    lowercased.
    """
    rows = []
    for i in range(len(chapters)):
        book = chapters['book'].iloc[i]
        chapter = chapters['chapter'].iloc[i]
        text = chapters['text'].iloc[i]
        parts = re.split(r'(?<=[.!?])\s+', text) 
        for n in range(len(parts)):
            rows.append({'book': book, 'chapter': chapter, 'sentence_num': n, 'sentence': parts[n]})
        #print(sentences)

        sentences = pd.DataFrame(rows)
        sentences['sentence'] = sentences['sentence'].str.lower()
    return sentences

def sentences_per_book(sentences: pd.DataFrame) -> pd.Series:
    """
    Returns the number of sentences in each book
    """
    #print(sentences.groupby('book')['sentence'].count())
    return sentences.groupby('book')['sentence'].count()

def add_word_num(sentences: pd.DataFrame) -> pd.DataFrame:
    """
    Returns the table with added number of words. 
    """
    sentences['word_num'] = sentences['sentence'].str.split().str.len()
    return sentences

def bar_plot_sentences_per_book(sentences: pd.DataFrame) -> None:
    """
    Creates a bar plot of number of sentences per book.
    """
    counts = sentences_per_book(sentences)
    sentences_df = pd.DataFrame({'Book': counts.index,
                                'Number of Lines': counts.values})
    sns.catplot(data = sentences_df, x='Number of Lines', y='Book', kind='bar')
    plt.title('Number of sentences per book')
    plt.xlabel('Number of Sentences')
    plt.ylabel('Book')
    plt.savefig('bar_plot_sentences_per_book.png', bbox_inches='tight')
    plt.close()

def line_plot_avg_words(sentences: pd.DataFrame) -> None:
    """
    Creates a line plot comparing the average sentence length in each book.
    """
    line_avg = sentences.groupby('book')['word_num'].mean()
    average_df = pd.DataFrame({'Book': line_avg.index.str.split(':').str[0],
                              'Average words': line_avg.values})
    plt.figure(figsize=(10,5))
    plt.plot(average_df['Book'], average_df['Average words'])
    plt.title('Average sentence length in each book')
    plt.xlabel('Book')
    plt.ylabel('Average words per sentence')
    plt.savefig('line_plot_avg_words.png', bbox_inches='tight')
    plt.close()


### process of creating a merged dataset for rq1
def words_only(sentence: str) -> str:
    """
    Replaces ,!?. with spaces and returns a sentence with repeated spaces removed.
    """
    for mark in [',', '!', '?', '.', '`', ]:
        sentence = sentence.replace(mark, ' ')
    return ' '.join(sentence.split())

epilogue_names = ["Albus Severus Potter", "James Sirius Potter" , "Rose Granger-Weasley"]
nicknames = {'Ronald Weasley': 'Ron Weasley',
             'Ginevra Weasley': 'Ginny Weasley',
             'William Weasley': 'Bill Weasley',
             'Tom Riddle': 'Voldemort'}

def clean_names(characters: pd.DataFrame) -> pd.DataFrame:
    """
    Returns a copy of the characters with their names cleaned
    for matching in the book text. It drops characters with no house,
    characters in epilogue and removes anything in parantheses,
    shortens each name to have
    only its first and last name and replaces names with nicknames.
    """
    chars = characters.copy()
    chars = chars[chars['House'].notna()]
    for name in epilogue_names: 
        chars = chars[chars['Name']!= name]

    for i in chars.index:
        name = re.sub(r'\([^)]*\)', '', chars.loc[i, 'Name'])
        words = name.split()
        if len(words) > 1:
            chars.loc[i, 'Name'] = words[0] + ' ' + words [-1]

    for i in chars.index:
        if chars.loc[i, 'Name'] in nicknames:
            chars.loc[i, 'Name'] = nicknames[chars.loc[i, 'Name']]
    return chars

def family_houses(characters: pd.DataFrame) -> pd.DataFrame:
    """
    Returns a table of shared last names where the characters are all in the same house.
    """
    shared_family = {}
    chars = characters.copy()
    chars['Name'] = chars['Name'].str.split().str[-1]
    counts = chars['Name'].value_counts()
    for last_name in counts.index:
        if counts[last_name] > 1:
            family = chars[chars['Name'] == last_name]
            houses = family['House'].unique()
            if len(houses) == 1:
                shared_family[last_name] = houses[0]
    return pd.DataFrame({'Name': shared_family.keys(),
                         'House': shared_family.values()})

def find_characters(sentences: pd.DataFrame, characters: pd.DataFrame,
                    families: pd.DataFrame) -> pd.DataFrame:
    """
    Returns a table that adds a 'characters' column to sentences where character appears.
    """
    sentences = sentences.copy()
    sentences['character'] = ''
    sentences = sentences.drop(columns=['sentence_num', 'word_num'])
    family_names = list(families['Name'].str.lower())
    for i in sentences.index:
        words = words_only(sentences.loc[i, 'sentence']).split()
        names_found = []
        for name in characters['Name']:
            parts = name.lower().split()
            for part in parts:
                if part in words:
                    if part in family_names:
                        match = part.capitalize()
                    else:
                        match = name
                    if match not in names_found:
                        names_found.append(match)
        sentences.loc[i, 'character'] = ', '.join(names_found)
    return sentences

def find_spell(sentences: pd.DataFrame, spells: pd.DataFrame) -> pd.DataFrame:
    """
    Returns a table that adds a 'spell' column to sentences where spell appears.
    """
    sentences = sentences.copy()
    sentences['spell'] = ''
    incantations = list(spells['Incantation'].str.lower().str.strip())
    for i in sentences.index:
        words = ' ' + words_only(sentences.loc[i, 'sentence']) + ' '
        spell_found = []
        for spell in incantations:
            if ' ' + spell + ' ' in words:
                if spell not in spell_found:
                    spell_found.append(spell)
        sentences.loc[i, 'spell'] = ', '.join(spell_found)
    return sentences

def spell_character_events(sentences: pd.DataFrame) -> pd.DataFrame:
    """
    Returns a table that only keep rows that has data in both spell and character column.
    """
    events = sentences[sentences['spell'] != '']
    events = events[events['character'] != '']
    events = events[events['character'].str.contains(',') == False]
    return events[['book', 'sentence', 'character', 'spell']]

        
def merge_house(events: pd.DataFrame, chars: pd.DataFrame,
             families: pd.DataFrame) -> pd.DataFrame:
    """
    Returns a merged table that adds the house column. 
    """
    all_names = pd.concat([chars, families])
    merged_df = events.merge(all_names, left_on ='character', right_on = 'Name')
    merged_df = merged_df.drop(columns=['Name'])
    return merged_df

def merge_type(events: pd.DataFrame, spells: pd.DataFrame) -> pd.DataFrame:
    """
    Returns a merged table that adds the type column. 
    """
    spells['Incantation'] = spells['Incantation'].str.lower()
    merged_df = events.merge(spells, left_on='spell', right_on='Incantation')
    merged_df = merged_df.drop(columns=['Incantation'])
    return merged_df
    

### merge_house_df EDA
def load_houses(path: str) -> pd.DataFrame:
    """
    Reads the merged_house_df file.
    """
    houses = pd.read_csv(path)
    return houses

def merge_house_size(house: pd.DataFrame) -> pd.Series:
    """
    Returns the number of rows and columns.
    """
    return house.shape

def find_missing_col(house: pd.DataFrame) -> pd.Series:
    """
    Returns the number of missing values in each column.
    """
    missing_per_column = house.isnull().sum()
    return missing_per_column

def find_summary_house(house: pd.DataFrame) -> None:
    """
    Returns the summary of counts in each column.
    """
    summary = {}
    for col in house.columns:
        summary[col] = house[col].value_counts()
    return summary

def bar_plot_spell_house(house: pd.DataFrame) -> None:
    """
    Creates a bar plot that counts and compares the number of
    spell events by house.
    """
    sns.countplot(data=house, x='House')
    plt.title("Number of spell events by house")
    plt.xlabel('House')
    plt.ylabel('Number of spell events')
    plt.savefig('spell_events_by_house.png', bbox_inches='tight')
    plt.close()

def bar_plot_top_char(house: pd.DataFrame) -> None:
    """
    Creates a bar plot of top 10 characters
    with most spell events and it is color coded
    by their house.
    """
    top_names = house['character'].value_counts().head(10).index
    keep = []
    for name in house['character']:
        keep.append(name in top_names)
    top = house[keep]
    sns.countplot(data=top, y='character', hue='House',
                  order=top_names)
    plt.title("Top 10 characters with number of spell events")
    plt.xlabel('Number of spell events')
    plt.ylabel('Character')
    plt.legend(title='House')
    plt.savefig('bar_plot_top_char.png', bbox_inches='tight')
    plt.close()

### merge_type_df EDA
def load_types(path: str) -> pd.DataFrame:
    """
    Reads the merged_types_df file.
    """
    types = pd.read_csv(path)
    return types

def merge_types_size(type: pd.DataFrame) -> None:
    """
    Returns the number of rows and columns.
    """
    return type.shape

def find_missing_type(type: pd.DataFrame) -> None:
    """
    Returns the number of missing values in each column.
    """
    missing_per_column = type.isnull().sum()
    return missing_per_column

def find_summary_type(type: pd.DataFrame) -> None:
    """
    Returns the summary of counts in each column.
    """
    summary = {}
    for col in type.columns:
        summary[col] = type[col].value_counts()
    return summary

def plot_attack_counts(type: pd.DataFrame) -> None:
    """
    Creates a grouped bar chart comparing number of attack
    & non-attack spell events by each house.
    """
    attack_types = ['Curse', 'Hex', 'Jinx', 'Dark charm', 'Dark Arts']
    categories = []
    for spell_type in type['Type']:
        if spell_type.strip() in attack_types:
            categories.append('Attack')
        else:
            categories.append('Non-attack')
    type['Category'] = categories

    sns.countplot(data=type, x='House', hue='Category')
    plt.title("Attack & Non-attack spell events by house")
    plt.xlabel('House')
    plt.ylabel('Number of spell events')
    plt.legend(title='Category')
    plt.savefig('plot_attack_counts.png', bbox_inches='tight')
    plt.close()

def bar_plot_events_book(type: pd.DataFrame) -> None:
    """
    Creates a bar plot comparing the counts of spell events
    per book. 
    """
    book_order = sorted(type['book'].unique())
    sns.countplot(data=type, y='book', order=book_order)
    plt.title('Spell events per book')
    plt.xlabel('Number of spell events')
    plt.ylabel('Book')
    plt.savefig('bar_plot_events_per_book.png', bbox_inches='tight')
    plt.close()


def main():
    spells = load_spells('files/Spells.csv')
    print(spells_size(spells))
    find_missing_spells(spells)
    spells_df = clean_spells(spells)
    type_summary(clean_spells(spells))
    bar_plot_type_counts(clean_spells(spells))
    pie_plot_type_counts(clean_spells(spells))

    characters = load_characters('files/Characters.csv')
    characters_size(characters)
    find_missing(characters)
    characters = clean_characters(characters)
    house_summary(characters)
    bar_plot_house_counts(clean_characters(characters))
    plot_shared_name(clean_characters(characters))

    books = load_books('files/harry_potter_books.csv')
    books_size(books)
    books_missing(books)
    print(combine_chapters(books))
    chapters = combine_chapters(books)
    print(chapters_per_book(chapters))
    chapters = clean_book(chapters)
    sentences = split_sentences(chapters)
    sentences_per_book(sentences)
    bar_plot_sentences_per_book(sentences)
    words_and_sentences_df = add_word_num(sentences)
    line_plot_avg_words(words_and_sentences_df)

    clean_names_df = clean_names(characters)
    family_names_df = family_houses(clean_names_df)
    characters_df = find_characters(sentences, clean_names_df, family_names_df)
    spells_characters_df = find_spell(characters_df, spells_df)
    clean_spells_char_df = (spell_character_events(spells_characters_df))
    merge_house_df = merge_house(clean_spells_char_df, clean_names_df, family_names_df)
    merge_type_df = merge_type(merge_house_df, spells_df)

    #merge_house_df.to_csv('merge_house_df.csv', index=False)
    #merge_type_df.to_csv('merge_type_df.csv', index=False)

    final_merge_house = load_houses('files/merge_house_df.csv')
    merge_house_size(final_merge_house)
    find_missing_col(final_merge_house)
    find_summary_house(final_merge_house)
    bar_plot_spell_house(final_merge_house)
    bar_plot_top_char(final_merge_house)

    final_type_house = load_types('files/merge_type_df.csv')
    merge_types_size(final_type_house)
    find_missing_type(final_type_house)
    find_summary_type(final_type_house)
    plot_attack_counts(final_type_house)
    bar_plot_events_book(final_type_house)


if __name__ == '__main__':
    main()
