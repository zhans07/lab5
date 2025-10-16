import re
s = 'zhansayazhansayazhansayazhansaya'
b = re.match('zhans', s)
print(b)
# macth - ищет чтобы это было именно в начале строки
# search - ищет на протяжений всей строки и возвращает первое найденное
c = re.search("saya", s)
print(c)

# fidall - он ищет и возвращает список всех найденных подстрок на этой строке
d = re.findall("zhans", s)
print(d)   # список лист

# split - помогает разделить строчку 
e = re.split("s", s, maxsplit=3) # maxsplit первые три
print(e)

# sub - заменяет то шаблон которое мы дали на какой либо другой подстрочку
f = re.sub('z', 'd', s)
print(f)

# fullmatch - проверяет подходит ли весь наш шаблон под нашу конкретную строчку то есть он их сравнивает совпадают они или нет
ss = "zhansaya"
aa = re.fullmatch("zhansaya", ss)
print(aa)

sss = "h777ello my 78538 name is zhansaya"
bb = re.findall(r"[a-e]", sss)
print(bb)

cc = re.search(r"\d", sss)
print(cc)

dd = re.findall(r"zh...aya", sss)
print(dd)

ee = re.findall(r"^h", sss)
ff = re.findall(r"^hello", sss)
jj = re.findall(r"^h777ello", sss)
kk = re.findall(r"^h777ellop", sss)
print(ee, ff, jj, kk)

ll = re.findall(r"aya$", sss)
zz = re.findall(r"zhans$", sss)
print(ll, zz)

aaa = "za zhay zhsa zhansa zhans zhh"
qq = re.findall(r"z.*a", aaa)
print(qq)
ww = re.findall(r"z.+a", aaa)
print(ww)

text = "heo helo heeeo he12o"
pattern = r"he.+o"

matches = re.findall(pattern, text)
print(matches)