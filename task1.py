import re
s = "ab abb abbb sssabb saab zhaabbbbbb"
a = re.findall(r"ab*", s)
print(a)