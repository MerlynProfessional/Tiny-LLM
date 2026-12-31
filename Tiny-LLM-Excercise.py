import random

text = open("Excercise.txt", encoding="utf-8").read()
chars = sorted(set(text))

stoi = {ch:i for i,ch in enumerate(chars)}
itos = {i:ch for i,ch in enumerate(chars)}

total_char= len(chars)
data = [total_char*[0] for _ in range (total_char)]

for i,j in zip(text,text[1:]):
    data[stoi[i]][stoi[j]]+=1
             

def probs(char):
    row = data[stoi[char]]
    total = sum(row)
    return [n/total for n in row]

def generate(chr, length=50):
    current =chr
    output =chr
    for _ in range (length):
        row =data[stoi[current]]
        if sum(row) == 0:
            break
        prob = probs(current)
        pick = random.choices(range(total_char), weights = prob)[0]
        
        current = itos[pick]
        output +=current
    return output

for _ in range (5):
    print(generate("a"))


        

