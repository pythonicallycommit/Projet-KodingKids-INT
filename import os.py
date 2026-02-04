import os
import collections
import string


def analyze_text():
    res = {}

    with open("texte.txt", "r", encoding="utf_8") as f:
        data = f.read()

    res["total_lines"] = data.count(os.linesep)
    res["total_characters"] = len(data.replace(" ", "")) - res["total_lines"]

    counter = collections.Counter(data.split())
    res["total_words"] = sum(counter.values())
    res["unique_words"] = len(counter)

    res["special_characters"] = sum(
        v for k, v in collections.Counter(data).items()
        if k in string.punctuation
    )

    return res


print(analyze_text())
