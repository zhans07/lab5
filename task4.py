import re
s = "Hello world Zhansaya university CODE"
a = re.findall(r"[A-Z][a-z]+", s)
print(a)
