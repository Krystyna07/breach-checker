#zadanie1

Linie z log_attempts_total z wyniku wget, wartości dla found="true" i found="false" odczytane z panelu w Grafanie oraz 3-4 zdania: dlaczego etykietą licznika jest tylko found, a nie hash_prefix (dwa powody: prywatność i liczba szeregów czasowych w Prometheusie), co się dzieje z licznikiem po docker compose up -d --build log i dlaczego.


W projektowaniu metryk używa się wyłącznie etykiety found, właśnie z powodu kwestii związanych z prywatnością. Zapisywanie has_prefix w Prometeus pozwalałoby powiązać konkretny prefiks hasha z czasem zapytania, co osłabia anonimowość.Dodatkowo Prometheus traktuje każdą unikalną kombinację nazwy metryki i jej etykiet jako osobny szereg czasowy, a skoro przyjmujemy do etykiety found tylko odpowiedzi true i false, to bedziemy miec tylko dwa ciagi czasowe. Po wykonaniu docker compose up -d --build log licznik resetuje się do zera, ponieważ tworzony jest nowy kontener ze świeżą pamięcią RAM.

#zadanie 2

Odnośnik do zielonego uruchomienia workflow z jobem build-log, wynik kroku Usługa log zapisała próbę skopiowany z logu joba verify oraz 1-2 zdania: 

Dlaczego test dymny sprawdza log usługi log, skoro odpowiedź dla użytkownika i tak przychodzi z backendu?

Test dymny sprawdza usługę logów, ponieważ prawidłowa odpowiedź z backendu nie gwarantuje, że proces logowania zdarzeń działa poprawnie, także często odbywa się on asynchronicznie w tle.

