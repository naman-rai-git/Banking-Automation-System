import random

def captcha():
    nums=list(range(10))
    letters=list("abcdefghijklmnopqrstuvwxyz")
    cap_letters=list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    cap=random.choices(nums+nums+nums+letters+cap_letters,k=6)
    s=""
    for i in cap:
        s+=str(i)
        s+=" "
    return s


def password():
    nums=list(range(10))
    letters=list("abcdefghijklmnopqrstuvwxyz@#$%*@#$%*")
    cap_letters=list("ABCDEFGHIJKLMNOPQRSTUVWXYZ@#$%*@#$%*")
    cap=random.choices(nums+nums+nums+letters+cap_letters,k=8)
    s=""
    for i in cap:
        s+=str(i)
    return s

def closeotp():
    otp=random.randint(1000,9999)
    return otp

def forgototp():
    otp=random.randint(1000,9999)
    return otp