import re

s = "HelloHowAreYou"
result = re.findall(r'[A-Z][a-z]*', s)
print(result)
