# Lab 12 · Comparaison de Spring Boot, Express.js et Laravel

**À 200 utilisateurs, Express traite 1 510 lectures par seconde, Spring Boot 388 et Laravel 79.** Ce résultat décrit les trois implémentations du lab, avec une limite de 0,5 CPU et 512 Mio par API. La base contient trois produits. Le débit compte aussi les réponses en échec.

[Rapport interactif à télécharger](rapport/index.html) · [Tableau CSV](rapport/comparaison.csv) · [Détail des cycles](rapport/cycles.csv) · [Mesures brutes](evidence) · [Plan JMeter](jmeter/testplan.jmx)

Pour utiliser les onglets du rapport, télécharger le fichier HTML et l’ouvrir dans un navigateur. Le fichier est autonome. Les mêmes valeurs sont présentées ci-dessous.

## Résultats des 24 scénarios

Les 1 282 685 requêtes ont produit 883 échecs, tous sur Laravel à 200 utilisateurs. Les 24 fichiers JTL ont été relus pour vérifier les nombres de requêtes et d’erreurs, la moyenne et le P95.

Les tableaux indiquent la moyenne et le 95ᵉ percentile en millisecondes, le débit en requêtes HTTP par seconde et les ressources moyennes de chaque conteneur applicatif. Le tiret indique l’absence de seuil imposé par le sujet.

![Lectures du catalogue aux quatre paliers](screenshots/lecture.png)

![Écritures aux quatre paliers](screenshots/ecriture.png)

<details>
<summary>Afficher les 24 mesures sous forme de tableaux texte</summary>

### Lecture

GET demande les trois produits initiaux.

| Utilisateurs | API | Moy. (ms) | P95 (ms) | Req/s | Erreurs (%) | CPU (%) | RAM (Mio) | Objectif atteint |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 10 | Spring Boot | 37,79 | 90 | 257,83 | 0,0 | 48,41 | 228,55 | Oui |
| 10 | Express.js | 8,18 | 52 | 1178,57 | 0,0 | 50,38 | 32,71 | Oui |
| 10 | Laravel | 135,76 | 190 | 71,9 | 0,0 | 50,9 | 56,97 | Oui |
| 50 | Spring Boot | 162,09 | 417 | 298,23 | 0,0 | 50,15 | 242,61 | — |
| 50 | Express.js | 35,02 | 80 | 1374,12 | 0,0 | 48,83 | 33,7 | — |
| 50 | Laravel | 463,29 | 508 | 104,02 | 0,0 | 50,12 | 58,5 | — |
| 100 | Spring Boot | 270,99 | 822 | 340,97 | 0,0 | 50,28 | 257,72 | — |
| 100 | Express.js | 102,44 | 173 | 903,51 | 0,0 | 48,58 | 33,81 | — |
| 100 | Laravel | 1019,42 | 1152 | 90,69 | 0,0 | 49,07 | 58,41 | — |
| 200 | Spring Boot | 453,95 | 1418 | 388,38 | 0,0 | 50,43 | 281,46 | — |
| 200 | Express.js | 116,63 | 179 | 1509,95 | 0,0 | 48,93 | 36,48 | — |
| 200 | Laravel | 2180,47 | 5789 | 78,65 | 3,593 | 49,96 | 58,36 | — |

### Écritures

Chaque utilisateur crée un produit, le modifie et le supprime. Le débit compte les requêtes HTTP individuelles.

| Utilisateurs | API | Moy. (ms) | P95 (ms) | Req/s | Erreurs (%) | CPU (%) | RAM (Mio) | Objectif atteint |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 10 | Spring Boot | 32,99 | 77 | 294,05 | 0,0 | 49,48 | 240,57 | — |
| 10 | Express.js | 11,11 | 46 | 865,34 | 0,0 | 48,3 | 33,31 | — |
| 10 | Laravel | 151,27 | 197 | 64,33 | 0,0 | 51,51 | 58,79 | — |
| 50 | Spring Boot | 135,61 | 322 | 356,54 | 0,0 | 50,29 | 256,21 | Oui |
| 50 | Express.js | 46,28 | 87 | 1039,56 | 0,0 | 50,86 | 33,69 | Oui |
| 50 | Laravel | 560,88 | 752 | 85,82 | 0,0 | 47,37 | 59,38 | Non |
| 100 | Spring Boot | 261,29 | 708 | 353,89 | 0,0 | 50,43 | 282,72 | — |
| 100 | Express.js | 132,82 | 195 | 695,63 | 0,0 | 48,54 | 34,88 | — |
| 100 | Laravel | 1084,63 | 1218 | 84,95 | 0,0 | 49,61 | 59,55 | — |
| 200 | Spring Boot | 324,9 | 1006 | 542,87 | 0,0 | 50,23 | 321,63 | Oui |
| 200 | Express.js | 163,03 | 223 | 1080,11 | 0,0 | 50,96 | 36,59 | Oui |
| 200 | Laravel | 2554,81 | 8206 | 67,6 | 6,3713 | 50,03 | 58,97 | Non |


</details>

## Interprétation des résultats

- **Lecture à 10 utilisateurs.** Les trois API restent sous 200 ms en moyenne sans erreur serveur. Le P95 de Laravel atteint déjà 190 ms, contre 90 ms pour Spring Boot et 52 ms pour Express.
- **Écriture à 50 utilisateurs.** Express et Spring Boot respectent les deux seuils. Laravel termine toutes les requêtes, mais sa moyenne de 560,88 ms dépasse les 300 ms demandées.
- **Écriture à 200 utilisateurs.** Express atteint 1 080,11 req/s avec une moyenne de 163,03 ms. Spring Boot atteint 542,87 req/s avec une moyenne de 324,90 ms. Tous deux respectent la cible de 500 ms et de 2 % d’erreurs. Le P95 de Spring Boot atteint toutefois 1 006 ms. Un objectif fixé sur la moyenne seule cache ce ralentissement.
- **Erreurs Laravel.** À 200 utilisateurs, 351 lectures sur 9 769 échouent. En écriture, les 532 échecs sur 8 350 requêtes comprennent 296 erreurs de transport et 236 réponses 404. Après un POST sans identifiant, JMeter utilise la valeur de secours 0. Les 236 réponses 404 concernent toutes ce cas. Les 297 appels de secours sont conservés dans les résultats. [Vérification par thread](scripts/cycles.py).
- **Cycles complets.** Sur le dernier palier, Express réussit 42 948 séquences complètes, Spring Boot 21 531 et Laravel 2 507. Les derniers POST peuvent rester sans DELETE lorsque la minuterie expire. C’est l’une des raisons de la remise à zéro systématique.
- **Ressources.** À 200 utilisateurs en écriture, les trois conteneurs approchent leur plafond CPU. Les moyennes mémoire sont de 36,59 Mio pour Express, 58,97 Mio pour Laravel et 321,63 Mio pour Spring Boot. La faible consommation mémoire de Laravel coexiste ici avec une forte attente côté client.
- **Variabilité.** Le débit GET d’Express passe de 1 374 req/s à 50 utilisateurs à 904 à 100, puis à 1 510 à 200. Les essais proviennent de machines virtuelles distinctes. On ne peut pas attribuer cette variation au seul nombre d’utilisateurs.

### Conclusion

Pour ce petit catalogue, **Express** est le meilleur choix mesuré si le débit et la mémoire priment. **Spring Boot** tient les objectifs d’écriture avec un coût mémoire supérieur et fournit des transactions déclaratives. Pour **Laravel**, la prochaine expérience utile consiste à remplacer le serveur Artisan par plusieurs workers PHP-FPM, à budget de ressources identique. Pour isoler les erreurs de transport, on peut également reprendre la boucle au prochain POST dès que l’identifiant manque, puis comparer les deux protocoles.

## Contrôle fonctionnel

![Résultats Postman et état des services Compose](screenshots/postman.png)

Cette capture présente les sorties de Newman et de Docker Compose obtenues lors du contrôle fonctionnel. Les temps de cette vérification fonctionnelle ne servent pas au calcul des performances sous charge.

## Protocole expérimental

Les [tests fonctionnels](https://github.com/ilhamayouchi/tp12backend/actions/runs/51764960877) démarrent les quatre conteneurs sur une même machine. Les trois API lisent la même base et exécutent les mêmes 18 requêtes avec **30 assertions réussies**. Le dernier GET de chaque dossier vérifie volontairement un 404 après suppression. [Sortie de Newman](evidence/postman/postman.txt) · [État des conteneurs](evidence/postman/services.txt)

Pour les [tests de charge](https://github.com/ilhamayouchi/tp12backend/actions/runs/51764700599), chaque paire « API et nombre d’utilisateurs » dispose de son propre runner Linux, avec uniquement l’API ciblée et MySQL 8. Cette séparation évite que deux services se disputent la même table pendant les mesures. Les machines virtuelles peuvent toutefois différer en performances. Les plafonds Docker, vérifiés par `docker inspect`, s’appliquent au conteneur applicatif. MySQL et le générateur JMeter ne sont pas soumis à ces plafonds.

| Utilisateurs | Montée en charge | Durée programmée par scénario | Seuil du sujet |
| ---: | ---: | ---: | --- |
| 10 | 5 s | 60 s | GET moyen inférieur à 200 ms et zéro 5xx |
| 50 | 10 s | 120 s | Écritures sous 300 ms en moyenne et moins de 1 % d’erreurs |
| 100 | 20 s | 120 s | Aucun seuil chiffré |
| 200 | 30 s | 120 s | Écritures sous 500 ms en moyenne et moins de 2 % d’erreurs |

Les durées et rampes à 100 et 200 utilisateurs sont des choix expérimentaux. La montée est incluse dans la durée. Chaque thread envoie sa requête suivante dès la réponse précédente, sans temps de réflexion. Les utilisateurs simultanés ne correspondent donc pas à un débit imposé.

1. Réinitialisation, vérification des trois lignes et contrôle du cycle CRUD avant chaque essai. Trente lectures de préchauffage puis nouvelle réinitialisation.
2. Lecture GET suivie, dans un second essai, de boucles POST → PUT → DELETE. L’identifiant renvoyé par chaque POST reste dans son thread. Les requêtes en cours peuvent se terminer après la durée programmée. Le dernier cycle peut être incomplet.
3. Le débit est le nombre total de requêtes, échecs compris, divisé par le temps entre le premier départ et la dernière fin. La moyenne et le P95 portent sur les temps écoulés de toutes les requêtes. Le P95 est calculé au rang supérieur sur le JTL trié. Les tableaux de bord JMeter peuvent afficher un percentile différent. Le délai de connexion est de 5 s, celui de réponse de 15 s.
4. Les échantillons `docker stats` horodatés sont filtrés sur la fenêtre de mesure. Les moyennes CPU et mémoire concernent l’API seule. Une valeur proche de 50 % correspond à environ un demi-cœur. Les compteurs réseau et disque sont cumulés et ne doivent pas être additionnés entre deux relevés.

## Maintenabilité

| Implémentation | Où intervenir pour faire évoluer un produit | Conséquence pour la maintenance |
| --- | --- | --- |
| [Spring Boot](springboot/src/main/java/com/example/product) | Entité Product, DTO ProductInput, contrôleur transactionnel et interface JPA | La séparation entre entrée et persistance permet de faire évoluer le contrat. Un nouveau champ doit être recopié dans la création et la modification. |
| [Express.js](express) | Fonction save dans app.js et requêtes paramétrées dans productRepository.js | Le chemin de la requête est court et les opérations SQL visibles. Les listes de colonnes et les règles JavaScript doivent rester synchronisées. |
| [Laravel](laravel/app/Http/Controllers/Api/ProductController.php) | Routes, validation partagée et modèle Eloquent avec attributs autorisés | Le même validateur sert à la création et à la modification. Il faut également mettre à jour les conversions du modèle et sa liste de champs modifiables. |

L’analyse est qualitative. Pour mesurer directement la maintenabilité, on pourrait chronométrer l’ajout d’un champ obligatoire et compter les tests à modifier dans chaque implémentation.

## Limites et suite de l’étude

La charge porte sur trois produits, et un seul passage est effectué par configuration. Les lectures passent avant les écritures. Le préchauffage ne garantit pas la stabilisation du JIT Java ou des caches SQL. Les pools de connexions, le nombre de requêtes SQL par opération et les serveurs HTTP diffèrent. Laravel utilise le serveur de développement Artisan demandé dans le sujet. Les performances observées ne préjugent pas de celles d’un déploiement Nginx et PHP-FPM.

Pour une décision en production, répéter au moins cinq fois chaque essai dans un ordre aléatoire, comparer les médianes et leur dispersion, augmenter la taille du catalogue et séparer le générateur de charge du serveur mesuré.

## Reproduire l’expérience

### 1. Démarrer les trois API

Les dossiers [springboot](springboot), [express](express) et [laravel](laravel) reprennent le catalogue du [TP11](https://github.com/ilhamayouchi/tp11backend). Le code de référence des mesures correspond au commit [5cacbe1](https://github.com/ilhamayouchi/tp12backend/tree/5cacbe1). Pour ce lab, les routes PUT et DELETE complètent les routes de lecture et de création. La collection Lab 12 décrit les cinq opérations. Les fichiers Swagger hérités du TP11 ne couvrent que le périmètre du TP11.

Prérequis pour le démarrage local : un moteur Docker actif, Docker Compose v2 ou supérieur et Node.js 18+ pour générer les secrets locaux. Depuis la racine du dépôt, exécuter les commandes suivantes.

```bash
node scripts/setup.js
docker compose config -q
docker compose up -d --build
docker compose ps
```

MySQL 8 initialise le volume `mysql_data` à partir de [init.sql](init.sql). Les services utilisent un utilisateur MySQL limité à `products_db`. Le port 3306 reste interne au réseau Docker. Le fichier `.env` local doit être conservé avec ce volume.

| Application | Adresse standard | Adresse alternative |
| --- | --- | --- |
| Spring Boot | [8080](http://127.0.0.1:8080/api/products) | [8080](http://127.0.0.1:8080/api/products) |
| Express.js | [3000](http://127.0.0.1:3000/api/products) | [3012](http://127.0.0.1:3012/api/products) |
| Laravel | [8000](http://127.0.0.1:8000/api/products) | [8012](http://127.0.0.1:8012/api/products) |

Si les ports 3000 et 8000 sont déjà utilisés, définir ces deux variables dans PowerShell **avant** de lancer Compose. Les conserver pour les commandes suivantes dans le même terminal.

```powershell
$env:EXPRESS_PORT = "3012"
$env:LARAVEL_PORT = "8012"
```

### 2. Tester la connectivité

Importer [Lab12.postman_collection.json](postman/Lab12.postman_collection.json) dans Postman. Avec les ports alternatifs, importer et sélectionner [cet environnement](postman/ports-alternatifs.postman_environment.json). Lancer les trois dossiers dans l’ordre sur une base initialisée. Chaque dossier vérifie le catalogue, crée un produit, le modifie, le relit, le supprime et vérifie ensuite le code 404.

| id | name | price |
| ---: | --- | ---: |
| 1 | Produit A | 10,99 |
| 2 | Produit B | 15,49 |
| 3 | Produit C | 7,25 |

```bash
npx --yes newman@6.2.3 run postman/Lab12.postman_collection.json
docker compose logs --tail=30 spring express laravel
docker compose down
```

### 3. Mesurer avec JMeter

[Plan JMeter](jmeter/testplan.jmx) · [Scénarios](scripts/bench.sh) · [Réinitialisation](scripts/reset_db.sh) · [Workflow de mesure](.github/workflows/load.yml)

La reproduction la plus proche de l’expérience utilise **Actions → Mesures JMeter → Run workflow**. Les deux champs acceptent des tableaux JSON. Pour une vérification courte, entrer `["express"]` et `[10]`. Les valeurs par défaut lancent les douze combinaisons, chacune comportant une lecture et une série d’écritures. Les exécutions consomment des minutes GitHub Actions.

Pour mesurer sur une machine Linux ou WSL, installer Bash, curl, Python 3, Java 21 et [Apache JMeter 5.6.3](https://jmeter.apache.org/download_jmeter.cgi) avec `jmeter` dans le PATH. Laisser le serveur du TP12 seul sur les ports retenus. Après `node scripts/setup.js`, lancer par exemple une paire de tests.

```bash
./scripts/bench.sh express 10
docker compose down
```

**Attention.** Le script réinitialise la table `products` du conteneur de démonstration `mysql_lab` avant chaque scénario. Réserver cette base aux essais. Archiver les anciens dossiers `results/` avant de répéter la même configuration. La boucle suivante exécute les essais successivement sur la même instance Docker avec remise à zéro entre les scénarios.

```bash
set -e
for api in spring express laravel; do
  for users in 10 50 100 200; do
    ./scripts/bench.sh "$api" "$users"
    docker compose down
  done
done
python3 scripts/audit.py results
python3 scripts/cycles.py results
python3 scripts/report.py results
```

Le rapport autonome est généré dans `rapport/index.html`. Pour contrôler les données archivées sans faire de nouvelle charge, utiliser `python3 scripts/audit.py` puis `python3 scripts/report.py`. Sous Windows, remplacer `python3` par `python`.

### 4. Consulter les données brutes

Chaque dossier [evidence](evidence) contient le catalogue initial, les limites Docker, les JTL compressés, les échantillons CPU, mémoire, réseau et disque, les journaux et les statistiques JMeter. Les journaux applicatifs conservent au maximum 200 lignes par scénario. Un fichier vide indique que le conteneur n’a émis aucune ligne dans l’intervalle. Pour reconstruire un tableau de bord JMeter dans un répertoire neuf, utiliser par exemple cette commande.

```bash
gzip -dc evidence/express-10/WRITE/results.jtl.gz > /tmp/lab12-express.jtl
jmeter -g /tmp/lab12-express.jtl -o /tmp/lab12-express-dashboard
```

## Captures des tableaux de bord JMeter

Les trois captures proviennent des exports JMeter des scénarios d’écriture à 10 utilisateurs. Le temps de réponse moyen et le P95 peuvent être lus séparément pour POST, PUT et DELETE.

### Spring Boot
![Tableau de bord JMeter de Spring Boot](screenshots/jmeter-spring.png)

### Express.js
![Tableau de bord JMeter d’Express](screenshots/jmeter-express.png)

### Laravel
![Tableau de bord JMeter de Laravel](screenshots/jmeter-laravel.png)

