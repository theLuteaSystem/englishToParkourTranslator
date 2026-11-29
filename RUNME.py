""" key:
# - is a block
# _ is a block one block down
# | is a wall (ie neo)
# [ is a headhitter
# [] is a door/trapdoor you need to open
# o means you need to place a block here
# some of these jumps may be impossible in reality idk i haven't tested them
# i am very quickly running out of ideas
# irreversible (sorry) since im grouping capital and lowercase letters and the parkour letters having spaces in them would suck to try and decrypt

a - -
b -  -
c -   -
d -    -
e _ -
f _  -
g _   -
h -|-
I -||-
j -|||-
k -|[]
l -||[]
m -|||[]
n - _
o -  _
p -   _
q -    _
r -     _
s _|-
t -||||_
u [     _
v [     -
w -    o-
x -||||o
y _ - _
z _ -- _
"""

def englishToParkour(text):
    result = ""
    for i in text:
        if i == "a" or i == "A":
            i = "- -"
        elif i == "b" or i == "B":
            i = "-  -"
        elif i == "c" or i == "C":
                i = "-   -"
        elif i == "d" or i == "D":
            i = "-    -"
        elif i == "e" or i == "E":
            i = "_ -"
        elif i == "f" or i == "F":
            i = "_  -"
        elif i == "g" or i == "G":
            i = "_   -"
        elif i == "h" or i == "H":
            i = "-|-"
        elif i == "i" or i == "I":
            i = "-||-"
        elif i == "j" or i == "J":
            i = "-|||-"
        elif i == "k" or i == "K":
            i = "-|[]"
        elif i == "l" or i == "L":
            i = "-||[]"
        elif i == "m" or i == "M":
            i = "-|||[]"
        elif i == "n" or i == "N":
            i = "- _"
        elif i == "o" or i == "O":
            i = "-  _"
        elif i == "p" or i == "P":
            i = "-   _"
        elif i == "q" or i == "Q":
            i = "-    _"
        elif i == "r" or i == "R":
            i = "-     _"
        elif i == "s" or i == "S":
            i = "_|-"
        elif i == "t" or i == "T":
            i = "-||||_"
        elif i == "u" or i == "U":
            i = "[     _"
        elif i == "v" or i == "V":
            i = "[     -"
        elif i == "w" or i == "W":
            i = "-    o-"
        elif i == "x" or i == "X":
            i = "-||||o"
        elif i == "y" or i == "Y":
            i = "_ - _"
        elif i == "z" or i == "Z":
            i = "_ -- _"
        # im too lazy to find a more optimal way to do this
        # stuff other than letters is unchanged
        elif i == " ":
            i = "    "    # so you can see where the actual spaces are (why am i improving readability on this shit)
        result += i
    return result


with open("TEXT_HERE.txt", "r", encoding="utf-8") as input:
    text = input.read()
    encryptedText = englishToParkour(text)
with open("RESULT.txt", "w", encoding="utf-8") as output:
    output.write(encryptedText)
    print("Output printed to result.txt :3")
