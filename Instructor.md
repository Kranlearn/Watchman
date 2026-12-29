Arreter le process: 

Get-Process pythonw -ErrorAction SilentlyContinue | Stop-Process -Force



Relancer le process:

Start-Process -FilePath 



### **Mode TEST**



cd C:\\Users\\sieri\\Documents\\watchman

python watchman.pyw





### **READ.ME**



\# Watchman



Outil léger de surveillance réseau \*\*Blue Team\*\* sous Windows, écrit en Python. Il détecte en temps réel les connexions actives (`ESTABLISHED`, `SYN\_RECV`), identifie le processus associé, applique des règles de filtrage (IP/CIDR, ports sensibles, bruit éphémère) et journalise les événements au format texte et CSV tout en envoyant des notifications Windows ciblées.



**## Fonctionnalités**



\- \*\*Surveillance en temps réel\*\* via `psutil` (connexions `inet` IPv4/IPv6).

\- \*\*Identification du processus\*\* : récupération du nom de l'exécutable et du PID (avec gestion propre des erreurs `AccessDenied` / `NoSuchProcess`).

\- \*\*Classification par niveau de gravité\*\* :

&#x20; - `CRITIQUE` : ports sensibles d'administration/partage (`22`, `23`, `135`, `139`, `445`, `3389`, `5900`).

&#x20; - `ELEVE` : état `SYN\_RECV` ou ports de services/bases de données (`1433`, `3306`, `5432`, `8080`, `8443`).

&#x20; - `MOYEN` : connexion établie depuis une IP externe non filtrée.

&#x20; - `FAIBLE` : trafic privé/local ou bruit de navigateur connu (`chrome.exe`, `msedge.exe`, `firefox.exe`) sur des ports éphémères (`>= 49152`).

\- \*\*Filtrage avancé\*\* :

&#x20; - Liste blanche d'adresses IP exactes (`IP\_BLANCHES`).

&#x20; - Liste blanche de sous-réseaux CIDR IPv4/IPv6 (`RESEAUX\_BLANCHES`, via `ipaddress.ip\_network`).

&#x20; - Seuil de notification configurable (`NOTIFIER\_SEUILS`).

\- \*\*Double journalisation\*\* :

&#x20; - `alertes\_connexions.log` : historique lisible horodaté.

&#x20; - `alertes\_connexions.csv` : export structuré (séparateur `;`, compatible Excel FR) avec `timestamp`, `niveau`, `statut`, `ip\_distante`, `port\_local`, `processus`, `pid`.

\- \*\*Exécution discrète\*\* : fonctionne en arrière-plan via `watchman.pyw` (`pythonw.exe`), avec démarrage automatique possible au boot de Windows.



#### **## Prérequis**



\- Windows 10/11

\- Python 3.12+

\- Dépendances : `psutil`, `plyer`



\## Installation



```powershell

py -m pip install psutil plyer

