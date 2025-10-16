import re
s = "ab abbb abb aaabbbb zhabb aabbb"
a = re.findall(r"ab{2,3}", s)
print(a)