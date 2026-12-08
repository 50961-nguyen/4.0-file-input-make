## Setup
- `file_i_make.py`

## Instructions
Create a Mad Libs program that reads in a text file called `game.txt` and lets the user add their own text anywhere the word ADJECTIVE, NOUN, or VERB appears in the text file. For example `game.txt` may look like this:

```plaintext
The ADJECTIVE panda walked to the NOUN and then VERB. A nearby NOUN was
unaffected by these events.
```
The program would find these occurrences and prompt the user to replace them.

```plaintext
Enter an adjective: silly
Enter a noun: chandelier
Enter a verb: screamed
Enter a noun: pickup truck
```
The following will be the output of this code:
```plaintext
The silly panda walked to the chandelier and then screamed. A nearby pickup
truck was unaffected by these events.
```

**Hint:** 

Use the `read()` function to read the contents of the file as a string, then, as an example, if the user inputs the **noun** "chandelier", you can do:
```python
story = story.replace("NOUN", noun_entered, 1)
```

This will only replace ONE instance of NOUN found in the story with the inputted noun stored in the variable `noun_entered`.

**Hint 2:**
Be sure to actually create a file called `game.txt` in your repository folder!

## Extension: ADVERB (optional)
Once the regular task works, add ADVERB as a placeholder too. For example, this `game.txt`:

```plaintext
The silly panda walked ADVERB to the NOUN.
```
should prompt for an adverb, then a noun, and print the filled-in story.

**Note:** The extension does **not** give extra credit. The autograder gives full marks for the regular task, and completing the extension will not change your grade. It is practice that will prepare you for the lab.

