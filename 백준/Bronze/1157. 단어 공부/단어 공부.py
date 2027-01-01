from collections import Counter

w = input()
word = w.upper()

cnt = Counter(word).most_common(2)

if len(cnt) > 1 and cnt[0][1] == cnt[1][1]:
    print('?')
else:
    print(cnt[0][0])