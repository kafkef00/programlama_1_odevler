#1 den n e kadar olan sayılar
n = int(input("n değeri gir = "))
for i in range(n):
    print(i+1)    


# n e kadar olan sayıların toplamı
t = 0
n = int(input("n değeri gir = "))
for i in range(1,n+1):
    t = t+i
print(t)


# n e kadar olan çift sayıların toplamı
t = 0
n = int(input("n değeri gir = "))
for i in range(1,n+1):
    if i%2 == 0:
        t = t+i
print(t)

 
# n e kadar olan 5in katlarının toplamı
t = 0
n = int(input("n değeri gir = "))
for i in range(1,n+1):
    if i%5 == 0:
        t = t+i
print(t)


# fibonacci







