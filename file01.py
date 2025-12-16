def main(data:str):
    f=open(data)
    d=f.read().split(',')
    d=[int(i) for i in d]
    f.close()
    return d
print(main('./data/data01.txt'))


# Read data from file