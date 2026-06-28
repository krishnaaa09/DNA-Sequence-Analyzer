import os

print(os.getcwd())
print(os.listdir())

with open("sample_sequence.txt", "r") as file:
    sequence = file.read().strip().upper()
    print(sequence)
    length = len(sequence)

print(length)
A = sequence.count("A")
print(A)

T = sequence.count("T")
print(T)

G = sequence.count("G")
print(G)

C = sequence.count("C")
print(C)
    
gc_content = ((G + C) / length) * 100
print(gc_content)

print(round(gc_content,2))
print("GC Content:", round(gc_content,2), "%")

reverse_sequence = sequence[::-1]
print()
print("Reverse Sequence")
print("----------------")
print(reverse_sequence)

complement = ""
for base in sequence:
    if base == "A":
        complement += "T"

    elif base == "T":
        complement += "A"

    elif base == "G":
        complement += "C"

    elif base == "C":
        complement += "G"
print()
print("Complement Sequence")
print("-------------------")
print(complement)

reverse_complement = complement[::-1]
print()
print("Reverse Complement")
print("------------------")
print(reverse_complement)

def read_sequence():
    with open ("sample_sequence.txt","r") as file:
        sequence = file.read().strip().upper()

        return sequence 
sequence = read_sequence()
print(sequence)

def sequence_length(sequence):
    return len(sequence)
length = sequence_length(sequence)
print(length)

def read_sequence():
    ...

def sequence_length(sequence):
    ...

def count_bases(sequence):
    ...

def calculate_gc(sequence):
    ...

def reverse_sequence(sequence):
    ...

def complement(sequence):
    ...

def reverse_complement(sequence):
    ...


print("=" * 40)
print("      DNA SEQUENCE ANALYZER")
print("=" * 40)

print("\nDNA Sequence:")
print(sequence)

print("\nSequence Length :", length)

print("\nBase Counts")
print("-----------")
print("A :", A)
print("T :", T)
print("G :", G)
print("C :", C)

print("\nGC Content :", round(gc_content, 2), "%")

print("\nReverse Sequence")
print("----------------")
print(reverse_sequence)

print("\nComplement Sequence")
print("-------------------")
print(complement)

print("\nReverse Complement")
print("------------------")
print(reverse_complement)

print("\n" + "=" * 40)
print("Analysis Completed Successfully!")
print("=" * 40)

        
    
