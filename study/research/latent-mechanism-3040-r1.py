"""Exact synthetic comparisons; no biological or divination data."""
from fractions import Fraction as F
from itertools import product

n=4
A=[[F(1)]+[F(int(i==j)) for j in range(n)] for i in range(n)]
# Common latent driver and independent local noise, all unit variance.
S=[[sum(a*b for a,b in zip(x,y)) for y in A] for x in A]
# Recursive direct network, independent Gaussian disturbances.
T=[]
for i in range(1,n+1):
    row=[sum((v[k] for v in T),F(0))/i for k in range(n)]
    row[i-1]=F(1)
    T.append(row)
D=[F(i+1,i) for i in range(1,n+1)]
R=[[sum(a*b*d for a,b,d in zip(x,y,D)) for y in T] for x in T]
assert S==R==[[F(2 if i==j else 1) for j in range(n)] for i in range(n)]
response=[F(1)]
for i in range(2,n+1):
    response.append(sum(response)/i)
assert response==[F(1),F(1,2),F(1,2),F(1,2)]
assert [S[i][0]/S[0][0] for i in range(1,n)]==response[1:]
# Two common factors, one of which affects only the first two indicators.
L=[[1,1],[1,1],[1,0],[1,0]]
V=[[sum(a*b for a,b in zip(x,y))+int(i==j) for j,y in enumerate(L)] for i,x in enumerate(L)]
def products(M):
    return [M[0][1]*M[2][3],M[0][2]*M[1][3],M[0][3]*M[1][2]]
assert products(S)==[1,1,1] and products(V)==[2,1,1]
count=0
for l in product(range(-2,3),repeat=4):
    M=[[l[i]*l[j]+int(i==j) for j in range(4)] for i in range(4)]
    assert len(set(products(M)))==1
    count+=1
assert count==625
print('shared covariance:', [[str(v) for v in row] for row in S])
print('network noise variances:', [str(x) for x in D])
print('network disturbance:', [str(x) for x in response])
print('factor local intervention: 1, 0, 0, 0')
print('single-factor vs two-factor tetrads:',products(S),products(V))
print(count, 'loading tuples verified')
