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

"""

translation_key = {
"a": "- -"
"b": "-  -"
"c": "-   -"
"d": "-    -"
"e": "_ -"
"f": "_  -"
"g": "_   -"
"h": "-|-"
"I": "-||-"
"j": "-|||-"
"k": "-|[]"
"l": "-||[]"
"m": "-|||[]"
"n": "- _"
"o": "-  _"
"p": "-   _"
"q": "-    _"
"r": "-     _"
"s": "_|-"
"t": "-||||_"
"u": "[     _"
"v": "[     -"
"w": "-    o-"
"x": "-||||o"
"y": "_ - _"
"z": "_ -- _"
" ": "    " # so you can see where the actual spaces are (why am i improving readability on this shit)
}

def englishToParkour(text):
    result = ""
    for i in text.lower():
        result += translation_key.get(i,i) # first paramater gets by the key, second paramater retruns the input character if there is no translation
    return result


with open("TEXT_HERE.txt", "r", encoding="utf-8") as input:
    text = input.read()
    encryptedText = englishToParkour(text)
with open("RESULT.txt", "w", encoding="utf-8") as output:
    output.write(encryptedText)
    print("Output printed to result.txt :3")
