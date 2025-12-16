def main(data:str):
    f=open(data)
    d=f.read()
    number=[]
    for i in d:
        if i.isdigit():
            number.append(i)
  
    f.close()
    return number
print(main('./data/data03.txt'))


# Read data from file