# Cel i mechaniki gry
Gra ma prezentować strukturę arenową, wybiera się arenę, oraz poziom trudności, następnie pojawia się na niej nasz bohater, wraz z przeciwnikami
|Statystyka|Opis|
|:---|---:|
|Siła|Określa szansę na trafienie oraz obrażenia w walce wręcz|
|Zręczność|Określa szansę na trafienie, obrażenia w walce dystansowej i klasę pancerza|
|Kondycja|Wpływa na ilość pkt życia naszej postaci|
|Magia|Określa obrażenia zadawane magią tj. waleniem spelli z różdżki|
|Siła woli|Określa pkt magii czy ile takich spelli można jebnąć|
|Spryt|Określa liczbę pkt akcji oraz określa jak łatwo trafić krytycznie|

atak odbywa się losując zakres z 1-20 + odpowiedni modyfikator statystyki (Magia trafia zawsze)

trafienia krytyczne są możliwe od zakresu tyle ile wynosi modyfikator z sprytu
tj. mod(spryt)=+1 trafienie krytyczne możliwe gdy baza z losowania wynosi 20
mod (spryt)=+2 trafienie krytyczne możliwe gdy baza z losowania wynosi 19 lub 20 

Aby atak trafił musi on być równy lub większy klasie pancerza

Domyślnie pancerz wynosi 10+Zbroja+mod(zręczność)
Domyślnie zdrowie wynosi dla danych klas:

|Klasa|Podstawowe życie|
|:---|----:|
|Wojownik|12|
|Łotrzyk|10|
|Mag|8|

+modyfikator z kondycji

Modyfikatory liczymy przez dzielenie przez /2 bez reszty zaokrąglając w dół:

11/2=0

13/2=+1
# Struktura gry
mapa składa się z kwadracików o wymiarach 20x50, postać ma dysponować domyślnie 10 pkt akcji, przejście 1 kafelka to 1 punkt akcji, atak ma kosztować 6 pkt akcji, ilość punktów akcji można zwiększyć odpowiednimi statystykami
# Podstawowa struktura kodu (schemat)

# Implementacja funkcjonalności

# Elementy graficzne i dźwiękowe

# Testy i optymalizacja

# Dokumentacja i prezentacja
