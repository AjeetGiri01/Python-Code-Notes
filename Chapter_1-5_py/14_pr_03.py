st = "This is a string with double     spaces"

doublespaces = st.find("  ")
print(doublespaces)

st = st.replace("  ", " ")
print(st)

letter = "Dear Ajeet, This Python course is nice. Thanks !"


formatted_letter = "Dear Ajeet,\n\tThis Python course is nice.\n Thanks !"
print(formatted_letter)