### Lecture

GET renvoie toujours les trois produits initiaux.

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
