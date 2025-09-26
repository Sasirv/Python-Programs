#generator

def ns():
    i=1
    while True:
        yield i*i
        i=i+1
for num in ns():
    if num>100:
        break
    print(num)
