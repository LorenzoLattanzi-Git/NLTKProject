import sys
import codecs
import nltk
from nltk import bigrams


#funzione che calcola la distribuzioni delle classi di frequenza v1,v5,v10
def CalcolaDistribuzioneClassiDiFrequenza(tokens,lunghezza):
    
    for i in range(0, len(tokens), 500):
        listaToken500=tokens[0:i+500]
        vocabolario500=list(set(listaToken500))
        
        #hapax
        hapax500=[]
        distHapax500=0.0
        for tok in vocabolario500:
           conteggio=listaToken500.count(tok)
        if conteggio==1:
           hapax500.append(tok)
        
           distHapax500=len(hapax500)*1.0/len(tokens)
          
        #parole tipo con classe di frequenza 5
        v5_500=[]
        distV5_500=0.0
        for tok in vocabolario500:
           conteggio=listaToken500.count(tok)
        if conteggio==5:
           v5_500.append(tok)
           
           distV5_500=len(v5_500)*1.0/len(tokens)  
          
        #parole tipo con classe di frequenza 10
        v10_500=[]
        distV10_500=0.0
        for tok in vocabolario500:
           conteggio=listaToken500.count(tok)
        if conteggio==10:
           v10_500.append(tok)
           distV10_500=len(v10_500)*1.0/len(tokens)
        
   
         
        print(i,"-", len(listaToken500))
        print()
        print("dimensione della distribuzione degli hapax:", distHapax500)
        print("dimensione della  distribuzione della classe di frequenza 5:", distV5_500)
        print("dimensione della distribuzione della classe di frequenza 10:", distV10_500)
        print()
        
        
        
       
     


#raccolgo qui tutte le POS del corpus
def AnnotazioneLinguistica(frasi):
    tokensTOT=[]
    tokensPOStot=[]
    for frase in frasi:
        tokens=nltk.word_tokenize(frase)
        tokensPOS=nltk.pos_tag(tokens)
        tokensPOStot+=tokensPOS
    return tokensPOStot


#prendo in input il risultato della funzione AnnotazioneLinguistica ed estraggo il secondo elemento della tupla che contiene il POS Tag 
def EstraiSequenzaPOS(TestoAnalizzatoPOS):
    listaPOS=[]
    for bigramma in TestoAnalizzatoPOS:
          listaPOS.append(bigramma[1])
  
    return listaPOS  

        

#raccolgo qui tutti i verbi,i nomi e gli aggettivi per calcolarmi la densità lessicale
def DensitaParolePiene(SequenzaPOS):
    sos=0
    ver=0
    avv=0
    agg=0
    
    
    
    for element in SequenzaPOS:
        if element == ("NN" or "NNS" or "NP" or "NPS"):
                  sos+=1
        if element == ("VB" or "VBD" or "VBG" or "VBN" or "VBP" or "VBZ"):
                  ver+=1
        if element == ("RB" or "RBR" or "RBS"):
                  avv+=1
        if element == ("JJ" or "JJR" or "JJS"):
                  agg+=1
         

    denParolePiene=sos+ver+avv+agg
    
    
    return denParolePiene
    
    
    
#raccolgo i token che hanno POS di tipo . o , per calcolarmi la densità lesicale
def DensitaNoPunt(SequenzaPOS):
    parTot=0
    pun=0
    vir=0
    
    
    for element in SequenzaPOS:
        if element ==".":
               pun+=1
        if element ==",":
               vir+=1
               
        #parole totali  
        parTot+=1

        
    punvir=pun+vir
    
    denNoPunt=float(parTot)-float(punvir)
    
    
    return denNoPunt
    
#dopo aver raccolto tutte le POS, adesso conto quanti sono sostantivi e quanti  sono verbi. Poi divido il totale dei sostantivi e dei verbi per il totale delle frasi, cosi facendo trovo la media di sostantivi e verbi per frase
def MediaSosVerPerFrase(SequenzaPOS,frasi):
    n=0
    v=0
    numeroFrasi=0.0
    for element in SequenzaPOS:
             if element == ("NN" or "NNS" or "NP" or "NPS"):
                      n=n+1
             if element == ("VB" or "VBD" or "VBG" or "VBN" or "VBP" or "VBZ"):
                      v=v+1
   
     
    for frase in frasi:
         numeroFrasi+=1
         
        
    mediaN=float(n)/len(frase)
    mediaV=float(v)/len(frase)
     
    return mediaN,mediaV
     
#calcolo la ttr
def TypeTokenRatio(frasi):
    corpus=[]
    for frase in frasi:
        tokens=nltk.word_tokenize(frase)
        corpus+=tokens
   
    #prendo in considerazione tutte le parole unità che vanno dall'indice 0 al 5000
    corpus5000=corpus[0:5000]
    #creo un vocabolario eliminando le copie delle parole unità
    vocab5000=set(corpus5000)
    
    
    ttr=len(vocab5000)*1.0/len(corpus5000)*1.0

    return ttr

#calcolo la cardinalità del vocabolario
def GrandezzaVocabolario(frasi):
    corpus=[]
    for frase in frasi:
        tokens=nltk.word_tokenize(frase)
        corpus+=tokens
        voc=set(corpus)#usando set() possso eliminare i doppioni delle parole unità e ottenere cosi i types del corpus
    vocabolario=len(voc)#calcolo quanti valori mi sono rimasti dopo aver eliminato i doppioni
    return vocabolario
    
 
 
 
#calcolo la lunghezza media dei token in termini di caratteri
def CalcolaLunghezzaMediaParole(tokens):
      char=0.0
      numeroCharPerParola=0.0
      for tok in tokens:
          char+=1
       
      mediaChar=float(char)/len(tok)
      
      return char,mediaChar
 
 
 
 #calcolo la lunghezza media delle frasi nel corpus
def CalcolaLunghezzaMediaFrasi(frasi):
     numeroFrasi=0.0
     numeroTokenPerFrase=0.0
     for frase in frasi:
         numeroFrasi+=1
         tokens=nltk.word_tokenize(frase)
         
         numeroTokenPerFrase+=len(tokens)
     
     mediaAritmetica=numeroTokenPerFrase/numeroFrasi
     
     return mediaAritmetica,numeroFrasi  
 
 
#calcolo la lunghezza dei token nelle frasi, contando il numero di token nelle frasi
def CalcolaLunghezzaToken(frasi):
    tokensTOT=[]
    lunghezzaTOT=0.0
    for frase in frasi:   
        tokens=nltk.word_tokenize(frase)
        tokensTOT+=tokens
        lunghezzaTOT+=len(tokens)
        
    return lunghezzaTOT,tokensTOT
      
      
      
      
      
def main(trump,biden):
   
    #leggo i file
    fileInput1=codecs.open(trump, mode="r", encoding="utf-8")
    fileInput2=codecs.open(biden, mode="r", encoding="utf-8")
    
    raw1=fileInput1.read()
    raw2=fileInput2.read()
    
    #creare tokenizzatore che fa sentence splitting//carico il tokenizzatore di NLTK
    sent_tokenizer=nltk.data.load('tokenizers/punkt/english.pickle')
    
    #divido i file in frasi
    frasi1=sent_tokenizer.tokenize(raw1)
    frasi2=sent_tokenizer.tokenize(raw2)
    
    
    lunghezzaToken1,tokens1=CalcolaLunghezzaToken(frasi1)
    lunghezzaToken2,tokens2=CalcolaLunghezzaToken(frasi2)
    
    
    char1,mediaChar1=CalcolaLunghezzaMediaParole(frasi1)
    char2,mediaChar2=CalcolaLunghezzaMediaParole(frasi2)
    
     
    media1,frasitotali1=CalcolaLunghezzaMediaFrasi(frasi1)
    media2,frasitotali2=CalcolaLunghezzaMediaFrasi(frasi2)
     
    
    voc1=GrandezzaVocabolario(frasi1)
    voc2=GrandezzaVocabolario(frasi2) 
     
    ttr1=TypeTokenRatio(frasi1)
    ttr2=TypeTokenRatio(frasi2)
    
    TestoAnalizzatoPOS1=AnnotazioneLinguistica(frasi1)
    TestoAnalizzatoPOS2=AnnotazioneLinguistica(frasi2)
    
    SequenzaPOS1=EstraiSequenzaPOS(TestoAnalizzatoPOS1)
    SequenzaPOS2=EstraiSequenzaPOS(TestoAnalizzatoPOS2)
    
    mediaN1,mediaV1=MediaSosVerPerFrase(SequenzaPOS1,frasi1)
    mediaN2,mediaV2=MediaSosVerPerFrase(SequenzaPOS2,frasi2)
    
    denParolePiene1=DensitaParolePiene(SequenzaPOS1)
    denParolePiene2=DensitaParolePiene(SequenzaPOS2)
    
    denNoPunt1=DensitaNoPunt(SequenzaPOS1)
    denNoPunt2=DensitaNoPunt(SequenzaPOS2)
   
    densitaTOT1=denParolePiene1*1.0/denNoPunt1*1.0
    densitaTOT2=denParolePiene2*1.0/denNoPunt2*1.0
    
    print("PROGRAMMA 1")
    
    print()
    print()
    print()
    

    print("il file", trump,"è lungo", lunghezzaToken1,"token")   
    print("il file", biden,"è lungo", lunghezzaToken2,"token")   
    
    print()
    
    if lunghezzaToken1>lunghezzaToken2:
             print("il file", trump," contiene un numero di token maggiore rispetto al file", biden)
    elif  lunghezzaToken1<lunghezzaToken2:
             print("il file", biden," contiene un numero di token maggiore rispetto al file", trump)
    else:
             print("i due file hanno la stessa lunghezza in termini di token")
    
    print()
    
    print("-"*50)
    
    print()
    
    print("frasi totali nel file", trump,"è pari a:", frasitotali1)
    print("frasi totali nel file", biden,"è pari a:", frasitotali2)
    
    print()
    
    if frasitotali1>frasitotali2:
             print("il file", trump," contiene un numero  maggiore  di frasi rispetto al file", biden)
    elif  frasitotali1<frasitotali2:
             print("il file", biden," contiene un numero maggiore  di frasirispetto al file", trump)
    else:
             print("i due file hanno la stessa quantità di frasi")
    
    print()
    
    print("-"*50)
    
    print()
    
    print("lunghezza media delle parole in termini di caratteri:", mediaChar1)
    print("lunghezza media delle parole in termini di caratteri:", mediaChar2)
    
    print()
    
    if mediaChar1>mediaChar2:
             print("il file", trump," ha una lunghezza media per parola maggiore rispetto al file", biden)
    elif  media1Char<mediaChar2:
             print("il file", biden," ha una lunghezza media per parola maggiore rispetto al file", trump)
    else:
             print("la lunghezza media delle parole dei due file è uguale")
    
    print()
    
    print("-"*50)
    
    print()
    
    print("la lunghezza media delle frasi del file", trump,"è pari a:", media1)
    print("la lunghezza media delle frasi del file", biden,"è pari a:", media2)
    
    print()
    
    if media1>media2:
             print("il file", trump," ha una lunghezza media delle frasi maggiore rispetto al file", biden)
    elif  media1<media2:
             print("il file", biden," ha una lunghezza media delle frasi maggiore rispetto al file", trump)
    else:
             print("la lunghezza media delle frasi dei due file è uguale")
    
    print()
    
    print("-"*50)
    
    print()
    
    print("il file",trump,"ha un vocabolario che conta:",voc1,"type")
    print("il file",biden,"ha un vocabolario che conta:",voc2,"type")

    print()
    
    if voc1>voc2:
             print("il vocabolario del file", trump," è più grande  rispetto a quello file", biden)
             print()
    elif  voc1<voc2:
             print("il vocabolario del file", biden," è più grande rispetto a quello file", trump)
             print()
    else:
             print("entrambi i vocabolari hanno la stessa quantità di types")
    
    print()
    
    print("-"*50)
    
    print()
    
    print("il corpus del file", trump,"ha una ricchezza lessicale, misurata in TTR di:",ttr1)
    print()
    print("il corpus del file", biden,"ha una ricchezza lessicale, misurata in TTR di:",ttr2)  
    
    print()
    
    if ttr1>ttr2:
             print("il file", trump," ha una richezza lessicale maggiore rispetto a quella del file", biden)
             print()
    elif  ttr1<ttr2:
             print("il file", biden," ha una richezza lessicale maggiore rispetto a quella del file", trump)
             print()
    else:
             print("i due file hanno la stessa ricchezza lessicale")
    
    print()
    
    print("-"*50)
    
    print()
    
    print("la media dei sostantivi per frase del file", trump,"è pari a:",mediaN1)
    print("la media dei sostantivi per frase  del file", biden,"è pari a:",mediaN2)
    
    print()
    
    if mediaN1>mediaN2:
             print("la media dei sostantivi per frase del file", trump," è maggiore rispetto a quella del file", biden)
             print()
    elif  mediaN1<mediaN2:
             print("la media dei sostantivi per frase del file", biden," è maggiore rispetto a quella del file", trump)
             print()
    else:
             print("i due file hanno la stessa media di sostantivi per frase")
    
    print()
    
    print("-"*50)
    
    print()
    
    print("la media dei verbi per frase del file", trump,"è pari a:",mediaV1)
    print("la media dei verbi per frase  del file", biden,"è pari a:",mediaV2)
    
    print()
    
    if mediaV1>mediaV2:
             print("la media dei verbi per frase del file", trump," è maggiore rispetto a quella del file", biden)
             print()
    elif  mediaV1<mediaV2:
             print("la media dei verbi per frase del file ", biden," è maggiore rispetto a quella del file", trump)
             print()
    else:
             print("i due file hanno la stessa media di verbi per frase")
             
    
    print()
    
    print("-"*50)
    
    print()
    
    print("la densità lessicale del file", trump,"corrisponde a :", densitaTOT1)
    print("la densità lessicale del file", biden,"corrisponde a :", densitaTOT2)
    
    print()
    
    if densitaTOT1>densitaTOT2:
             print("la densità lessicale del file", trump," è maggiore rispetto a quella del file", biden)
             print()  
    elif  densitaTOT1<densitaTOT2:
             print("la densità lessicale del file", biden," è maggiore rispetto a quella del file", trump)
             print()
    else:
             print("i due file hanno la stessa densità lessicale")
    
    
    print()
    
    print("-"*50)
    
    print()
    
    print("Distribuzione delle classi di frequenza V|1|,V|5|,V|10| del file",trump)
    print()
    CalcolaDistribuzioneClassiDiFrequenza(tokens1,lunghezzaToken1)
    print()
    print("Distribuzione delle classi di frequenza V|1|,V|5|,V|10| del file",biden)
    CalcolaDistribuzioneClassiDiFrequenza(tokens2,lunghezzaToken2)
    
    
        
    print()
    
main(sys.argv[1],sys.argv[2])
