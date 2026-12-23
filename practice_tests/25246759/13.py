host_ip = "10.27.151.206"
mask = "255.255.248.0"

bin_host_ip = [bin(int(i))[2:].zfill(8) for i in host_ip.split(".")]
bin_mask = [bin(int(i))[2:].zfill(8) for i in mask.split(".")]

print(bin_host_ip)
print(bin_mask)

['00001010', '00011011', '10010 111', '11001110']
['11111111', '11111111', '11111 000', '00000000']

answ = ['00001010', '00011011', '10010000', '00000000']

print([int(i, 2) for i in answ])