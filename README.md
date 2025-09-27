# Języki skryptowe - Laboratoria

## Laboratorium 2 – Podstawy Pythona. Praca z funkcjami. Wejście/wyjście standardowe

### Cele dydaktyczne

1. Zapoznanie z podstawowymi metodami budowania abstrakcji w Python
2. Zapoznanie z przetwarzaniem danych z wejścia standardowego

### Zadania

#### 1. Przygotowanie danych

Pobierz plik z logami serwera www Apache NASA Kennedy Space Center WWW we Florydzie. Rozpakuj plik. Każda linia logu zawiera:

- adres/nazwę hosta, który wykonywał żądanie,
- znacznik czasu w formacie "DAY/MON/YYY DD HH:MM:SS [TZ]",
- metodę protokołu HTTP wraz z ścieżką do żądanego zasobu,
- kod odpowiedzi HTTP (200 – w przypadku dostępności zasobu, 302 – zasób przeniesiony tymczasowo, 404 – gdy nie znaleziono),
- liczbę bajtów w odpowiedzi.

#### 2. Czytanie danych z wejścia standardowego

Napisz program, który pozwoli na przetwarzanie kolejnych linii z danych odczytanych z wejścia standardowego:

```bash
python lab_2.py < NASA
```

Niech program wypisuje na wyjście standardowe dane, które zostały przesłane na wejście, a po odczytaniu EOF, niech zakończy działanie.

#### 3. Funkcje

Rozszerz program z zadania 2 o opisane poniżej funkcjonalności w języku Python z uwzględnieniem następujących uwag:

- Niech każda z funkcjonalności będzie zaimplementowana jako funkcja w osobnym pliku.
- Zadbaj o to, aby każda funkcja w programie miała tylko jedną odpowiedzialność.
- Zadbaj o rozdzielenie funkcji przetwarzających dane od funkcji najwyższego poziomu wypisujących tekst na wyjście standardowe.
- W przypadku, gdy kilka funkcjonalności wymaga skorzystania z samych funkcji, umieść je w osobnym module, który będzie ponownie użyty.
- Przed potencjalnie źle sformatowanymi wierszami zabezpiecz się wykorzystując mechanizm wyjątków.

##### Funkcje redukujące:

a. Funkcja, która wypisuje na wyjście standardowe liczbę żądań z kodem:

- 200,
- 302
- 404.

b. Funkcja, która wypisuje sumaryczną liczbę danych wysłanych do hostów podaną w gigabajtach.

c. Funkcja, która wypisuje na wyjście standardowe ścieżkę i rozmiar największego zasobu.

d. Funkcja, wypisująca stosunek pobrań grafiki (zasoby kończące się na _.gif, _.jpg, _.jpeg, _.xbm) do pozostałych zasobów.

##### Funkcje filtrujące:

e. Funkcja, która wypisuje na wyjście standardowe tylko wiersze z kodem odpowiedzi 200.

f. Funkcja, która wypisuje na wyjście standardowe zasoby pobierane pomiędzy 22 a 6 rano.

g. Funkcja, które wypisuje na wyjście standardowe tylko zasoby pobierane w piątek.

h. Funkcja, która wypisuje na wyjście standardowe tylko żądania z Polski (tzn. hostów z nazwą domenową kończącą się .pl).

#### 4. `__main__`

Zapoznaj się z rozdziałem dokumentacji https://docs.python.org/3/library/__main__.html

Zmodyfikuj programy w taki sposób, aby każde wywołanie skryptu z terminalu odbywało się przy użyciu konstrukcji `if __name__ == '__main__':`.

#### 5. Przesyłanie potokowe

Pokaż, że opracowane przez Ciebie funkcje umożliwiają na potokowe przesyłanie danych pomiędzy sobą. Na przykład, w celu wypisania liczby żądań z kodem 404 z Polski.

```bash
cat NASA | python lab_3_h.py | python lab_3_a_c.py
```

_(Uwaga, polecenie powyżej nie będzie działać w CMD na windows ze względu na brak polecenia cat w tej powłoce. W przypadku korzystania z CMD należy użyć np. type.)_

---

## Laboratorium 3 – Podstawowe struktury danych Pythona

### Cele dydaktyczne

Zapoznanie z podstawowymi strukturami danych Pythona: listami, krotkami, słownikami.

### Zadania

#### 1. Przygotowanie i czytanie danych

Wykorzystaj plik z logami serwera webowego z poprzedniego laboratorium i przygotuj skrypt pozwalający odczytywać je z wejścia standardowego.

#### 2. Listy i krotki

a. **Funkcja `read_log`** - Utwórz funkcję read_log, która czyta wszystkie linie z wejścia standardowego i zwraca listę zawierającą poszczególne wpisy. Funkcja powinna:

- Podzielić każdą linię (wpis) na niezależne elementy.
- Dokonać konwersji ciągów znaków na odpowiednie typy danych (np. kod statusu – int, data i czas żądania – datetime.datetime).
- Zapisać każdy wpis (niepustą linię) jako krotkę na liście.
- Zwrócić listę krotek.

b. **Funkcja `sort_log`** - Napisz funkcję sort_log, która:

- przyjmuje dwa parametry:
  1.  listę krotek reprezentującą log oraz
  2.  jeden dodatkowy parametr – liczbę określającą element krotki, według którego zostanie wykonane sortowanie.
- Zaimplementuj mechanizm sortowania listy korzystając z funkcji `sorted()` lub `sort()`.
- Z wykorzystaniem mechanizmu obsługi wyjątków zadbaj o poprawność działania funkcji (np. gdy zostanie podana liczba przekraczająca rozmiar krotki).

c. **Funkcja `get_entries_by_addr`** - Napisz funkcję get_entries_by_addr, która:

- przyjmuje jako parametr listę krotek reprezentującą log,
- przyjmuje jako parametr ciąg znaków reprezentujący adres IP lub nazwę domenową hosta wykonującego żądanie,
- waliduje podany kod statusu,
- zwraca listę wpisów z danym ip.

d. **Funkcja `get_entries_by_code`** - Napisz funkcję get_entries_by_code, która:

- przyjmuje jako parametr listę krotek reprezentującą log,
- przyjmuje jako parametr kod statusu HTTP (np. 200),
- waliduje podany kod statusu,
- zwraca listę wpisów z danym kodem statusu.

e. **Funkcja `get_failed_reads`** - Napisz funkcję get_failed_reads, która:

- przyjmuje jako parametr listę krotek reprezentującą log
- tworzy dwie oddzielne listy zawierające wpisy z kodami statusu HTTP 4xx oraz 5xx.
- przyjmuje opcjonalny parametr logiczny, który określa, czy zwrócić jedną, połączoną listę czy dwie osobne,
- opcjonalnie, łączy dwie listy w jedną
- zwraca odpowiedni wynik

f. **Funkcja `get_entires_by_extension`** - Napisz funkcję get_entires_by_extension, która:

- przyjmuje jako parametr listę krotek reprezentującą log,
- przyjmuje jako parametr ciąg znaków reprezentujący rozszerzenie pliku (np. "jpg")
- zwraca wszystkie wpisy zawierające zapytania o zasoby z danym rozszerzeniem.

g. **Funkcja `print_entries`** - Napisz funkcję print_entries, która wypisuje kolejne krotki z listy przekazanej do niej jako parametr.

#### 3. Słowniki

a. **Funkcja `entry_to_dict`** - Utwórz funkcję entry_to_dict, która:

- przyjmuje na wejściu krotkę reprezentującą pojedynczy wpis
- tworzy słownik, w którym kluczem jest ciąg znaków reprezentujący znaczenie kolejnych pól wpisu, np. "ip", "status code", "datetime", etc. Wartością w słowniku jest wartość danego pola.
- zwraca słownikową reprezentację wpisu

b. **Funkcja `log_to_dict`** - Utwórz funkcję log_to_dict, która:

- przyjmuje na wejściu listę krotek reprezentującą log,
- tworzy słownik, w którym kluczem jest ciąg znaków reprezentujący adres IP lub nazwę domenową hosta wykonującego żądanie. Wartością w tym słowniku powinna być lista wpisów w postaci zwracanej przez funkcję entry_to_dict.
- zwraca słownik zawierający wszystkie wpisy z listy

c. **Funkcja `get_addrs`** - Utwórz funkcję get_addrs, która:

- przyjmuje na wejściu słownik zawierający wszystkie wpisy z listy
- zwraca na wyjściu listę adresów ip lub nazw domenowych, które stanowią klucze słownika

d. **Funkcja `print_dict_entry_dates`** - Utwórz funkcję print_dict_entry_dates, która:

- przyjmuje na wejściu słownik zawierający wszystkie wpisy z listy
- iteruje po elementach słownika
- wyświetla na wyjściu standardowym w czytelny sposób:
  1.  adres ip/nazwę domenową hosta,
  2.  liczbę żądań wykonanych przez danego hosta,
  3.  datę pierwszego i ostatniego żądania wykonanego przez hosta,
  4.  stosunek liczby żądań z kodem 200 do liczby wszystkich żądań

---

## Laboratorium 4 – Zmienne środowiskowe, argumenty linii komend, przetwarzanie plików

### Zadania

#### 1. Zmienne środowiskowe

Napisz skrypt, który wyświetli na wyjście standardowe listę wszystkich zmiennych środowiskowych.
a. Niech skrypt umożliwia uruchomienie go z dowolną liczbą parametrów linii komend. W takim przypadku, należy przefiltrować zmienne do wyświetlenia na wyjściu standardowym. Warunkiem wyświetlania zmiennej i jej wartości jest istnienie parametru, którego wartość zawiera się w nazwie zmiennej.
b. Zmienne powinny być wyświetlone w porządku alfabetycznym.

#### 2. Zmienna PATH

Napisz skrypt, który operuje na zmiennej środowiskowej PATH. Zmienna ta wykorzystywana jest w różnych systemach operacyjnych, m.in. Windows, Linux, Mac OS X. Zmienna ta zawiera katalogi, w których znajdują się pliki wykonywalne, które mogą być uruchamiane bez wpisywania pełnej ścieżki do pliku. Skrypt powinien umożliwić, z wykorzystaniem samodzielnie ustalonych parametrów linii komend, na realizację poniższych funkcjonalności:

a. Wypisanie na wyjście standardowe wszystkich katalogów znajdujących się w zmiennej środowiskowej PATH, każdy w osobnej linii.

b. Wypisanie na wyjście standardowe każdego katalogu znajdującego się w zmiennej środowiskowej PATH wraz z listą wszystkich plików wykonywalnych znajdujących się w tym katalogu.

#### 3. Własna implementacja `tail`

Napisz własną, uproszczoną wersję uniksowego programu tail, który będzie wypisywał na wyjście standardowe ostatnie linie zadanego pliku lub danych przekazanych mu na wejście standardowe. Program powinien:

a. móc być wywołany z argumentem `--lines=n`, gdzie n jest liczbą naturalną określającą liczbę linii do wypisania.

- w przypadku wywołania programu bez tego parametru, program powinien wypisać 10 ostatnich linii.
- w przypadku, gdy plik ma mniej linii, należy wypisać całą zawartość pliku.

b. móc być wywołany:

- przekazując mu danych na wejście standardowe, np. `cat plik.txt | python tail.py`
- z argumentem określającym ścieżkę pliku, który ma być wypisany np. `python tail.py plik.txt`
- w przypadku wywołania łączącego te dwa sposoby, np. `cat plik.py | python tail.py plik.txt` program powinien zignorować dane z wejścia standardowego i wyświetlić dane z pliku.

c. **Wersja rozszerzona (na max. pkt.):** program może dodatkowo przyjąć parametr `--follow`, którego dodanie sprawia, że po wypisaniu zawartości pliku nie kończy działania, lecz czeka na dodanie wierszy do pliku przez inne procesy, a następnie je wyświetla.

#### 4. Program analizy statystycznej plików

Napisz program w ulubionym języku programowania (dowolnym np. C, C++, Rust, Go, Java, Python, PHP, ...) **innym niż Python**, który:

a. czyta z wejścia standardowego ścieżkę do pliku tekstowego

b. analizuje plik tekstowy pod kątem statystycznym, a następnie dla oblicza następujące informacje:

- ścieżka do pliku,
- całkowita liczba znaków,
- całkowita liczba słów,
- liczba wierszy,
- znak występujący najczęściej,
- słowo występujące najczęściej.

c. wynik obliczeń wypisywany jest na wyjście standardowe powinien w formacie _.tsv, _.csv, lub \*.json

d. Następnie, napisz skrypt w języku **Python**, który:

- przyjmuje jako argument linii komend ścieżkę do katalogu w systemie plików,
- z wykorzystaniem modułu subprocess uruchamia napisany powyżej program do obliczeń, przesyłając na wejście standardowe ścieżki do kolejnych plików,
- przetwarza dane wyjściowe kolejnych wywołań programu, zapisując wynik jako listę słowników,
- wypisuje na wyjście standardowe w dowolnym formacie:
  1.  liczbę przeczytanych plików, sumaryczną liczbę znaków, sumaryczną liczbę słów, sumaryczną liczbę wierszy, znak występujący najczęściej, słowo występujące najczęściej.

#### 5. System kopii zapasowych

Z wykorzystaniem programów i poleceń wybranego systemu operacyjnego (np. zip, tar, mv, cp, itd.) oraz modułu subprocess skonstruuj przedstawione poniżej skrypty. Zadbaj o to, by wspólne funkcjonalności dla obu skryptów zostały wyodrębnione do niezależnego modułu.

##### a. skrypt `backup.py` do tworzenia kopii zapasowych, który:

i. przyjmuje jako argument linii komend ścieżkę do katalogu w systemie plików,

ii. tworzy archiwum _.zip lub _.tar.gz zawierające wszystkie pliki z folderu przekazanego jako argument.

1.  niech nazwa pliku ma postać `{timestamp}-{dirname}.{ext}`, gdzie:
    - timestamp - znacznik czasu zawierający kolejno kolejno rok, miesiąc, dzień, godzinę, minutę, sekundę utworzenia pliku,
    - dirname oznacza nazwę katalogu,
    - ext oznacza rozszerzenie pliku z archiwum.

iii. przenosi plik do katalogu o nazwie `.backups` w folderze użytkownika. Jeśli ten folder nie istnieje, program go tworzy.

iv. program pozwala na modyfikację lokalizacji katalogu `.backups` poprzez zmienną środowiskową `BACKUPS_DIR`. Przykładowo, wywołanie programu `BACKUPS_DIR=/home/user/alt_backups python backup.py data` spowoduje wykonanie kopii zapasowej plików z katalogu data oraz zapisanie jej w katalogu `/home/user/alt_backups`.

v. dodatkowo, w katalogu `BACKUPS_DIR` skrypt powinien utworzyć plik zawierający historię wykonanych kopii zapasowych.

1.  Plik powinien mieć format _.csv lub _.json.
2.  W pliku powinien zostać zapisany rekord w wybranym formacie zawierający:
    - datę wykonania kopii zapasowej,
    - pełną lokalizację skopiowanego katalogu
    - nazwę pliku z kopią zapasową.
3.  W przypadku, gdy plik już istnieje, należy zmodyfikować plik, dopisując rekord do pliku.

##### b. skrypt `restore.py` do przywrócenia katalogu z kopii zapasowej:

i. skrypt powinien przyjmować jako argument linii komend ścieżkę do katalogu w systemie plików,

1.  jeżeli ścieżka nie zostanie jawnie podana, należy przyjąć za ścieżkę katalog `.backups` w obecnym katalogu roboczym.

ii. program pozwala na modyfikację lokalizacji katalogu `.backups` poprzez zmienną środowiskową `BACKUPS_DIR`.

iii. po uruchomieniu, skrypt powinien przeanalizować plik z historią wykonanych kopii zapasowych i wyświetlić użytkownikowi ich ponumerowaną listę w kolejności od najmłodszego do najstarszego.

iv. użytkownik powinien wskazać wybraną kopię zapasową do przywrócenia, podając jej numer na wejście standardowe.

v. po wybraniu kopii, skrypt powinien usunąć zawartość katalogu, a następnie rozpakować archiwum zawierające wybraną kopię zapasową do podanej ścieżki.

---

## Laboratorium 5 – Wyrażenia regularne, interfejsy linii komend

### Zadania

#### 1. Przetwarzanie logów SSH

Skonstruuj skrypt, który będzie w stanie:
a. odczytać plik z logami SSH,
b. reprezentować wiersze w wybranej formie (np. strumienia słowników lub nazwanych krotek),
c. przetwarzać dane dla kolejnych wierszy, zgodnie ze specyfikacją określoną w kolejnych zadaniach.

#### 2. Wyrażenia regularne

Z wykorzystaniem wyrażeń regularnych:

a. Napisz funkcję, która przyjmuje na wejściu ciąg znaków określający wiersz, a zwraca na wyjściu wybraną ustrukturalizowaną reprezentację (np. słownik, namedtuple),

b. Napisz funkcję `get_ipv4s_from_log()`, która przyjmuje na wejściu reprezentację wiersza, przy użyciu wyrażeń regularnych wyszukuje w opisie zdarzenia adresy IPv4 i na wyjściu zwraca listę tych adresów.

c. Napisz funkcję `get_user_from_log()`, która przyjmuje na wejściu reprezentację wiersza, a zwraca ciąg znaków określający nazwę użytkownika, którego dotyczy opis zdarzenia w ramach wpisu. W przypadku braku odniesienia do nazwy użytkownika we wpisie, należy zwrócić None

d. Napisz funkcję `get_message_type()`, która przyjmuje na wejściu opis zdarzenia, i zwraca informację określającą, czy jest to wiersz dotyczący: udanego logowania, nieudanego logowania, zamknięcia połączenia, błędnego hasła, błędnej nazwy użytkownika, próby włamania. Dla pozostałych wierszy, zwróć inne.

#### 3. Konfiguracja logowania

Skonfiguruj moduł logging, tak, aby:
a. Po przeczytaniu każdego wiersza logować na poziomie DEBUG liczbę przeczytanych bajtów.
b. Po przeczytaniu wiersza z informacją o udanym zalogowaniu lub zamknięciu połączenia, logować odpowiednią informację w trybie INFO.
c. Po przeczytaniu wiersza z informacą o próbie nieudanego logowania, logować odpowiednią informację w trybie WARNING.
d. Po przeczytania wiersza z informacją o błędzie, logować w trybie ERROR.
e. Po przeczytaniu wiersza z informacją o próbie włamania, logować w trybie CRITICAL.
f. Logi na poziomach DEBUG, INFO, WARNING były wypisywane na stdout, natomiast ERROR i CRITICAL na stderr (wyjście błędu).

#### 4. Analiza statystyczna logów

Korzystając z opracowanych funkcji oraz modułów random, datetime oraz statistics, skonstruuj poniższe funkcje:

a. Funkcja zwracająca n losowo wybranych wpisów z logami dotyczących losowo wybranego użytkownika.

b. Funkcja obliczająca średni czas trwania i odchylenie standardowe czasu trwania połączeń SSH.

- globalnie, dla całego pliku z logami,
- dla każdego użytkownika niezależnie.

c. Funkcja obliczająca użytkowników, którzy logowali się najrzadziej i najczęściej.

#### 5. Interfejs linii komend (CLI)

Korzystając z modułu argparse, zaprojektuj i skonstruuj przyjazny użytkownikowi CLI (ang. command-line interface – interfejs linii komend), który:

a. z wykorzystaniem argumentów:

- umożliwi wskazanie lokalizacji pliku z logiem (wymaganego),

b. pozwoli na określenie minimalnego poziomu logowania (opcjonalnego).

c. z wykorzystaniem podkomend, pozwoli uruchomić niezależnie każdą z funkcjonalności z zadań 2 i 4

### Zadania rozszerzające (na max pkt. – dla ambitnych)

#### 1. Wykrywanie ataków brute-force

Napisz własną funkcję, która będzie analizować logi i wykrywać próby ataku typu brute-force, tj. wielokrotne próby logowania się do serwera poprzez próbę weryfikacji wszystkich kombinacji haseł. Na potrzeby zadania należy przyjąć, że brute force oznacza łańcuch nieudanych połączeń wykonanych w pewnym interwale z tego samego adresu IP. Niech funkcja będzie parametryzowalna, tj.
a. niech pozwala na określenie maksymalnego interwału między kolejnymi połączeniami w ramach łańcucha połączeń,
b. niech pozwala na określenie, czy wykrywać ataki na pojedynczą nazwę użytkownika, czy na wiele.

Funkcja powinna przyjąć na wejście listę reprezentacji kolejnych wierszy i zwrócić na wyjście wykryte próby ataku zawierające: znacznik czasowy, adres IP atakującego i liczbę wykonanych prób ataku. Skonstruuj CLI do uruchomienia tej funkcji.

#### 2. Alternatywne biblioteki CLI

Przejrzyj narzędzia takie jak typer, click, docopt. Wybierz jedno z nich. Skonstruuj kolejny interfejs linii komend z wykorzystaniem wybranego narzędzia, według tego samego projektu, co CLI z zadania 5. Porównaj i przeanalizuj oba interfejsy.

---

## Laboratorium 6 – Programowanie obiektowe w Python

### Zadania

#### 1. Klasa `SSHLogEntry`

Skonstruuj klasę `SSHLogEntry` reprezentującą pojedynczy wpis dziennika SSH. Niech klasa pozwala na reprezentację co najmniej informacji o czasie, opcjonalnej nazwie hosta, surowej treści wpisu, numerze PID. W ramach klasy `SSHLogEntry` zaimplementuj:
a. konstruktor
b. metodę przekształcającą obiekt w ciąg znaków,
c. metodę zwracającą obiekt klasy IPv4Address, jeśli we wpisie wystąpił adres, w przeciwnym wypadku None

#### 2. Klasy dziedziczące

Skonstruuj klasy dziedziczące po `SSHLogEntry`. Klasy powinny reprezentować:
a. **Odrzucenie hasła**¹
b. **Akceptację hasła**²
c. **Błąd**³
d. **Inną informację**

Przeanalizuj wpisy reprezentujące poszczególne rodzaje informacji i wydobądź z nich atrybuty specyfikujące konkretne klasy. Pamiętaj o wywołaniu funkcji `__init__` klasy bazowej.

#### 3. Klasa abstrakcyjna

Korzystając z modułu abc, zdefiniuj `SSHLogEntry` jako klasę abstrakcyjną. Utwórz w niej metodę abstrakcyjną `validate()`. Zaimplementuj tę metodę w każdej z klas dziedziczących w taki sposób, aby weryfikowała, czy zawartość surowej treści wpisu jest zgodna z pozostałymi, wyekstrahowanymi atrybutami. Funkcja w klasie reprezentująca inną informację powinna zawsze zwracać prawdę.

#### 4. Enkapsulacja

W klasie `SSHLogEntry`, określ atrybut reprezentujący surową treść wpisu jako część niepublicznego API.

#### 5. Właściwości (Properties)

W klasie `SSHLogEntry`, zdefiniuj właściwość (property) tylko do odczytu o nazwie `has_ip`, która będzie miała wartość True, gdy we wpisie występuje adres IP, w przeciwnym wypadku False.

#### 6. Metody magiczne

W klasie `SSHLogEntry` zaproponuj implementacje metod magicznych `__repr__`, `__eq__`, `__lt__`, `__gt__`.

#### 7. Klasa `SSHLogJournal`

Utwórz klasę `SSHLogJournal`, która będzie służyła do agregowania `SSHLogEntry` w wewnętrznej liście. Zdefiniuj w niej magiczne metody, takie jak `__len__`, `__iter__` ,`__contains__` tak, aby można było po niej iterować jak po sekwencji. Zdefiniuj metodę `append()`, która przyjmie na wejściu ciąg znaków, utworzy z niego odpowiedni obiekt `SSHLogEntry`, dokona jego walidacji, i doda do wewnętrznej listy. Zdefiniuj metodę, pozwalającą pobrać fragment listę logów wg. wybranego samodzielnie kryterium (np. w wybranym przedziale dat, dla danego IP, etc.).

**Dla ambitnych:**
a. Zdefiniuj metodę `__getitem__` w taki sposób, by z jej użyciem pozyskiwać wpisy po IP, indeksie i dacie. Czy wymaga to zmiany wewnętrznej struktury klasy? Zadbaj, by klasa działała z obiektami typu slice.

#### 8. Kacze typowanie

a. Utwórz klasę `SSHUser` reprezentującą użytkownika. Niech klasa pozwala na przechowywanie informacji o nazwie użytkownika i dacie ostatniego logowania. Zdefiniuj w niej metodę `validate()`, która będzie walidować poprawność nazwy użytkownika.

b. Następnie pobierz kilka instancji `SSHLogEntry` z `SSHLogJournal`. Utwórz kilka instancji klasy `SSHUser`. Przechowaj wszystkie instancje na wspólnej liście.

c. Zademonstruj działanie kaczego typowania poprzez iterację po tej liście i wywoływanie metody `validate()` na obiektach różnego typu.

---

**Przykłady wierszy logów:**

¹ Przykład wiersza reprezentującego odrzucone hasło:

```
Dec 10 06:55:48 LabSZ sshd[24200]: Failed password for invalid user webmaster from 173.234.31.186 port 38926 ssh2
```

² Przykład wiersza reprezentującego zaakceptowane hasło:

```
Dec 10 09:32:20 LabSZ sshd[24680]: Accepted password for fztu from 119.137.62.142 port 49116 ssh2
```

³ Przykład wiersza reprezentującego błąd:

```
Dec 10 11:03:44 LabSZ sshd[25455]: error: Received disconnect from 103.99.0.122: 14: No more user authentication methods available. [preauth]
```

---

## Laboratorium 7 – Elementy programowania funkcyjnego w Python

### Zadania

#### 1. Funkcje bez instrukcji imperatywnych

Nie wykorzystując imperatywnych instrukcji `for`, `while`, `if`¹, opracuj implementację każdej z poniższych funkcji:

a. **Funkcja akronimów** - przyjmuje na wejściu listę ciągów znaków akronim zbudowany z tych ciągów znaków.

```python
>>> acronym(["Zakład", "Ubezpieczeń", "Społecznych"])
ZUS
```

b. **Funkcja mediany** - przyjmuje na wejściu przyjmuje listę liczb i zwraca ich medianę. Funkcja nie może korzystać z modułu statistics ani żadnego innego modułu do obliczeń statystycznych.

```python
>>> median([1,1,19,2,3,4,4,5,1])
3
```

c. **Funkcja pierwiastka metodą Newtona** - obliczająca pierwiastek kwadratowy metodą Netwona. Funkcja przyjmuje na wejściu pierwiastkowaną liczbę _x_ oraz epsilon i zwraca taki _y_, że _y_ ≥ 0 i |*y*² − _x_| < _epsilon_

```python
>>> pierwiastek(3, epsilon = 0.1)
1.75
```

d. **Funkcja słownika alfabetycznego** - przyjmuje na wejściu ciąg znaków, a zwraca na wyjściu słownik, w którym kluczami są znaki występujące alfabetyczne występujące ciągu, a wartościami listy słów zawierających te znaki.

```python
>>> make_alpha_dict("on i ona")
{'o': ['on', 'ona'], 'n': ['on', 'ona'], 'i': ['i'], 'a': ['ona']}
```

e. **Funkcja spłaszczająca listy** - przyjmować listę, której elementami mogą być elementy skalarne lub sekwencje. Spłaszczenie polega na zmianie zagnieżdżonej struktury na jednowymiarową listę zawierającą wszystkie elementy wewnętrznych sekwencji. Spłaszczenie powinno działać na wszystkich poziomach zagnieżdżeń, tzn. wynikowa lista powinna zawierać tylko elementy skalarne. Na potrzeby zadania należy przyjąć, że elementy skalarne to takie, które nie są listami ani krotkami.

```python
>>> flatten([1, [2, 3], [[4, 5], 6]])
[1, 2, 3, 4, 5, 6]
```

#### 2. Funkcje wyższego rzędu

Zaproponuj implementacje następujących funkcji wyższego rzędu przyjmujących predykat `pred` (unarną funkcję zwracającą wartość logiczną), `iterable` (obiekt, po którym można iterować) i potencjalnie `n` - dodatnią liczbę całkowitą.

a. `forall(pred, iterable)` - funkcja zwraca True, jeśli każdy element iterable spełnia predykat pred, w przeciwnym przypadku False,

b. `exists(pred, iterable)` – funkcja zwraca True, jeśli co najmniej jeden element iterable spełnia predykat pred, w przeciwnym przypadku False,

c. `atleast(n, pred, iterable)` – funkcja zwraca True, jeśli co najmniej n elementów iterable spełnia predykat pred, w przeciwnym przypadku False.

d. `atmost(n, pred, iterable)` – funkcja zwraca True, jeśli co najwyżej n elementów iterable spełnia predykat pred, w przeciwnym przypadku False.

#### 3. Protokół iteratora - `PasswordGenerator`

Skonstruuj klasę `PasswordGenerator`, która będzie obsługiwać protokół iteratora. Iterator powinien zwracać kolejne losowo generowane hasła. Iterator powinien mieć następujące metody:

a. `__init__(self, length, charset, count)`: funkcja inicjująca iterator z parametrami:

- długością hasła oraz
- zestawem znaków, z których losowo będą tworzone hasła (domyślnie wszystkie litery alfabetu oraz cyfry),
- maksymalną liczbą haseł do wygenerowania.

b. `__iter__(self)`: metoda zwracająca iterator

c. `__next__(self)`: metoda zwracająca kolejne losowo wygenerowane hasło. Po wygenerowaniu `self.count` haseł, podnieś wyjątek `StopIteration`.

Przetestuj iterator wywołując jawnie wbudowaną funkcję `next()` oraz w ramach pętli for.

#### 4. Generator z domknięciami

Wykorzystując domknięcia, skonstruuj funkcję `make_generator` zwracającą generator. Niech funkcja `make_generator` przyjmuje jako parametr jednoargumentową funkcję `f` i zwraca generator. Generator powinien leniwie obliczać wartości funkcji `f` dla kolejnych argumentów, rozpoczynając od 1.

a. Przetestuj funkcję `make_generator` przekazując jako funkcję `f` samodzielnie zaimplementowaną funkcję reprezentującą znany ciągi liczbowy, np. Fibonacciego, ciąg Catalana, etc.

b. Przetestuj funkcję `make_generator` przekazując jako funkcję `f` wybrane ciągi liczbowe zaimplementowane jako wyrażenia lambda, np. ciągi arytmetyczne, ciągi geometryczne, ciągi potęgowe.

#### 5. Memoizacja z `functools`

Korzystając z modułu functools, utwórz funkcję `make_generator_mem`, która działa tak, jak `make_generator`, ale memoizuje funkcję `f`. Implementację wykonaj w taki sposób, aby uniknąć duplikowania kodu. Zastanów się, czy możliwa jest memoizacja funkcji rekurencyjnych i jak ją zrealizować.

#### 6. Dekorator `log`

Skonstruuj dekorator `log`, który będzie służył do dekorowania funkcji lub klas. Dekoracja ma polegać na logowaniu danych o wywołaniu funkcji z wykorzystaniem modułu logging.

a. Udekorowana funkcja powinna logować informację o czasie wywołania, czasie trwania, nazwie funkcji oraz jej argumentach i wartości zwracanej. Dekorator powinien przyjmować poziom logowania jako argument (np. DEBUG, INFO itp.).

b. W przypadku udekorowania klasy, logowany powinien być fakt jej zainstancjonowania, tzn. utworzenia obiektu.

---

_¹ O ile nie zostaną użyte w ramach tzw. list/dict comprehensions lub operatora ternarnego._

---

## Laboratorium 8 – Programowanie GUI w Python

### Zadania

Korzystając z wybranego zestawu narzędzi do programowania GUI oraz programów z poprzednich list, napisz program z interfejsem graficznym do przeglądania logów serwera HTTP lub SSH. Program powinien być wyposażony w następujące funkcjonalności:

#### 1. Wczytywanie pliku z logami

Program powinien pozwolić na wczytanie pliku z logami.

#### 2. Wyświetlanie listy logów

Po wczytaniu pliku, program powinien wyświetlić wiersze zapisane w pliku w formie listy.

#### 3. Wzorzec master-detail

Program powinien implementować wzorzec master-detail w zakresie przeglądania listy logów oraz wyświetlania szczegółów dotyczących konkretnego loga.

a. **Zbiór danych master** stanowi lista logów, wyświetlana może być surowa treść loga, np. ucięta do 30 znaków i zakończona wielokropkiem.¹

b. **Zbiór danych detail** stanowią atrybuty dotyczące konkretnego loga (np. adres hosta, data, czas, kod statusu, etc.).

c. Wybranie przez użytkownika loga z listy powinno uaktualnić treści w komponentach wyświetlających szczegóły dotyczące konkretnego loga.

#### 4. Filtrowanie czasowe

Program powinien umożliwiać filtrowanie listy logów ze względu na wybrany przedział czasowy.

#### 5. Nawigacja

Program powinien być wyposażony w przyciski "Następny" i "Poprzedni" pozwalające przeglądać kolejne logi. Zachowanie powiązane z kliknięciem tych przycisków powinno być równoważne wybraniu przez użytkownika kolejnego/poprzedniego loga. W przypadku pierwszego/ostatniego loga, przyciski powinny być nieaktywne.

### Wytyczne projektowe

Podczas projektowania aplikacji, zadbaj o to, aby:

- dobrać odpowiednie widżety do wyświetlania potrzebnych informacji (etykiety/pola tekstowe dla danych tekstowych, pola numeryczne dla danych liczbowych, pola wyboru daty dla dat. itd.).
- klasy i funkcje związane z przetwarzaniem logiki aplikacji były odseparowane od klas i funkcji związanych z interfejsem użytkownika.

---

_¹ Zbiór danych master stanowi lista logów, wyświetlana może być surowa treść loga, np. ucięta do 30 znaków i zakończona wielokropkiem._
