
def rod_cutting(price, n):
    dp = [0] * (n + 1)

    for i in range(1, n + 1):
        max_revenue = 0

        for j in range(i):
            max_revenue = max(max_revenue, price[j] + dp[i - j - 1])

        dp[i] = max_revenue

    return dp[n]

n = int(input("Enter rod length: "))

price = list(map(int, input("Enter prices: ").split()))

if len(price) < n:
    print("Error: Please enter at least", n, "prices.")
else:
    result = rod_cutting(price, n)
    print("Maximum Revenue:", result)
