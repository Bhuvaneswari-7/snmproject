import random
def genotp():
    otp=""
    for i in range(2):
        a=random.randint(ord('A'),ord('B'))
        b=random.randint(0,9)
        c=random.randint(ord('a'),ord('z'))
        otp+=chr(a)+str(b)+chr(c)
    return otp
    
