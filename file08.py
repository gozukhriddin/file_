def main(data:str):
    f=open(data)
    d=f.read()
    re=-1
    for i in d:
        if i.isdigit():
            if re<int(i):
                re=int(i)
                
    f.close()
    return re
print(main('./data/data08.txt'))