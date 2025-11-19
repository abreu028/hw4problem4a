import hashlib
import math
with open('/project/web-classes/Fall-2025/csci5471/hw4/p', 'rb') as f:
   p = int.from_bytes(f.read(),'big')
with open('/project/web-classes/Fall-2025/csci5471/hw4/q', 'rb') as f:
   q = int.from_bytes(f.read(),'big')

# my hash is even so added 1
e = int.from_bytes(hashlib.sha256('abreu028'.encode('utf-8')).digest(),'big')
e = e+1


# p and q both primes so phi(pq) = (p-1)(q-1)
phi = (p-1)*(q-1)
# just need to find d which is the inverse of e mod phi
d = pow(e,-1,phi)

# print d and e in hex!
print(hex(d))
print()
print(hex(e))