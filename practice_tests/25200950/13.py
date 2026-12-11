from itertools import product

net_ip = "188.52.117.0"
mask = "255.255.224.0"

bin_net_ip = [bin(int(i))[2:].zfill(8) for i in net_ip.split(".")]
bin_mask = [bin(int(i))[2:].zfill(8) for i in mask.split(".")]

print(bin_net_ip)
print(bin_mask)

['10111100', '00110100', '011 10101', '00000000']
['11111111', '11111111', '111 00000', '00000000']
#уже 10 есть

count = 0
for ip in product([0, 1], repeat=13):
    if ip.count(1) != 5 and ip.count(1) != 10 and ip.count(1) != 0:
        count += 1
print(count)