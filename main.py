import sys
from stats import count_words, count_characters, sort_characters


def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()


def print_report(num_words, sorted_chars, book_path):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")

    for item in sorted_chars:
        char = item["char"]
        count = item["num"]

        if item["char"].isalpha():
            print(f"{item['char']}: {item['num']}")

    print("============= END ===============")


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
        
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)

    num_words = count_words(book_text)
    char_counts = count_characters(book_text)

    sorted_chars = sort_characters(char_counts)

    print_report(num_words, sorted_chars, book_path)


main()