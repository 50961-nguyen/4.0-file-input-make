"""
#TODO: fill this out as usual
"""

def next_placeholder(story:str) -> str|None:
    """
    Find the first placeholder in the story.

    Parameters:
        story (str): the text to search, which may contain ADJECTIVE, NOUN, and VERB (ADVERB for the extension)

    Returns:
        str: the placeholder that appears first in story, or "" if there are none left.
    
    Use the helper function in main() like this:
            word = next_placeholder(story)
            while word != "":
                # ask the user for a word that matches word, then replace one copy of it in story
                word = next_placeholder(story)
    """
    # TODO: return the placeholder that appears first in story, or "" if none are left
    return ""


def main():
    with open("game.txt", "r") as f_in:
        story = f_in.read()

    # TODO: use the helper function replace the words from the game.txt file with your prompts

    print(story)


if __name__ == "__main__":
    main()
