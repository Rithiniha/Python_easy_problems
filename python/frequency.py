name = "python programming"
seen = ""

for ch in name:
    if ch not in seen:
        print(ch, "-", name.count(ch))
        seen += ch
