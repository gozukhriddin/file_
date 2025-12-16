def main(data:str):
    f=open(data)
    d=f.readlines()
    re=[]
    for i in d:
        re.append(len(i)-1)
    re[-1]+=1
    f.close()
    return re
print(main('./data/data06.txt'))