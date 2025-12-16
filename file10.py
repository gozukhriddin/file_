def main(data:str):
    f=open(data)
    d=f.readlines()
    max=-1
    for i in range(len(d)):
        if i==len(d[i])-1:
            if max<len(d[i]):
                max=len(d[i])
        elif max<len(d[i])-1:
            max=len(d[i])-1
    
    f.close()
    return max
print(main('./data/data10.txt'))