a,b,c= map(int,input().split())
    
if a<b and a<c and b<c:
    print(f"{a} {b} {c}")
elif a<b and a<c and c<b:
    print(f"{a} {c} {b}")
elif a>b and a<c and b<c:
    print(f"{b} {a} {c}")
elif a>b and a>c and b<c:
    print(f"{b} {c} {a}")
elif a<b and a>c and b>c:
    print(f"{c} {a} {b}")
elif a>b and a>c and b>c:
    print(f"{c} {b} {a}")
else:
    print(f"{a} {b} {c}")