exec(open('u.py').read().split('cars.sort')[0])
eng={1880:"DSP&P 51, Candelaria, Watauga",1881:"C-19, Brooks U&N",1882:"C-16, Unaka, Dunkirk",1883:"Belleville, T-12, Shay A 10/18",1884:"Cooke Mogul",1885:"BRB&L 5",1888:"SV 10-26-E",1890:"Gilbert, General Vallejo",1891:"Maine Forney",1896:"C-18",1897:"Climax 3-truck",1898:"B-4F",1899:"RGS 20",1903:"K-27",1908:"White Pass 69, Heisler x3, Porter 0-4-2T",1911:"EBT 12, Shay A 13, Shay B 36/42",1913:"B&SR 7",1916:"SV 18",1917:"Tweetsie 12",1920:"SV 19",1921:"Shay B 50",1923:"K-28",1924:"Climax A x3, B x3",1925:"K-36, West Side Shay",1926:"Uintah 50/51",1928:"K-37"}
cov={1880:"Combination",1881:"Box 10",1882:"Tank 10 oil",1883:"Stock 12",1884:"Reefer 10",1885:"Secure express"}

years=sorted(eng)
lv_of={y:i for i,y in enumerate(years,start=2)}
def gate(n):
    s=n.lower()
    if 'reefer' in s: return 6
    if 'stock' in s: return 5
    if 'tank' in s: return 4
    if 'secure' in s: return 7
    if 'box' in s: return 3
    return 2
