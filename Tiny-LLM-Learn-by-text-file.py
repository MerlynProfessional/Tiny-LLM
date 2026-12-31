import random 

text = open("train.txt", encoding ="utf-8").read()

char = sorted(set(text))

stoi = {ch : i for i,ch in enumerate(char)}
itos = { i : ch for i,ch in enumerate(char)}

total_char= len(char)

data= [[0] * total_char for _ in range(total_char)]

for a,b in zip (text, text[1:]):
    data[stoi[a]][stoi[b]] +=1

def probs(ch):
    row=stoi[ch]
    total_letter = sum(data[row])
    return [n/total_letter for n in data[row]]

def generate(start, length=60):
    current =start
    out= start
    for _ in range(length):
        prob =probs(current)
        if probs == 0:
            break
        choosen =random.choices(range(total_char), weights=prob)[0]
        current = itos[choosen]
        out +=current
    return out


[print(generate("i")) for _ in range (10)]


