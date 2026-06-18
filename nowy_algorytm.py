
wpis=["purple","yellow","red","green","yellow","orange","red","green","yellow","blue", "green", "red"]

def algorytm_kafel(tablica):
    ile_rzad=1
    trojkaty=[]
    for i in range(int(len(tablica)/3)):
        trojkaty.append(tablica[:3])
    print(trojkaty)

    
print(algorytm_kafel(wpis))