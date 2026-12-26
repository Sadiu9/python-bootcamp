def concatinate_json(content):
    print('{\n  "list0": [\n')
    for i in range(len(content)):
        if 'list' in content[i]:
            i+=1
            while not (']' in content[i]):
                if ('],' in content[i+1]): 
                    print('    },')
                else:
                    print(content[i], end='')
                i+=1
    print('  ]\n}')

def main():
    with open('/home/sadiu9/Документы/s21/python/AP1_Py_T01_ID_1375362-1/src/input.txt') as f:
        content = f.readlines()
    if not content:
        print('Empty file')
        return 0
    concatinate_json(content)
    


if __name__ == '__main__':
    main()