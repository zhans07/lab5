import re
s = "HelloHowAreYouToday"
result = re.sub(r'([A-Z])', r' \1', s).strip()
print(result)
