import json, math
exec(open('geo.py').read().split("boro = json")[0])
# ---- Manhattan grid model: affine fit (street, avenue-index) -> screen, from Central Park corners
AVE = {'York':-4.45,'1':-3.74,'2':-2.97,'3':-2.196,'Lex':-1.458,'Park':-0.976,'Mad':-0.5,'5':0,'6':1.095,'7':2.048,'8':3.0,'9':3.952,'10':4.905,'11':5.857,'12':6.81}
ref = [((59,'5'),(40.7644,-73.9730)),((59,'8'),(40.7681,-73.9819)),((110,'8'),(40.8006,-73.9583)),((110,'5'),(40.7968,-73.9496))]
# least squares affine
import itertools
A=[];BX=[];BY=[]
for (st,av),(la,lo) in ref:
    x,y=proj(la,lo); A.append((st,AVE[av],1)); BX.append(x); BY.append(y)
def solve(A,b):
    # normal equations 3x3
    M=[[sum(A[k][i]*A[k][j] for k in range(len(A))) for j in range(3)] for i in range(3)]
    v=[sum(A[k][i]*b[k] for k in range(len(A))) for i in range(3)]
    # gaussian
    for i in range(3):
        p=M[i][i]
        for j in range(i+1,3):
            f=M[j][i]/p
            for k in range(3): M[j][k]-=f*M[i][k]
            v[j]-=f*v[i]
    x=[0,0,0]
    for i in (2,1,0):
        x[i]=(v[i]-sum(M[i][k]*x[k] for k in range(i+1,3)))/M[i][i]
    return x
CX=solve(A,BX); CY=solve(A,BY)
def g(st,av):
    a=AVE[av]; return (CX[0]*st+CX[1]*a+CX[2], CY[0]*st+CY[1]*a+CY[2])
def P(la,lo): return proj(la,lo)
if __name__=='__main__':
    for (st,av),ll in [((42,'8'),(40.7573,-73.9897)),((14,'5'),(40.7359,-73.9937)),((96,'10'),(40.7942,-73.9707)),((125,'8'),(40.8115,-73.9519))]:
        a=g(st,av); b=P(*ll); print(st,av,'err units',round(math.hypot(a[0]-b[0],a[1]-b[1]),1))
