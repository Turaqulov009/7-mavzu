number = int(input("Sonni kiriting  "))
if number>= +1 and number<=100000000000:
   print("Son musbat")
elif number<= -1 and number> -100000000000:
   print("Son manfiy")
else:
    print("0")

age = int(input("Yoshingizni kiriting  "))
if age>=0 and age<=18:
   print("Bu sizning yoshingizga to'g'ri kelmaydi")
else:
      print("Bu sizning yoshingizga to'g'ri keladi")

num1 = int(input("1-Sonni kiriting  "))
num2 = int(input("2-Sonni kiriting  "))
num3 = int(input("3-Sonni kiriting  "))
if num1>num2 and num1>num3:
    print("Birinchi son katta")
elif num2>num1 and num2>num3:
    print("Ikkinchi son katta")
else:
    print("Uchinchi son katta")

baho = int(input("Bahongizni kiriting  "))
if baho==5:
    print("A'lo")
elif baho==4:
    print("Yaxshi")     
else:
    print("Qoniqarsiz")  

login = input("Login kiriting  ")
parol = int(input("Parol kiriting  "))
if login=="azizbek" and parol==123456789:
    print("Xush kelibsiz")
else:
    print("Login yoki parol xato")

