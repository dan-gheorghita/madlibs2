# MadLibs2.py

This Python script implements a **Mad Libs-style word substitution game**. Here's what it does:

**Purpose:**  
Reads a template file (`blueprint.txt`) containing placeholders (`ADJECTIVE`, `NOUN`, `ADVERB`, `VERB`), prompts the user to fill each one with an appropriate word, and generates a completed story.

**How it works:**
1. Opens and reads `blueprint.txt` into a string.
2. Scans the text character-by-character to identify individual words (delimited by spaces, punctuation, tabs, or newlines).
3. If a word matches one of the target parts of speech:
   - Asks the user for a replacement using `pyinputplus`.
   - Uses the article "an" for `ADJECTIVE` and `ADVERB`, and "a" for `NOUN` and `VERB`.
   - Replaces only the first occurrence of that placeholder in the text.
4. After processing all placeholders, prints the final story to the console.
5. Writes the completed text to `generated.txt` and closes both files.

**Dependencies:**  
Requires the third-party `pyinputplus` library for robust input handling.

**Input:** `blueprint.txt` — a text file with embedded part-of-speech placeholders.  
**Output:** Console display + `generated.txt` — the user-filled story.