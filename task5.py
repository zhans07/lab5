import re
s = "acb aaaa abb a123b axbbxx abbb abc"
a = re.findall(r"a.*?b", s)
print(a)
