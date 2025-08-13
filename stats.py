def num_words(text):
    words = text.split()
    return len(words)
    
def num_chars(text):
    char_count = {}
    for char in text:
        if char.lower() not in char_count:
            char_count[char.lower()] = 1
        else:
            char_count[char.lower()] += 1
    return char_count

def get_sorted_list(char_dict):
    all_dicts = []
    for char in char_dict:
        all_dicts.append({"char": char, "count": char_dict[char]})
    all_dicts.sort(key=lambda x: x["count"], reverse=True)
    return all_dicts
