import sys

current_word = None
current_count = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    word, val = line.split("\t", 1)
    try:
        val = int(val)
    except:
        continue

    if current_word == word:
        current_count += val
    else:
        if current_word is not None:
            print(f"{current_word}\t{current_count}")
        current_word = word
        current_count = val

if current_word is not None:
    print(f"{current_word}\t{current_count}")

