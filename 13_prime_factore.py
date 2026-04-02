def prime_factor(n):
    prime = []
    p_fact = []
    for i in range(1, n+1):
        # print(i)
        flag = 0
        if i < 2:
            continue
        # if i == 2:
        #     prime.append(i)

        for x in range(2, i):               ## it will be print 2-10
            if i % x == 0:
                flag = 1
                break
            # print("not an prime number")
        else:
            flag = 0
            pr = prime.append(i)

    result = list(map(int, str(prime)))
    prime(type(result))

    # for num in range(1, prime+1):
    #     if prime % num == 0:
    #         p_fact.append(prime)

    print(prime)
    print(p_fact)


n = 10
prime_factor(n)




