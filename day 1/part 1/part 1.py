from itertools import islice


with open('./input.txt') as f:
    lines = f.read().splitlines()
    numbers = [int(line) for line in lines]

    counts = {}
    for n in numbers:
        if n in counts:
            counts[n] += 1
        else:
            counts[n] = 1


    # sort keys based on descending order of values
    sorted_dict = dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))
    print(sorted_dict)
    prod = 1
    for k,v in islice(sorted_dict.items(), 3):
        prod = prod * k

    print(prod)