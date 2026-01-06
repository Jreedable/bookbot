def get_book_text(file_path):
    with open(file_path) as file:
        book_text = file.read()
    return book_text

def word_count(text_file):
    split_text = text_file.split()
    word_count = len(split_text)
    return word_count

def letter_count(text_file):
    #convert to lower case
    lowercase_text = text_file.lower()
    letter_counts = dict()

    #populate the dictionary with the lowercase letters and an int to count them set to 0
    current_letter = ord("a")
    loop_count = 0
    for x in range(26):
        letter_counts[chr(current_letter + loop_count)] = 0
        loop_count += 1


    for character in lowercase_text:
        if character in letter_counts:
            x = letter_counts[character] + 1
            letter_counts[character] = x
    return letter_counts

def format_dict(letter_count_dict):
    formatted_dict = []
    for letter in letter_count_dict:
        formatted_dict.append(({"char":letter, "num":letter_count_dict[letter]}))
    return formatted_dict
    
def sort_on_num(item):
    return item["num"]

def sorted_letter_counts(letter_counts):
    sorted_letter_counts = format_dict(letter_counts)
    sorted_letter_counts.sort(reverse = True, key = sort_on_num)
    return sorted_letter_counts

def letter_counts_formatted(sorted_letter_counts):
    for x in sorted_letter_counts:
        report_line = x["char"] + ": " + str(x["num"])
        print(report_line)

def print_report(book_file_path):
    print("============ BOOKBOT ============")
    print("Analyzing book found at " + book_file_path)
    print("----------- Word Count ----------")
    total_words = word_count(get_book_text(book_file_path))
    print("Found " + str(total_words) + " total words")
    print("--------- Character Count -------")
    unsorted_letter_counts = letter_count(get_book_text(book_file_path))
    unformatted_letter_counts = sorted_letter_counts(unsorted_letter_counts)
    letter_counts_formatted(unformatted_letter_counts)
    print("============= END ===============")




