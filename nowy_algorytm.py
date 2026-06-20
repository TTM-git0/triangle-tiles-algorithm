
wpis=["purple","yellow","red","green","yellow","orange","red","green","yellow","blue", "green", "red"]

def algorytm_kafel(tablica):

    trojkaty=[]
    for i in range(int(len(tablica)/3)):
        trojkaty.append(tablica[i*3 : (i+1)*3])
    print(trojkaty)

    ile_rzad = False

    if ile_rzad==False:
        for i in range(0, len(trojkaty)-2):
            if i%2==0:
                if trojkaty[i][1]==trojkaty[i+2][2]:
                    print(i)
print(algorytm_kafel(wpis))