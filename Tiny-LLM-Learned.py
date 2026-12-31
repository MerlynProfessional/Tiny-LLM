import random

text = "it is a world of Tiny-LLM"

#print(text)

chars = sorted(set(text))
#print(chars)

stoi = {ch: i for i, ch in enumerate(chars)}
#print(stoi["t"])

itos = {i : ch for ch, i in stoi.items()}
#print(itos[4])

v=len(chars)
#print(v)

counts = [[0] * v for _ in range(v)]
#print(count)

for a,b in zip (text , text[1:]):
    #print(f"list :", a,b)
    counts[stoi[a]][stoi[b]] +=1
 
#print(counts[stoi[" "]])

def next_char_probs(ch):
    row = counts[stoi[ch]]
    total = sum(row)
    return [n/ total for n in row]

def generate (start, length =60):
    out =start 
    current =start
    for _ in range (length) :
        row = counts[stoi[current]]
        if sum(row) == 0 :
            break
        probs = next_char_probs(current)
        next_index = random.choices(range(v), weights=probs)[0]
        current=itos[next_index]
        out += current
    return out 
for _ in range(10): 
    print(generate("i"))
