def get_float(string):
    signs = {'+': 1, '-':-1}
    sign = signs[string[0]]

    string = string[1:]

    nums = {'1':1, '2':2, '3':3, '4':4, '5':5, '6':6, '7':7, '8':8, '9':9, '0':0}
    arr = string.split('.')
    integer_part = arr[0]
    fractional_part = arr[1]

    integer = 0

    multipler = 10**(len(integer_part)-1)
    for i in integer_part:
        integer += nums[i]*multipler
        multipler = multipler / 10

    fractional = 0
    multipler = 10**(len(fractional_part)-1)
    for i in fractional_part:
        fractional += nums[i]*multipler
        multipler = multipler / 10

    return sign * (integer + fractional * 10**-(len(fractional_part)))

    
def main():
    string = input()
    num = get_float(string)*2
    print(f'{num:.3f}')

if __name__ == ('__main__'):
    main()