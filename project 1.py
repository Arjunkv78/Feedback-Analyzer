

from typing import Dict, List, Tuple

# ---------------------------
# ---------------------------
feedback_data: Dict[str, List] = {
    'S_No': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Name': ['Ravi', 'Meera', 'Sam', 'Anu', 'Raj', 'Divya', 'Arjun', 'Kiran', 'Leela', 'Nisha'],
    'Feedback': [
        ' Very GOOD Service!!!',
        'poor support, not happy ',
        'GREAT experience! will come again.',
        'okay okay...',
        ' not BAD',
        'Excellent care, excellent staff!',
        'good food and good ambience!',
        'Poor response and poor handling of issue',
        'Satisfied. But could be better.',
        'Good support... quick service.'
    ],
    'Rating': [5, 2, 5, 3, 2, 5, 4, 1, 3, 4]
}

# ---------------------------
# ---------------------------

def clean_text(text: str) -> str:
    """Clean feedback text by removing punctuation (., , , !, ?),
    collapsing multiple spaces, stripping, and lowercasing.
    """
    if text is None:
        return ''

    # Replace specified punctuation with spaces so words don't merge
    for ch in ['.', ',', '!', '?']:
        text = text.replace(ch, ' ')

    # Remove leading/trailing spaces and collapse internal multiple spaces
    # Also lowercase
    text = ' '.join(text.strip().lower().split())
    return text


def print_feedback_table(data: Dict[str, List]) -> None:
    """Pretty-print the feedback dictionary as a table."""
    rows = list(zip(data['S_No'], data['Name'], data['Feedback'], data['Rating']))

    # Compute dynamic column widths
    s_w = max(len('S_No'), max(len(str(r[0])) for r in rows))
    n_w = max(len('Name'), max(len(str(r[1])) for r in rows))
    f_w = max(len('Feedback'), max(len(str(r[2])) for r in rows))
    r_w = max(len('Rating'), max(len(str(r[3])) for r in rows))

    header = f"{ 'S_No'.ljust(s_w) }  { 'Name'.ljust(n_w) }  { 'Feedback'.ljust(f_w) }  { 'Rating'.rjust(r_w) }"
    sep = '-' * len(header)
    print(sep)
    print(header)
    print(sep)
    for s_no, name, fb, rating in rows:
        print(f"{str(s_no).ljust(s_w)}  {name.ljust(n_w)}  {fb.ljust(f_w)}  {str(rating).rjust(r_w)}")
    print(sep)


# ---------------------------------
# ---------------------------------

def add_more_feedbacks(data: Dict[str, List]) -> None:
    """Ask the user how many feedbacks to add, then collect Name, Feedback, Rating.
    Appends to the existing dictionary and auto-increments S_No.
    """
    while True:
        try:
            count_str = input("How many more feedbacks would you like to add? (enter 0 to skip): ").strip()
            if count_str == '':
                print("Please enter a number (0 or more).")
                continue
            to_add = int(count_str)
            if to_add < 0:
                print("Please enter a non-negative integer.")
                continue
            break
        except ValueError:
            print("Invalid number. Try again.")

    if to_add == 0:
        print("No new feedbacks will be added.\n")
        return

    next_s_no = max(data['S_No']) + 1 if data['S_No'] else 1

    for i in range(to_add):
        print(f"\nEntering feedback {i+1} of {to_add}:")

        # Name input
        while True:
            name = input("  Name: ").strip()
            if name:
                break
            print("  Name cannot be empty. Please try again.")

        # Feedback input
        while True:
            fb = input("  Written Feedback: ").strip()
            if fb:
                break
            print("  Feedback cannot be empty. Please try again.")

        # Rating input with validation 1-5
        while True:
            rating_str = input("  Rating (1-5): ").strip()
            try:
                rating = int(rating_str)
                if 1 <= rating <= 5:
                    break
                else:
                    print("  Rating must be an integer between 1 and 5.")
            except ValueError:
                print("  Please enter a valid integer (1-5).")

        # Append to dictionary
        data['S_No'].append(next_s_no)
        data['Name'].append(name)
        data['Feedback'].append(fb)
        data['Rating'].append(rating)

        next_s_no += 1

    print(f"\nAdded {to_add} new feedback(s).\n")


# ---------------------------
# ---------------------------

def clean_all_feedbacks(data: Dict[str, List]) -> None:
    data['Feedback'] = [clean_text(fb) for fb in data['Feedback']]


# ----------------------------------
# ----------------------------------

def count_word_in_feedbacks(data: Dict[str, List], word: str) -> int:
    """Return how many feedback entries contain the given word (case-insensitive).
    Uses whole-word match on cleaned feedbacks.
    """
    target = word.strip().lower()
    count = 0
    for fb in data['Feedback']:
        words = set(fb.split())
        if target in words:
            count += 1
    return count


# ----------------------------------
# ----------------------------------

def average_rating(data: Dict[str, List]) -> float:
    return sum(data['Rating']) / len(data['Rating']) if data['Rating'] else 0.0


def longest_feedback_by_wordcount(data: Dict[str, List]) -> Tuple[int, str, str, int]:
    """Return (S_No, Name, Feedback, word_count) for the feedback with the most words."""
    max_idx = 0
    max_words = -1
    for i, fb in enumerate(data['Feedback']):
        wc = len(fb.split())
        if wc > max_words:
            max_words = wc
            max_idx = i
    return data['S_No'][max_idx], data['Name'][max_idx], data['Feedback'][max_idx], max_words


def unique_words_across_feedbacks(data: Dict[str, List]) -> List[str]:
    unique = set()
    for fb in data['Feedback']:
        unique.update(fb.split())
    return sorted(unique)


def print_sorted_by_rating(data: Dict[str, List]) -> None:
    """(Optional) Print feedbacks sorted by rating (high → low) using zip() and sorted()."""
    combined = list(zip(data['S_No'], data['Name'], data['Feedback'], data['Rating']))
    combined_sorted = sorted(combined, key=lambda x: x[3], reverse=True)

    # Compute column widths for nice formatting
    s_w = max(len('S_No'), max(len(str(r[0])) for r in combined_sorted))
    n_w = max(len('Name'), max(len(str(r[1])) for r in combined_sorted))
    f_w = max(len('Feedback'), max(len(str(r[2])) for r in combined_sorted))
    r_w = max(len('Rating'), max(len(str(r[3])) for r in combined_sorted))

    print("\nSorted by Rating (high → low):")
    header = f"{ 'S_No'.ljust(s_w) }  { 'Name'.ljust(n_w) }  { 'Feedback'.ljust(f_w) }  { 'Rating'.rjust(r_w) }"
    sep = '-' * len(header)
    print(sep)
    print(header)
    print(sep)
    for s_no, name, fb, rating in combined_sorted:
        print(f"{str(s_no).ljust(s_w)}  {name.ljust(n_w)}  {fb.ljust(f_w)}  {str(rating).rjust(r_w)}")
    print(sep)


# ---------------------------
# ---------------------------

def main() -> None:
    print("\n=== Survey Feedback Analyzer ===\n")

    # Step 2: Ask user to add more feedbacks (optional)
    add_more_feedbacks(feedback_data)

    # Step 3: Clean all feedback texts
    print("Cleaning feedback texts ...")
    clean_all_feedbacks(feedback_data)
    print("Cleaning done.\n")

    # Step 4: Word count insights
    for probe in ["good", "poor", "excellent"]:
        c = count_word_in_feedbacks(feedback_data, probe)
        print(f"Feedbacks containing '{probe}': {c}")
    print()

    # Step 5: Final Summary & Insights
    print("Final cleaned feedback data (dictionary as table):")
    print_feedback_table(feedback_data)

    avg = average_rating(feedback_data)
    print(f"Average rating from all feedbacks: {avg:.2f}")

    s_no, name, fb, wc = longest_feedback_by_wordcount(feedback_data)
    print("\nFeedback with the longest comment (by word count):")
    print(f"  S_No: {s_no}\n  Name: {name}\n  Word Count: {wc}\n  Feedback: {fb}")

    uniq = unique_words_across_feedbacks(feedback_data)
    print(f"\nUnique words across all feedbacks ({len(uniq)} total):")
    print(uniq)

    # Optional: Sorted by rating (highest to lowest)
    print_sorted_by_rating(feedback_data)


if __name__ == "__main__":
    main()
