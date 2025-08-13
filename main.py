from stats import num_words, num_chars, get_sorted_list
import sys

def get_path_to_book_text(path_to_book_path):
    with open(path_to_book_path, 'r') as file:
        return file.read()

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path_to_book_path = sys.argv[1]
    text = get_path_to_book_text(path_to_book_path)
    nwords = num_words(text) 
    char_count = num_chars(text)
    sorted_list = get_sorted_list(char_count)

    print("============ path_to_bookBOT ============")
    print(f"Analyzing path_to_book found at {path_to_book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {nwords} total words")
    print("--------- Character Count -------")
    for item in sorted_list:
        if item["char"].isalpha():
            print(f"{item['char']}: {item['count']}")
    print("============= END ===============")

main()