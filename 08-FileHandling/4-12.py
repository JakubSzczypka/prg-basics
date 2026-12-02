###
# Copies books from books.csv to genre-specific text files
#
import csv

GENRE_FILES = {
    'Fantasy': 'books_fantasy.txt',
    'Historical': 'books_historical.txt',
    'Romance': 'books_romance.txt',
    'Classic': 'books_classic.txt'
}

def read_books(filename):
    with open(filename, 'r', encoding='utf-8', newline='') as file:
        return list(csv.DictReader(file))

def save_books_by_genre(books, genre, target_filename):
    with open(target_filename, 'w', encoding='utf-8') as file:
        for book in books:
            if book.get('Genre') == genre:
                line = ','.join(book.values())
                file.write(line + '\n')

def main():
    books = read_books('books.csv')
    for genre, filename in GENRE_FILES.items():
        save_books_by_genre(books, genre, filename)
    print('Books have been copied to genre files.')

if __name__ == '__main__':
    main()
