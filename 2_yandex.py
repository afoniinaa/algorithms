def find_representatives(sets, representatives, used_elements, index):
    if index == len(sets):
        return True
    for elem in sorted(sets[index]):
        if elem not in used_elements:
            representatives[index] = elem
            used_elements.add(elem)
            if find_representatives(sets, representatives, used_elements, index + 1):
                return True
            used_elements.remove(elem)
    return False


def main():
    with open('in.txt', 'r') as file:
        number = int(file.readline().strip())
        sets = []
        for _ in range(number):
            elements = file.readline().strip().split()
            elements.remove('0')
            sets.append(elements)
    representatives = [None] * len(sets)
    if find_representatives(sets, representatives, set(), 0):
        result = 'Y\n' + ' '.join(representatives) + '\n'
    else:
        result = 'N'
    with open('out.txt', 'w') as file:
        file.write(result)


if __name__ == '__main__':
    main()
