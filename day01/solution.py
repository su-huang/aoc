import math 

def get_count(input): 
    count = {}

    for num in input.strip().splitlines():
        count[int(num)] = count.get(int(num), 0) + 1

    return count 

def part1(input):
    count = get_count(input)
    top3 = sorted(count, key=count.get, reverse=True)[:3]
    return math.prod(top3)

def part2(input):
    count = get_count(input)
    bottom3 = sorted(count, key=count.get, reverse=False)[:3]
    return math.prod(bottom3)

if __name__ == "__main__":
    with open("input.txt", "r", encoding="utf-8") as file:
        input = file.read() 

    print(f"part1: {part1(input)}")
    print(f"part2: {part2(input)}")

