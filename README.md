# P2P Chat
Aplikacja umożliwia komunikację dwóch użytkowników przez sieć w modelu peer-to-peer.
Każdy użytkownik podaje nazwę podczas uruchamiania programu.
Każda wysłana wiadomość zawiera nazwę nadawcy.
Program działa do momentu wpisania:
exit
lub
quit

## Wymagania
Python 3.10+

## Uruchomienie
Do sprawdzenia działania program wymaga dwoch wystartowanych instancji. Jedna musi byc serverem, druga musi byc klientem.

### Serwer
python chat.py --listen 5000 --name Alice

### Klient
przyklad
python chat.py --connect 172.19.245.81 5000 --name Bob