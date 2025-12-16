def main(data:str):
    f=open(data)
    d=f.readlines()
    letter=[]
    for i in d:
        for j in i:
            if not j.isdigit():
                letter.append(j)
  
    f.close()
    return letter
print(main('./data/data04.txt'))