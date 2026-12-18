def sum_multiples_of_3_or_5(limit: int) -> int:
    return sum(n for n in range(limit) if n % 3 == 0 or n % 5 == 0)


if __name__ == "__main__":
    print(sum_multiples_of_3_or_5(1000))
