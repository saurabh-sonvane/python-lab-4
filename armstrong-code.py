##    Armstrong Code

sum = 0
n = input("Enter a number : ")
def armstrom_num(n,original=n):
    global sum
    if n=="":
        return sum == int(original)
    a = int(n[0])**len(original)
    sum+=a
    return armstrom_num(n[1:],original)
print(armstrom_num(n))
