def qsort(lst):
    if(len(lst) < 2):
        return lst
    pivo = lst[0]
    menores = [n for n in lst[1:] if n <= pivo]
    maiores = [n for n in lst[1:] if n > pivo]
    return qsort(menores) + [pivo] + qsort(maiores)

if __name__ == "__main__":
    print(qsort([1,4,6,7,0,2,20,3]))
    print(qsort([1,0,6,7,0,2,-2,-1]))
    print(qsort([1,4,6,7,0,-2,-20,-3]))
