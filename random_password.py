import random
import string

stringchar = string.ascii_letters + string.punctuation + string.digits

pass_len = 10

password = "".join(random.choice(stringchar) for i in range(pass_len))
print(password)

