






















def TabFact(S):
    n = len(S)
    T = []
    for L in range(n, 0, -1):
        for i in range(n - L + 1):
            T.append(S[i : i + L])
            
    return T















def PlusLongFactC(S1,S2):

    T1 = TabFact(S1)
    T2 = TabFact(S2)

    print(T1)
    print(T2)

    long = ""
    for f in T1:
        if f in T2:
            long = f
            break
    return long

S1 = "CAATGCATTCGAAT"
S2 = "AGATTCTATGCGATCC"

resultat = PlusLongFactC(S1,S2)
print(f"le plus long est :{resultat}")




