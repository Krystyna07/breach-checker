#zadanie 1

odnośnik do uruchomienia workflow, w którym build-frontend się nie powiódł (adres strony uruchomienia z zakładki Actions), z linią błędu htmlhint skopiowaną z logu, odnośnik do następnego, zielonego uruchomienia

Dlaczego w tym zielonym uruchomieniu weryfikacja sprawdza obrazy, które trafią na produkcję, a we wcześniejszej wersji pipeline'u tylko jeden z nich?

Przed:

"ERROR: failed to build: failed to solve: process "/bin/sh -c htmlhint index.html" did not complete successfully: exit code: 1
Error: Process completed with exit code 1."

"0.184    /site/index.html
0.184       L14 |        <h1>Breach Checker
0.184                    ^ Tag must be paired, missing: [ </h1> ], start tag match failed [ <h1> ] on line 14. (tag-pair)"

Odp. Bo w jednym zastosowano "COPY --from=lint /site/ /usr/share/nginx/html/" (ten działający), a w drugim "COPY index.html style.css script.js ./"


#zadanie 2 

odnośnik do uruchomienia z nieudanym verify i pominiętym (skipped) promote, odnośnik do następnego, zielonego uruchomienia oraz 2-3 zdania: na co wskazywał latest backendu po nieudanym uruchomieniu i dlaczego to ważne dla kogoś, kto pobiera obraz bez podawania tagu.

- Uruchomienie z nieudanym `verify` i pominiętym (`skipped`) `promote` (commit `53b36f8` z `--bind 127.0.0.1:5000`): https://github.com/Krystyna07/breach-checker/actions/runs/48503908484
- Następne, zielone uruchomienie z udanym `verify` i `promote` (commit `54f331e` z przywróconym `0.0.0.0:5000`): https://github.com/Krystyna07/breach-checker/actions/runs/48504623348

Odp.: Po nieudanym uruchomieniu tag `latest` backendu nadal wskazywał na poprzedni, ostatni zweryfikowany i działający obraz z commita `b22c88e` (`sha256:204b41548365c1aee30334bb0292ebd07fbcb805ad48fb7f7cb5a8137c81d0fa`), ponieważ zepsuty obraz otrzymał wyłącznie tag skrótu commita, a job `promote` został pominięty. Jest to kluczowe dla każdego, kto pobiera obraz bez podawania tagu (Docker domyślnie sięga wtedy po `:latest`), ponieważ gwarantuje, że nie pobierze przypadkowo niesprawnej, niezweryfikowanej wersji aplikacji. Dopiero po przywróceniu poprawnej konfiguracji i przejściu jobu `verify` w kolejnym uruchomieniu `promote` bezpiecznie przesunął tag `latest` na nowy obraz.




#zadanie 3


Wylogowanie:

$ docker logout ghcr.io
Removing login credentials for ghcr.io


docker pull ghcr.io/krystyna07/breach-checker-backend:latest`

latest: Pulling from krystyna07/breach-checker-backend
f7b432e53002: Pulling fs layer
30cf67d7101c: Pulling fs layer
e3e428093f5e: Pulling fs layer
286d8c291daa: Pulling fs layer
c01374fbce15: Pulling fs layer
558cf6e1cc2d: Pulling fs layer
a9c035ec51d8: Pulling fs layer
d85d49323919: Pulling fs layer
83a14706aa6d: Pulling fs layer
30cf67d7101c: Already exists
e3e428093f5e: Already exists
286d8c291daa: Already exists
f7b432e53002: Download complete
30cf67d7101c: Pull complete
558cf6e1cc2d: Download complete
c01374fbce15: Download complete
a9c035ec51d8: Download complete
e3e428093f5e: Pull complete
286d8c291daa: Pull complete
c01374fbce15: Pull complete
558cf6e1cc2d: Pull complete
a9c035ec51d8: Pull complete
d85d49323919: Download complete
d85d49323919: Pull complete
f7b432e53002: Pull complete
83a14706aa6d: Download complete
Digest: sha256:204b41548365c1aee30334bb0292ebd07fbcb805ad48fb7f7cb5a8137c81d0fa
Status: Downloaded newer image for ghcr.io/krystyna07/breach-checker-backend:latest
ghcr.io/krystyna07/breach-checker-backend:latest


docker pull ghcr.io/krystyna07/breach-checker-backend:b22c88e71656e82391c4d00600f0db35b9ad13d0

b22c88e71656e82391c4d00600f0db35b9ad13d0: Pulling from krystyna07/breach-checker-backend
Digest: sha256:204b41548365c1aee30334bb0292ebd07fbcb805ad48fb7f7cb5a8137c81d0fa
Status: Downloaded newer image for ghcr.io/krystyna07/breach-checker-backend:b22c88e71656e82391c4d00600f0db35b9ad13d0
ghcr.io/krystyna07/breach-checker-backend:b22c88e71656e82391c4d00600f0db35b9ad13d0


docker images --digests ghcr.io/krystyna07/breach-checker-backend

REPOSITORY                                  TAG                                        DIGEST                                                                    IMAGE ID       CREATED          SIZE
ghcr.io/krystyna07/breach-checker-backend   b22c88e71656e82391c4d00600f0db35b9ad13d0   sha256:204b41548365c1aee30334bb0292ebd07fbcb805ad48fb7f7cb5a8137c81d0fa   204b41548365   15 minutes ago   212MB
ghcr.io/krystyna07/breach-checker-backend   latest                                     sha256:204b41548365c1aee30334bb0292ebd07fbcb805ad48fb7f7cb5a8137c81d0fa   204b41548365   15 minutes ago   212MB
ghcr.io/krystyna07/breach-checker-backend   1.0.0                                      sha256:dc86765bddad544ee43776e069f40352bdb5d3911a7d09f94a44575e98b99be9   dc86765bddad   7 days ago       211MB

docker push ghcr.io/krystyna07/breach-checker-backend:latest

30cf67d7101c: Layer already exists
e3e428093f5e: Layer already exists
83a14706aa6d: Layer already exists
286d8c291daa: Layer already exists
a9c035ec51d8: Layer already exists
d85d49323919: Layer already exists
c01374fbce15: Layer already exists
558cf6e1cc2d: Layer already exists
f7b432e53002: Layer already exists
latest: digest: sha256:204b41548365c1aee30334bb0292ebd07fbcb805ad48fb7f7cb5a8137c81d0fa size: 2199

W Docker Desktop z włączonym containerd wysłanie niezmienionego tagu kończy się bez błędu, ponieważ sprawdza istnienie warstw za pomoca HEAD, które dla publicznego pakietu działają anonimowo. 

Próba faktycznego zapisu nowego tagu bez logowania zostaje odrzucona przez GHCR:

$ docker push ghcr.io/krystyna07/breach-checker-backend:test-unauth

error from registry: unauthenticated: User cannot be authenticated with the token provided.

Oba tagi mają identyczny digest, co oznacza, że wskazują na ten sam obraz. Z tego powodu drugie docker pull nie pobeirało żadnych warstwa. Po zmianie widoczności pakietu na publiczną pozwala każdemu na anonimowy odczyt bez tokenu, ale każda faktyczna operacja zapisu wymaga uwierzytelnienia - stąd odrzucenie zapisu błędem "unauthenticated" przy push. Token z zakresem "write:packages" w kroku 1 służył właśnie do uwierzytelnienia zapisu i nadania uprawnień.