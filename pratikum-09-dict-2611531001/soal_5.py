n = int(input())
cash ={}

for i in range(n):
    data= input().split()
    nama = data[0]
    amount = int(data[1])

    if nama in cash:
       cash[nama] += amount
    else:
       cash[nama] = amount

total_cash  = 0
top_nama ="" 
top_total = 0

for nama, total in cash.items():
    print(nama + ':', total)
    total_cash += total

    if total > top_total:
        top_total = total 
        top_nama = nama

print("total cash :", total_cash)
print("Top contributor:", top_nama, "(" + str(top_total) + ")")