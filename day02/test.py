from solution import part1, part2

PART1_INPUT_ANS = {"obbvb": 16, "roygbv": 11, "vbgyor": 30, "vvvvvv": 35} 
PART2_INPUT_ANS = {"rybryb": 32, "vrvbvg": 33, "groovyyoyo": 55, "roygbvroygbvroygbv": 103}

def run_test(): 
    for input, ans in PART1_INPUT_ANS.items():
        my_ans = part1(input)
        assert my_ans == ans, f"part1 failed. expected {ans}, got {my_ans}"

    for input, ans in PART2_INPUT_ANS.items():
        my_ans = part2(input)
        assert my_ans == ans, f"part2 failed. expected {ans}, got {my_ans}"


    print("tests passed")

if __name__ == "__main__":
    run_test()