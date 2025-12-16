def main(data:str):
    f=open(data)
    d=f.read()
    re=0
    for i in d:
        if i.isdigit():
            re+=int(i)
    
    f.close()
    return re
print(main('./data/data07.txt'))