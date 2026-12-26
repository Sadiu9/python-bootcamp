def is_palindrom(num):
    new_num = 0
    while num>0:
        temp = num%10
        new_num = new_num*10
        new_num+=temp
        num = num//10
    return new_num

def main():
    num = int(input())
    reversed_num = is_palindrom(num)
    if num == reversed_num:
        print(True)
    else: 
        print(False)

if __name__ == '__main__':
    main()