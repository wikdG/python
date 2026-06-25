import pandas as pd

letters = {"A": "Alfa", "B": "Bravo", "C": "Charlie", "D": "Delta", "E": "Echo", "F": "Foxtrot", "G": "Golf",
           "H": "Hotel", "I": "India", "J": "Juliet", "K": "Kilo", "L": "Lima", "M": "Mike", "N": "November",
           "O": "Oscar", "P": "Papa", "Q": "Quebec", "R": "Romeo", "S": "Sierra", "T": "Tango", "U": "Uniform",
           "V": "Victor", "W": "Whiskey", "X": "X-ray", "Y": "Yankee", "Z": "Zulu"}
numbers = {1: "ONE", 2: "TWO", 3: "THREE", 4: "FOUR", 5: "FIVER", 6: "SIX", 7: "SEVEN", 8: "EIGHT", 9: "NINE",
           10:"TEN"}

def generate_phonetics(input_word):
    data = pd.DataFrame(letters.items(), columns=["letter", "code"]) 
    phonetics = {row.letter:row.code for (index, row) in data.iterrows()}
    phonetic_word = [phonetics[letter] for letter in input_word]
    return phonetic_word


if __name__ == "__main__":
    word = input("Enter a word: ").upper()
    print(generate_phonetics(word))
