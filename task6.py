import re
s = "Hello, world. How are you"
result = re.sub(r"[ ,.]", ":", s)
print(result)
