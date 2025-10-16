import re
s = "hello_WoRld, Hello_world, helLo_wOrld, hello_worldm hello_zhansaya, hello_Almaty"
a = re.findall(r"[a-z]+_[a-z]+", s)
print(a)