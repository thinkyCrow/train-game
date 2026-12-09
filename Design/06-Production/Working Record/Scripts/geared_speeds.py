import re
K=1600/1100
def mph(rpm,D,R): return rpm/R*D/336.135
def f(x): return f"{x:.0f}" if x>=9.95 else f"{x:.1f}"
R=[("Dunkirk, 15-ton",26,3.25,283),("Dunkirk, 20-ton",28,3.25,283),("Dunkirk, 25-ton",30,3.0,283),
("Shay A, 10-ton",20,3.08,282),("Shay A, 18-ton",26,3.07,285),
("Gilbert, 15-ton",26,3.25,283),("Gilbert, 20-ton",28,3.25,283),("Gilbert, 25-ton",30,3.0,283),
("Climax C, 50-ton three-truck",31,2.25,371),
("Heisler 2-truck, 36-ton",33,2.1,340),("Heisler 2-truck, 42-ton",33,2.1,340),("Heisler 2-truck, 50-ton",36,2.1,371),
("Shay A, 13-ton",22,3.08,282),("Shay B, 36-ton",29,2.05,333),("Shay B, 42-ton",29.5,2.05,350),("Shay B, 50-ton",32,2.21,371),
("Climax A, 15-ton",26,7.5,None),("Climax A, 18-ton",27,7.5,None),("Climax A, 22-ton",27,7.5,None),
("Climax B, 35-ton",30,2.33,340),("Climax B, 40-ton",30,2.33,340),("Climax B, 45-ton",33,2.25,340),
("Lima Shay 70-3",36,2.25,378)]
SPD={}
for n,D,Rt,rpm in R:
    p=6.0 if rpm is None else mph(rpm,D,Rt); SPD[n]=(f(p),f(p*K))
if __name__=='__main__':
    for k,v in SPD.items(): print(k,v)
