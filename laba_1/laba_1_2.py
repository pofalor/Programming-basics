from math import pi

R1 = int(input('Введите R1: '))
R2 = int(input('Введите R2, меньшее чем R1: '))
if (R1 > R2):
    S1 = pi * R1**2
    S2 = pi * R2**2
    S3 = S1 - S2
    print("S1 = {S1}\nS2 = {S2}\nS3 = {S3}".format(S1 = S1, S2 = S2, S3 = S3))
else:
    print("Ошибка, R1 < R2")
