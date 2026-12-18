# Dokumentáció
Saját kubernetes klaszterben készült

## Áttekintés:

A projekt egy kétszintű webalkalmazás Kubernetes környezetben, amely három fő komponensből áll:

**Nginx frontend:** A hivatalos Nginx image-et használja, kiszolgál egy egyszerű HTML oldalt, és reverse proxyként továbbítja az API kéréseket a Python backend felé

**Python backend:** Flask alapú HTTP API, amely visszaad egy üzenetet, a futó Pod információját és CPU igényes műveletet végez.

**Python load generator:** Ugyanazt a Docker image-et használja, mint a backend, de load-generator módban indul. A ConfigMap paraméterei alapján HTTP kéréseket küld a Python backendnek a CPU terheléséhez.

## Architektúra:

![](kepek/arch.png)

## Docker image építés:

A Docker image amit a python elemek használnak a python-app/Dockerfile-ból készült a docker build és docker push parancsokkal

## Kubernetes deployment utasítások:

kubectl create namespace dspz9c

kubectl apply -f yaml/


## 4.4:
### Low load experiment:

![](kepek/4.l.png)

10/1/1 beállítással (REQUEST_INTERVAL / COMPUTE_DURATION / CONCURRENT_REQUESTS)

### Medium load experiment:
![](kepek/4.m.png)

1/5/3 beállítással (REQUEST_INTERVAL / COMPUTE_DURATION / CONCURRENT_REQUESTS)

### High load experiment:
![](kepek/4.h.png)

1/10/10 beállítással (REQUEST_INTERVAL / COMPUTE_DURATION / CONCURRENT_REQUESTS)


## 5:
1. kérdés: 

        CPU request: Garantált minimális CPU lefoglalás
        CPU limit: Maximális CPU használat 

2. kérdés:

        Korlátok miatt nem tud és lassabban fut

3. kérdés:

        Leáll a konténer folyamat és újraindul

4. kérdés:

        A HPA a CPU kihasználtságot a CPU requestek alapján számolja
        
5. kérdés:

        A python backend, mivel ez végzi a számolást

A podok erőforrás használatát az előző pontban demonstráltam


## 6.2:

### A vizsgálat:
![](kepek/6.1.png)

### B vizsgálat:
![](kepek/m2.png)

### C vizsgálat:
![](kepek/l1.png)

### Magyarázat:

A HPA a Podok CPU request értékét veszi 100%-nak, és ehhez viszonyítva számolja ki a CPU-kihasználtságot. Ha ez az érték meghaladja a beállított célértéket a HPA elindítja a felskálázást maximum 5-ig. Ha a terhelés tartósan a célérték alá esik egy idő után visszaskálázást indít.


## 7

![](kepek/7.1.png)

![](kepek/7.2.png)

![](kepek/7.3.png)

![](kepek/7.4.png)

![](kepek/7.5.png)

![](kepek/7.6.png)

### Magyarázat:

**Deployment szerepe**: Deklaratívan kezeli az alkalmazás kívánt állapotát, vezérli a ReplicaSeteket, valamint megoldja a leállás nélküli frissítéseket.

**ReplicaSet szerepe**: Folyamatosan gondoskodik arról, hogy mindig a megadott számú azonos Pod fusson.
        
**Service szerepe**: Stabil IP címet és DNS nevet biztosít a Podoknak.

**Pod törlés**: Mert a Deployment és a ReplicaSet egyből új Podot indít helyette, a Service pedig addig a többi futó Podra irányítja a forgalmat, majd automatikusan beveszi az új Podot, ha kész.

**HPA replica szám törlés után**: A HPA által elvárt replikaszám nem csökken a törlés miatt, mert azonnal pótolódik a hiányzó Pod.


## 8:

![](kepek/8.1.png)

![](kepek/8.2.png)

![](kepek/8.3.png)

![](kepek/8.4.png)

8.3 fejezetet már demonstráltam korábban


## 9:

![](kepek/9.1.png)

![](kepek/9.2.png)

![](kepek/9.3.png)

![](kepek/9.4.png)

![](kepek/9.5.png)

![](kepek/9.6.png)

![](kepek/9.7.png)

![](kepek/9.8.png)

![](kepek/10.3.png)

![](kepek/10.4.png)

![](kepek/10.6.png)

**Magyarázat az F-hez**: A helm uninstall eltávolítja a chart által létrehozott összes Kubernetes erőforrást. Maga a dspz9c namespace viszont megmarad, mert a --create-namespace kapcsolóval létrehozott namespace-eket a Helm nem törli automatikusan.


## 10:

![](kepek/10.1.png)

![](kepek/10.5.png)

![](kepek/10.2.png)