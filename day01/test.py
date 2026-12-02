from solution import part1, part2

INPUT = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

ANS1 = 186276
ANS2 = 193050

def run_tests():
    my_ans1 = part1(INPUT)
    assert my_ans1 == ANS1, f"part1 failed. expected {ANS1}, got {my_ans1}"

    my_ans2 = part2(INPUT)
    assert my_ans2 == ANS2, f"part2 failed. expected {ANS2}, got {my_ans2}"

    print("tests passed")

if __name__ == "__main__":
    run_tests()