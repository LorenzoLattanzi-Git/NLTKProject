import sys
import codecs
import nltk
import math
from nltk import FreqDist 
from nltk import bigrams 
from nltk import trigrams 


lista_POS_Sos=["NN" , "NNS" ,"NP" ,"NPS"]
lista_POS_Ver=["VB", "VBD","VBG" , "VBN" , "VBP" ,"VBZ"]
lista_POS_Agg=["JJ", "JJR" ,"JJS"]





#Ottengo le prime 10 POS più frequenti, prendendo in input la distribuzione di frequenza delle POS
def DieciPOS(DistFreqPos):
	contatore = 0
	for elem in DistFreqPos:
		print ("\t", elem, "-----frequenza:", DistFreqPos[elem])
		contatore = contatore + 1
		if contatore == 10:break
	     
#estraggo e stampo i primi 20 verbi e sostantivi più frequenti	
def EstraiFrequenzaTok(TestoAnalizzatoPOS):
   
    contatoren=0
    contatorev=0
    distribuzione=nltk.FreqDist(TestoAnalizzatoPOS)
    ListaElementiOrdinati=distribuzione.most_common(200)
    print()    
    print("primi 20 sostantivi in ordine di frequenza\t")
    print()
    for elem in ListaElementiOrdinati:
        token=elem[0][0]
        POS=elem[0][1]
        freq=elem[1]
        if POS  in lista_POS_Sos:
         contatoren+=1
         print("token:",token,"\tPOS:",POS,'\tfrequenza:',freq)
        if contatoren==20:break
        
    distribuzione=nltk.FreqDist(TestoAnalizzatoPOS)
    ListaElementiOrdinati=distribuzione.most_common(200)
    print()    
    print("primi 20 verbi in ordine di frequenza\t")
    print()
    for elem in ListaElementiOrdinati:
        token=elem[0][0]
        POS=elem[0][1]
        freq=elem[1]
        if POS  in lista_POS_Ver:
         contatorev+=1
         print("token:",token,"\tPOS:",POS,'\tfrequenza:',freq)
        if contatorev==20:break 


#estraggo i bigrammi composti da  un aggettivo seguito da un sostantivo
def BigrammiAggSos(TestoAnalizzatoPOS):
    BigrammiEstrattiAggSos=[]
    bigrammaTokPOS=bigrams(TestoAnalizzatoPOS)
    for bigrammaAggSos in bigrammaTokPOS:
        if ((bigrammaAggSos[0][1] in lista_POS_Agg and (bigrammaAggSos[1][1] in lista_POS_Sos))):
            BigrammiEstrattiAggSos.append(bigrammaAggSos)
            FrequenzaBigrammaAggSos=nltk.FreqDist(BigrammiEstrattiAggSos)
    return FrequenzaBigrammaAggSos   
 
 
#stampo i 20 bigrammi aggettivo-sostantivo più frequenti        
def BigAggSos20(FrequenzaBigrammiAggSos):
    for bigrammaAggSos in FrequenzaBigrammiAggSos.most_common(20):
        print(bigrammaAggSos[0],"\t\t freq:", bigrammaAggSos[1])


#estraggo i bigrammi composti da  un sostantivo seguito da un verbo
def BigrammiSosVer(TestoAnalizzatoPOS):
    BigrammiEstrattiSosVer=[]
    bigrammaTokPOS=bigrams(TestoAnalizzatoPOS)
    for bigramma in bigrammaTokPOS:
        if ((bigramma[0][1] in lista_POS_Sos and(bigramma[1][1] in lista_POS_Ver))):
            BigrammiEstrattiSosVer.append(bigramma)
            FrequenzaBigrammaSosVer=nltk.FreqDist(BigrammiEstrattiSosVer)
    return FrequenzaBigrammaSosVer   
 
 
#stampo i  20 bigrammi  sostantivo-verbo  più frequenti             
def BigSosVer20(FrequenzaBigrammiSosVer):
	for bigramma in FrequenzaBigrammiSosVer.most_common(20):
		print(bigramma[0],"\t\t freq:", bigramma[1])







def CalcolaStatisticheBigrammi(bigrammi,tokens):
    bigrammiDiversi=list(set(bigrammi))
    i=0
    listacond=[]
    listacong=[]
    lista_lmi=[]
    for bigramma in bigrammiDiversi:
     token1=bigramma[0]
     token2=bigramma[1]
     freqToken1=tokens.count(token1)
     freqToken2=tokens.count(token2)
     if freqToken1>3 and freqToken2>3:
      freqBigramma=bigrammi.count(bigramma)
      #calcolo la prob. condizionata.
      probCond=freqBigramma*1.0/freqToken1*1.0
      freqBigramma=bigrammi.count(bigramma)
      probCond=freqBigramma*1.0/freqToken1*1.0
      probToken1=freqToken1*1.0/len(tokens)*1.0
      probToken2=freqToken2*1.0/len(tokens)*1.0
      #calcolo la prob. congiunta
      probCongiunta=probCond*probToken1
      #calcolo LMI
      p=probCongiunta/(probToken1*probToken2)
      mi=math.log2(p)
      #dalla MI ricavo LMI
      lmi=mi*freqBigramma
      elementocond=(token1,token2),probCond
      listacond.append(elementocond)
      elementocong=(token1,token2),probCongiunta
      listacong.append(elementocong)
      elemento_lmi=(token1,token2),lmi
      lista_lmi.append(elemento_lmi)
    return listacond,listacong,lista_lmi
   
def bigcond(bigrammi,tokens,listacond):
    listaprobcond=listacond
    #ordino la lista
    listaOrdinataCond=sorted(listaprobcond,key=lambda x: x[1], reverse=True)
    #restituisco i primi 20 bigrammi
    return listaOrdinataCond[:20]



def bigcong(bigrammi,tokens,listacong):
    listaprobcongiunta=listacong
    #ordino la lista
    listaOrdinataCong=sorted(listaprobcongiunta,key=lambda x: x[1], reverse=True)
    #restituisco i primi 20 bigrammi
    return listaOrdinataCong[:20]


def biglmi(bigrammi,tokens,lista_lmi):
    listalmi=lista_lmi
    #ordino la lista
    listaOrdinataLMI=sorted(listalmi,key=lambda x: x[1], reverse=True)
    #restituisco i primi 20 bigrammi
    return listaOrdinataLMI[:20]


        
def Markov1(TokensTOT,DistribuzioneDiFrequenza,DistribuzioneDiFrequenzaBigrammi,bigrammiFrase,frasi,vocabolario):
   probMax=0
   fraseMax=""
   lunghezzaCorpus=len(TokensTOT)
   token1=bigrammiFrase[0][0]
   prob=(DistribuzioneDiFrequenza[token1]*1.0/lunghezzaCorpus*1.0)
   for frase in frasi:
     tokens=nltk.word_tokenize(frase)
     #lunghezza di frasi che va da 8 a 15 token
     if (len(tokens)>8 and len(tokens)<15):
      for bigramma in bigrammiFrase:
       freqBigramma=(DistribuzioneDiFrequenzaBigrammi[bigramma])
       freqA=DistribuzioneDiFrequenza[bigramma[0]]
       probCond=(freqBigramma+1)*1.0/(freqA+vocabolario)*1.0
       prob=prob*probCond
       #estraggo la prob. massima
      if prob>probMax:
         probMax=prob
         fraseMax=frase
         
   return fraseMax,probMax
     
def GrandezzaVocabolario(frasi):
    corpus=[]
    for frase in frasi:
        tokens=nltk.word_tokenize(frase)
        corpus+=tokens
        voc=set(corpus)#usando set() posso eliminare i doppioni delle parole unità e ottenere cosi i types del corpus
    vocabolario=len(voc)#calcolo quanti valori mi sono rimasti dopo aver eliminato i doppioni
    return vocabolario    

#Creo il vettore con tutte le sequenze di POS
def EstraiSequenzaPOS(TestoAnalizzatoPOS):
	listaPOS = []
	for bigramma in TestoAnalizzatoPOS:
		listaPOS.append(bigramma[1])
	return listaPOS

#faccio POS di ogni token
def AnnotazioneLinguistica(frasi):
	tokensPOSTot = []
	for frase in frasi:
		tokens = nltk.word_tokenize(frase)
		tokensPOS = nltk.pos_tag(tokens)
		tokensPOSTot = tokensPOSTot + tokensPOS
	return tokensPOSTot

#calcolo i token totali
def EstraiTestoTokenizzato(frasi):
	tokensTOT = []
	for frase in frasi:
		tokens = nltk.word_tokenize(frase)
		tokensTOT = tokensTOT + tokens
	return tokensTOT		



def EstraiNEP(listaPOS):
    nomi=[]
    analisi=nltk.ne_chunk(listaPOS)#rappresentazione dell'albero
    for nodo in analisi:#ciclo albero scorrendo i nodi
       NE=''
       if hasattr(nodo,'label'):
          if nodo.label()=='PERSON':
            for partNE in nodo.leaves():
              NE=NE+' ' +partNE[0]
            nomi.append(NE)
     
    distNomi=nltk.FreqDist(nomi)
    #restituisco i primi 20
    distNomiOrdinati=distNomi.most_common(15)
    
    for el in distNomiOrdinati:
         print(el[0],el[1])
    
    
    
    
    
def EstraiNEL(listaPOS):
    luoghi=[]
    analisi=nltk.ne_chunk(listaPOS)#rappresentazione dell'albero
    for nodo in analisi:#ciclo albero scorrendo i nodi
       NE=''
       if hasattr(nodo,'label'):
         if nodo.label()=='GPE':
          for partNE in nodo.leaves():
             NE=NE+' ' +partNE[0]
          luoghi.append(NE)	  
   
    distLuoghi=nltk.FreqDist(luoghi)
    #restituisco i primi 20
    distLuoghiOrdinati=distLuoghi.most_common(15)
    for pp in distLuoghiOrdinati:
         print(pp[0],pp[1])
         
    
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
	
    TestoTokenizzato1=EstraiTestoTokenizzato(frasi1)
    TestoTokenizzato2=EstraiTestoTokenizzato(frasi2)
    
    bigrammi1=list(bigrams(TestoTokenizzato1))
    bigrammi2=list(bigrams(TestoTokenizzato2))
    
    
    DistribuzioneDiFrequenza1=nltk.FreqDist(TestoTokenizzato1)
    DistribuzioneDiFrequenza2=nltk.FreqDist(TestoTokenizzato2)

    DistDiFreqBig1=nltk.FreqDist(bigrammi1)
    DistDiFreqBig2=nltk.FreqDist(bigrammi1)

    TestoAnalizzatoPOS1=AnnotazioneLinguistica(frasi1)
    TestoAnalizzatoPOS2=AnnotazioneLinguistica(frasi2)
	
    SequenzaPOS1=EstraiSequenzaPOS(TestoAnalizzatoPOS1)
    SequenzaPOS2=EstraiSequenzaPOS(TestoAnalizzatoPOS2)
	
    DistFreqPos1=nltk.FreqDist(SequenzaPOS1)
    DistFreqPos2=nltk.FreqDist(SequenzaPOS2)
    
    voc1=GrandezzaVocabolario(frasi1)
    voc2=GrandezzaVocabolario(frasi2) 
    
    FreqBigrammiAggSos1=BigrammiAggSos(TestoAnalizzatoPOS1)
    FreqBigrammiAggSos2=BigrammiAggSos(TestoAnalizzatoPOS2)
    
    FreqBigrammiSosVer1=BigrammiSosVer(TestoAnalizzatoPOS1)
    FreqBigrammiSosVer2=BigrammiSosVer(TestoAnalizzatoPOS2)
        
    listacond1,listacong1,lista_lmi1=CalcolaStatisticheBigrammi(bigrammi1,TestoTokenizzato1) 
    listacond2,listacong2,lista_lmi2=CalcolaStatisticheBigrammi(bigrammi2,TestoTokenizzato2)
    
    
    
    
    print("PROGRAMMA 2")
    
    print()
    print()
    print()
    
     
    probcond1=bigcond(bigrammi1,TestoTokenizzato1,listacond1)
    probcond2=bigcond(bigrammi2,TestoTokenizzato2,listacond2)
    print("I 20 bigrammi del file",trump," con prob. condizionata massima")
    print()
    for l in probcond1:
        print(l)
    print()
    print("I 20 bigrammi del file",biden," con prob. condizionata massima")
    print()
    for e in probcond2:
        print(e)
     
    print()
    print("-"*50)
    print()
            
    probcong1=bigcong(bigrammi1,TestoTokenizzato1,listacong1)
    probcong2=bigcong(bigrammi2,TestoTokenizzato2,listacong2)
    print("I 20 bigrammi del file",trump," con prob. conngiunta massima")
    print()
    for l in probcong1:
        print(l)
    print()
    print("I 20 bigrammi del file",biden," con prob. congiunta massima")
    print()
    for e in probcong2:
        print(e)
        
        
    print()
    print("-"*50)
    print()  
    
    lmi1=biglmi(bigrammi1,TestoTokenizzato1,lista_lmi1)
    lmi2=biglmi(bigrammi2,TestoTokenizzato2,lista_lmi2)
    print("I 20 bigrammi del file",trump," con LMI massima")
    for l in lmi1:
        print(l)
    print()
    print("I 20 bigrammi del file",biden," con LMI massima")
    for e in lmi2:
        print(e) 
    
    print()
    print("-"*50)
    print()
    
    for frase in frasi1:
        tokensFrase1=nltk.word_tokenize(frase)
        bigrammiFrase1=list(bigrams(tokensFrase1))
        
    TopFrase1,Prob1=Markov1(TestoTokenizzato1,DistribuzioneDiFrequenza1,DistDiFreqBig1,bigrammiFrase1,frasi1,voc1)       
    print("la frase del file",trump,"con probabilità più alta:") 
    print()
    print(TopFrase1)
    print("con probabilità di:",Prob1)
    

    
    print()
    print("-"*50)
    print()
    
    for frase in frasi2:
      tokensFrase2=nltk.word_tokenize(frase)
      bigrammiFrase2=list(bigrams(tokensFrase2))
    TopFrase2,Prob2=Markov1(TestoTokenizzato2,DistribuzioneDiFrequenza2,DistDiFreqBig2,bigrammiFrase2,frasi2,voc2)       
    print("la frase del file",biden,"con probabilità più alta:") 
    print()
    print(TopFrase2)
    print("con probabilità di:",Prob2)
    
    print()
    print("-"*50)
    print()
    

    
    print("I 20 bigrammi aggettivo-sostantivo più frequenti del file",trump)
    print()
    BigAggSos20(FreqBigrammiAggSos1)
    
    print()
    print("-"*50)
    print()
    
    print("I 20 bigrammi aggettivo-sostantivo più frequenti del file",biden)
    print()
    BigAggSos20(FreqBigrammiAggSos2)
    
    print()
    print("-"*50)
    print()
    
    print("I 20 bigrammi sostantivo-verbo più frequenti del file",trump)
    print()
    BigSosVer20(FreqBigrammiSosVer1)
    
    print()
    print("-----")
    print()
    
    print("I 20 bigrammi sostantivo-verbo più frequenti del file",biden)
    print()
    BigSosVer20(FreqBigrammiSosVer2)
    
    print()
    print("-"*50)
    print()
    
    print("stampo i primi 10 POS del file", trump,"con la relativa frequenza:")
    print()
    DieciPOS(DistFreqPos1)
    
    print()
    print("-"*50)
    print()
    
    
    print("Stampa i primi 20 sostantivi e i primi 20 verbi più frequenti  del file",trump,"con frequenza:")
    print()
    EstraiFrequenzaTok(TestoAnalizzatoPOS1)
    
    print()
    print("-"*50)
    print()
    
    
    print("stampo i primi 10 POS del file", biden,"con frequenza:")
    print()
    DieciPOS(DistFreqPos2)
    
    print()
    print("-"*50)
    print()
    
    
    print("Stampa i primi 20 sostantivi e i primi 20 verbi più frequenti del file",biden," con relativa frequenza:")
    print()
    EstraiFrequenzaTok(TestoAnalizzatoPOS2)
    
    print()
    print("-"*50)
    print()
    
    
    print("Stampa i 20 NOMI PROPRI di PERSONA del file",trump," più frequenti:")
    print()
    EstraiNEP(TestoAnalizzatoPOS1)
    
    print()
    print("-"*50)
    print()
    
    
    print("Stampa i 20 NOMI PROPRI di PERSONA del file",biden," più frequenti:")
    print()
    EstraiNEP(TestoAnalizzatoPOS2)
    
    print()
    print("-"*50)
    print()
    
      
    print("Stampa i 15 NOMI PROPRI di LUOGO del file",trump," più frequenti:")
    print()
    EstraiNEL(TestoAnalizzatoPOS1)
    
    print()
    print("-"*50)
    print()
    
    
    print("Stampa i 15 NOMI PROPRI di LUOGO del file",biden," più frequenti:")
    print()
    EstraiNEL(TestoAnalizzatoPOS2)
    
    print()

main(sys.argv[1], sys.argv[2])  
