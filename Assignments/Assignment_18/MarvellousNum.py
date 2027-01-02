def ChkPrime(No):
    i = 2

    while(i <= No // 2):
        if(No % i == 0):
            break
        i = i + 1

    if(i > No // 2):
        return True
    else:
        return False
