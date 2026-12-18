def solve(limit: int = 1000) -> int:
    return sum(n for n in range(limit) if n % 3 == 0 or n % 5 == 0)


if __name__ == "__main__":
    print(solve())
