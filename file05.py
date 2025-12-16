def main(data:str):
    f=open(data)
    d=f.read()
    re=[0,0]
    for i in d:
        if i.isdigit():
            re[0]+=1
        else:
            re[1]+=1

    f.close()
    return re
print(main('./data/data05.txt'))