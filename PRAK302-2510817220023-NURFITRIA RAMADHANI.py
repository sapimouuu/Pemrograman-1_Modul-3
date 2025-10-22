def kondisi(nilai):
    if nilai>=80:
        print("A")
    elif nilai>69 and nilai<80:
        print("B")
    elif nilai>59 and nilai<70:
        print("C")
    elif nilai>49 and nilai<60:
        print("D")
    else:
        print("E")

nilai = int(input())
kondisi(nilai)