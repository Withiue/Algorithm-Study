n = int(input().split()[0])
channels = [input().split()[0] for _ in range(n)]

idx1 = channels.index("KBS1")
idx2 = channels.index("KBS2")

answer = "1" * idx1 + "4" * idx1

if idx1 > idx2:
    idx2 += 1

answer += "1" * idx2 + "4" * (idx2 - 1)
print(answer)
