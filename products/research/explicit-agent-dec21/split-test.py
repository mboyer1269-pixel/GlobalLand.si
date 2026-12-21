def allocate(cents):
    assert type(cents) is int and cents>=0
    pairs=[divmod(cents*w,100) for w in (40,25,15,20)]
    amounts=[a for a,b in pairs]
    for i in sorted(range(4),key=lambda i:-pairs[i][1])[:cents-sum(amounts)]:
        amounts[i]+=1
    return amounts
for c in range(10001):
    a=allocate(c)
    assert sum(a)==c and all(abs(n*100-c*w)<100 for n,w in zip(a,(40,25,15,20)))
print(allocate(1),allocate(10),allocate(100))
