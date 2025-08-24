def generaPares(limites):
    num=1 

    while num<limites:

        yield num*2

        num=num+1

devuelvePares=generaPares(10)

#for i in devuelvePares:
#    print(i)

print(next(devuelvePares))

print("mas codigo---")

print(next(devuelvePares))

print("mas codigo---")

print(next(devuelvePares))