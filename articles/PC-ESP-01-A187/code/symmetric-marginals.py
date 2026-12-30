"""Rebuild the symmetric marginal tables using integer and rational arithmetic."""
from math import comb
from fractions import Fraction as F
def need(b):
    if not b: raise ValueError("failed arithmetic check")
def binom(n,k):return comb(n,k) if 0<=k<=n else 0
def entries(n,r,squares):
    return [sum(a*binom(n-r,w-j) for w,a in squares.items()) for j in range(r+1)]
def minors(v):
    a,b,c,d,e=v[:5]
    return a,a*c-b*b,a*c*e+2*b*c*d-a*d*d-e*b*b-c*c*c
def six():
    for n,a,b,c in [(12,15,1,15),(13,147,4,12),(14,784,9,9),(15,441,1,1)]:
        h=n-5
        need(h*h*a==comb(h,6)**2*c)
        data={1:a,6:b,11:c}
        q=entries(n,5,data)
        u=entries(n,6,data)
        Z=sum(comb(n,w)*v for w,v in data.items())
        need(min(minors(q)+minors(q[1:]))>0 and minors(u)[2]<0)
        need(all(q[i]==u[i]+u[i+1] for i in range(6)))
        print(n,Z,q,minors(q),minors(q[1:]),u[:5],minors(u)[2])
    # A check of polynomial identities by rational interpolation after clearing
    # denominators. Positivity on the infinite interval is proved in the paper.
    for h in range(11,32):
        B=comb(h,4)+h
        C=comb(h,3)+comb(h,2)
        R=F(B,C)
        need(R==F(h*h-7*h+18,4*(h-1)))
        A=F(B*B,C)+B-C
        a2=A-comb(h,5)-1
        n=h+5
        data={0:a2,5:1,h:1,n:a2}
        need(a2>0 and entries(n,5,data)==[A,B,C,C,B,A])
        u=entries(n,6,data)
        need(u[2]==u[4]==comb(h-1,3)+h-1 and u[3]==2*comb(h-1,2))
        need(F(u[2]+u[4],u[3])-(R+1)==F(h**3-9*h**2+8*h+36,12*(h-2)*(h-1)))
    print("Uniform identities checked at 21 integers.")
def boundary():
    for n,r,terms,expected in [
        (6,3,{1:1,5:1},[3,1,1,3]),
        (9,4,{0:125,4:1,8:5},[130,10,10,10,26]),
        (12,5,{0:1225,4:1,8:1,12:1225},[1260,36,28,28,36,1260])]:
        need(entries(n,r,terms)==expected)
        for i in range(r):
            for j in range(i+1,r+1):
                v=[]
                for k in range(n-r+1):
                    if i+k in terms and j+k in terms:
                        z=comb(n-r,k)**2*terms[i+k]*terms[j+k]
                        v.append(-z if (i+k==0 or j+k==12) else z)
                need(not v or len(v)==2 and sum(v)==0)
        print("Boundary",n,r,expected)
    # The 12-site geometric mixture follows a second-order recurrence.
    y=[F(380,7),F(36)]
    for i in range(4):y.append(F(16,7)*y[-1]-y[-2])
    need(y==[F(380,7),36,28,28,36,F(380,7)])
    print("Both endpoint corrections",1260-y[0])
if __name__=="__main__":
    six()
    boundary()
