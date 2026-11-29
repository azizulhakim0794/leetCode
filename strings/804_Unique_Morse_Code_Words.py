# python3 804_Unique_Morse_Code_Words.py

words = ["gin","zen","gig","msg"]

results = set()

letters = {"a":".-","b":"-...","c":"-.-.","d":"-..","e":".","f":"..-.","g":"--.","h":"....","i":"..","j":".---","k":"-.-","l":".-..",
           "m":"--","n":"-.","o":"---","p":".--.","q":"--.-","r":".-.","s":"...","t":"-",
           "u":"..-","v":"...-","w":".--","x":"-..-","y":"-.--","z":"--.."}

sym_word = ""

for i in range(len(words)):
    sym_word = ""
    for j in range(len(words[i])):
        print(letters.get(words[i][j]))
        sym_word += letters.get(words[i][j])

    results.add(sym_word)
print(len(results))