DICT = {"o": 1, "y": 2, "g": 3, "b": 4, "v": 5, "r": 6}

def part1(input): 
    ans = 0 
    cur = 6

    for char in input.strip(): 
        if DICT[char] > cur: 
            dist = DICT[char] - cur
        else:
            dist = DICT[char] - cur + 6

        ans += dist

        cur = (cur + dist) % 6

    return ans 

def part2(input): 
    ans = 0 
    cur = 6
    count = [0] * 7

    for char in input.strip():
        count[DICT[char]] += 1

    for i in range(6, 0, -1): 
        if count[i] == 0:
            continue 

        ans += (i - cur + 6) + 6 * (count[i] - 1)
        cur = i 

    return ans 

if __name__ == "__main__":
    with open("input.txt", "r", encoding="utf-8") as file:
        input = file.read()

    print(f"part1: {part1(input)}")
    print(f"part2: {part2(input)}")