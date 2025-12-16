def main(data:str):
    f=open(data)
    d=f.read()
    return len(d)
print(main('./data/data02.txt'))