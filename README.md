# Tiny-LLM
# Tiny-LLM

A small character-level language model in plain Python. It reads a short text, counts which character follows which, turns the counts into chances, and rolls dice to write new text.

This README is the log of the project: the concept, the key words, the code, and what happened in each session.

## Concept: what a language model does

A language model predicts the next piece of text. Given "the cat sat on the", it estimates how likely each next word is: "mat" is likely, "moon" is not. A chatbot is this prediction repeated in a loop: predict one piece, add it to the text, predict again.

This model works on **characters**, the simplest possible pieces. Big models use word pieces, but the idea is the same.

The tiny model does three things:

1. **Count:** read the training text and count which character follows which.
2. **Probability:** divide each count by the row total, so the chances add up to 1.
3. **Sample:** roll weighted dice to pick the next character, then repeat.

Real LLMs replace the count table with a neural network that has billions of numbers (parameters), learned by a process called gradient descent. The goal is the same: predict the next token.

## Key words

- **Training text:** the only text the model sees.
- **Vocabulary:** every unique character, each with a number.
- **`stoi`:** string to index. It turns a character into its number.
- **`itos`:** index to string. It turns a number back into a character.
- **`V`:** how many different characters there are.
- **Count table:** a V-by-V grid. `counts[a][b]` is how many times `b` followed `a`.
- **Probability:** one row of counts divided by its total.
- **Sampling:** picking the next character at random, using the probabilities as weights.

## The program

```python
import random

# 1. Training text: the only thing the model ever sees
text = "hello world. hello there. the cat sat on the mat."

# 2. Vocabulary: every unique character gets a number
chars = sorted(set(text))
stoi = {ch: i for i, ch in enumerate(chars)}   # character -> number
itos = {i: ch for ch, i in stoi.items()}       # number -> character
V = len(chars)                                  # vocabulary size

# 3. Count table: counts[a][b] = how many times character b follows character a
counts = [[0] * V for _ in range(V)]
for a, b in zip(text, text[1:]):
    counts[stoi[a]][stoi[b]] += 1

# 4. Turn one row of counts into probabilities that add up to 1
def next_char_probs(ch):
    row = counts[stoi[ch]]
    total = sum(row)
    return [n / total for n in row]

# 5. Generate: start with one character, then repeatedly sample the next
def generate(start, length=60):
    out = start
    current = start
    for _ in range(length):
        row = counts[stoi[current]]
        if sum(row) == 0:          # this character never had a follower
            break
        probs = next_char_probs(current)
        next_index = random.choices(range(V), weights=probs)[0]
        current = itos[next_index]
        out += current
    return out

print(generate("t"))
```

Run it with `py tiny_llm.py`. The output is different every time, because the dice are rolled each time.

## Line by line, in plain words

- `import random` loads Python's dice roller.
- `text` is the training data. A real model would read millions of sentences; this one reads one line.
- `chars` lists each unique character once, sorted. `stoi` gives each character a number, because the math needs numbers. `itos` is the reverse. `V` is how many characters exist.
- `counts` is a grid of V by V zeros. The `zip` loop walks through the text two characters at a time ("h" then "e", then "e" then "l", ...) and adds 1 to the cell for that pair. This is the learning step: the model is just a table of what it has seen.
- `next_char_probs` takes one row, for example everything that followed "t", and divides each count by the row total. Now the numbers are probabilities.
- `generate` starts from one letter. Each loop it looks up the row for the current letter, rolls weighted dice with `random.choices`, and appends the winner. It stops early if a letter never had a follower.

**Why `random.choices(...)[0]`:** `random.choices` always returns a list, even for one pick. `[0]` takes the one number out of the list.

## Sample input and output

Training text:

```text
hello world. hello there. the cat sat on the mat.
```

Three runs of `print(generate("t"))`. These are real results from one run of the program, so yours will differ:

```text
t. world. wo mathe catherlo held. t cathere. thelo wo on math
t sat worlore. satheld. thelorlllon t t. there o thello wo sa
t mat t cathe sat. helorlo t. the cat sat the thellon wo orlo
```

Each line starts with `t`, and it uses the letters and pairs from the training text. Some parts make no sense, because the model only knows which letter tends to follow which, not what the words mean.

## Why the output is random

The dice are rolled each time, so every run gives a different result that still follows the patterns in the training text.

## Session log

Newest first.

| Date | What we did | Result or problem |
| --- | --- | --- |
| 2026-12-31 | Closed the Tiny LLM track. Built the exercise doc and checked the code. Fixed the break check (`sum(row) == 0`). Set up `.gitignore` and ignored `secret.txt`. Pushed to GitHub. | Done. Open point: the `Tiny-LLM` folder is still saved as a submodule in the outer repo, so GitHub shows 404 for it. |
| 2026-12-31 | Renewed the doc: built the program line by line (Part B), ran it, and added sample input, sample output and the explanations of rows, `zip`, `generate` and `random.choices`. | Done. Answered the comments in the thread. |
| 2026-12-29 | Started the tiny-llm steps again. | Waiting for the result from step 1 (`py --version`). |
| 2026-12-29 | Created this log and the step-by-step guide. Explained the concept and the tiny model code. | Waiting for you to run the steps. |
| 2026-12-29 | Finished the tiny-llm steps (reported by you): installed Python, created the repo and `tiny_llm.py`, pushed to GitHub, and ran the program. | Done. Step 4 (experiments) not reported yet. |
| 2026-12-29 | Step 4 experiment: changed the training text in `Tiny-llm.py` and ran it again, then compared the two outputs. | Worked. Before: "hi it is a test for Tiny-LLM". After: "hi it is a world for Tiny-LLM". |
| 2026-12-29 | Renewed the doc: added the flow diagram and ticked the Step 3 and Step 4 checklists in the step guide. | Done. |

## Next
The next project is the neural network version. Its guide and log are in the doc Neural LLM: Step by step and Neural LLM: Log

The next project is the neural network version. Its guide and log are in the doc **Neural LLM: Step by step** and **Neural LLM: Log**.
