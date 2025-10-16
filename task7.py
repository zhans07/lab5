import re
s = "hello_how_are_you"
a = re.split(r"_", s)
camel_case = a[0] + "".join(word.capitalize() for word in a[1:])

print(camel_case)
