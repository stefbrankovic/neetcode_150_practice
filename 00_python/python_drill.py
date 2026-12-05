"""
PYTHON ALATI ZA LEETCODE / HACKERRANK: tutorijal + 15 vežbi (oko 50 min)
=========================================================================

Fajl ima 15 lekcija (0-14). Svaka lekcija ima tri dela:
  1. OBJAŠNJENJE (komentar): šta je alat, kako radi iznutra, zašto ti treba na testu, koliko je brz.
  2. DEMO (funkcija demo_N): primer koji pokreneš i vidiš šta ispisuje.
  3. VEŽBA (funkcija eN): ti napišeš rešenje umesto `pass`.

KAKO SE RADI, za svaku lekciju redom:
  a) Pročitaj objašnjenje.
  b) Pokreni demo i uporedi ispis sa onim što si očekivao:
         python python_drill.py demo 3        (pokreće demo lekcije 3)
  c) Reši vežbu, pa pokreni testove:
         python python_drill.py              (pokazuje OK / FAIL za sve vežbe)
  d) Ako nešto nije jasno, menjaj demo kod i pokreni ponovo. Tako se najbrže uči.

Reči koje se ponavljaju:
  O(1)  = konstantno vreme, ne zavisi od veličine ulaza ("odmah")
  O(n)  = vreme raste linearno sa veličinom ulaza (jedan prolaz kroz listu)
  O(n²) = dve ugnježdene petlje; za n = 100 000 to je 10 milijardi koraka, test ističe (Time Limit Exceeded)
  Na testu je cilj skoro uvek O(n) ili O(n log n).
"""
import sys
from collections import Counter, defaultdict, deque
import heapq


# =============================================================================
# LEKCIJA 0: list comprehension i lambda (koriste se u skoro svim ostalim lekcijama)
# =============================================================================
# LIST COMPREHENSION je kratak zapis petlje koja pravi listu:
#
#     kvadrati = []                          kvadrati = [x * x for x in nums]
#     for x in nums:               ==
#         kvadrati.append(x * x)
#
# Može i sa uslovom:   [x for x in nums if x > 0]   -> samo pozitivni
# Opšti oblik:         [IZRAZ for PROMENLJIVA in KOLEKCIJA if USLOV]
#
# LAMBDA je mala funkcija bez imena, u jednom redu:
#     lambda x: x * 2        je isto što i        def f(x): return x * 2
# Koristi se kada funkciju treba proslediti nekom drugom (najčešće sorted, lekcija 4).
def demo_0():
    nums = [3, -1, 4, -5, 2]
    print("kvadrati:     ", [x * x for x in nums])
    print("samo pozitivni:", [x for x in nums if x > 0])
    dupliraj = lambda x: x * 2
    print("lambda(7):    ", dupliraj(7))


def e0(nums):
    """Vrati listu kvadrata SAMO parnih brojeva iz nums, u jednom redu (list comprehension)."""
    return [x * x for x in nums if x % 2 == 0]

# =============================================================================
# LEKCIJA 1: dict i Counter (brojanje)
# =============================================================================
# DICT (rečnik) čuva parove ključ -> vrednost. Iznutra je to HASH TABELA:
# Python iz ključa izračuna broj (hash) i iz njega zna tačno gde je vrednost.
# Zato su provera "da li postoji ključ" i čitanje O(1), bez obzira na veličinu rečnika.
# Ovo je NAJVAŽNIJA ideja za LeetCode: ako ti treba "da li sam ovo već video" ili
# "koliko puta", rečnik pretvara dve petlje O(n²) u jedan prolaz O(n).
#
# Ručno brojanje rečnikom:
#     cnt = {}
#     for c in s:
#         cnt[c] = cnt.get(c, 0) + 1     # .get(ključ, podrazumevano): ne puca ako ključ ne postoji
#
# COUNTER (iz collections) radi isto u jednom redu: Counter(s).
# Counter je rečnik u kome je vrednost broj pojavljivanja.
# Bitna razlika: za ključ koji ne postoji Counter vraća 0, a običan dict baca KeyError.
# Dva Countera možeš porediti sa ==, što je savršeno za anagrame.
#
# Gde se koristi: Valid Anagram, Top K Frequent, First Unique Character, Majority Element...
def demo_1():
    s = "banana"
    rucno = {}
    for c in s:
        rucno[c] = rucno.get(c, 0) + 1
    print("ručno brojanje:", rucno)
    c = Counter(s)
    print("Counter:       ", c)
    print("c['a'] =", c["a"], "  c['z'] =", c["z"], "  (nema KeyError)")
    print("anagrami?", Counter("listen") == Counter("silent"))


def e1(s):
    """Vrati koliko puta se slovo 'a' pojavljuje u stringu s. Koristi Counter."""
    C = Counter(s)
    return C['a']


# =============================================================================
# LEKCIJA 2: Counter.most_common(k)
# =============================================================================
# most_common(k) vraća k najčešćih elemenata kao LISTU PAROVA (element, broj),
# sortiranu od najčešćeg. Primer: Counter([1,1,2]).most_common(1) -> [(1, 2)]
#
# Parove "raspakuješ" u petlji:   for element, broj in lista_parova: ...
# Ako ti treba samo element:      [element for element, broj in lista_parova]
#
# Gde se koristi: Top K Frequent Elements (današnji zadatak!).
# Napomena: na intervjuu će te pitati i kako bez ovoga (heap, lekcija 7), ali na testu je ovo legalno.
def demo_2():
    nums = [4, 4, 4, 1, 1, 7]
    parovi = Counter(nums).most_common(2)
    print("most_common(2):", parovi)
    for element, broj in parovi:
        print(f"  {element} se javlja {broj} puta")


def e2(nums, k):
    """Vrati listu k najčešćih brojeva (samo brojeve, bez broja ponavljanja)."""
    pairs = Counter(nums).most_common(k)
    return [element for element, broj in pairs]

# =============================================================================
# LEKCIJA 3: defaultdict(list) (grupisanje)
# =============================================================================
# Problem sa običnim rečnikom kad grupišeš:
#     g = {}
#     g["a"].append("apple")     -> KeyError, lista za "a" još ne postoji
# Moraš ručno:  if "a" not in g: g["a"] = []
#
# defaultdict(list) sam napravi praznu listu kad prvi put pristupiš novom ključu.
# Argument (list) je "fabrika": funkcija koja pravi podrazumevanu vrednost.
#   defaultdict(list) -> []      defaultdict(int) -> 0      defaultdict(set) -> set()
#
# Gde se koristi: Group Anagrams (danas!), graf kao lista suseda (graf[u].append(v)).
def demo_3():
    g = defaultdict(list)
    for rec in ["apple", "banana", "avocado"]:
        g[rec[0]].append(rec)       # rec[0] je prvo slovo
    print("defaultdict:", g)
    print("kao običan dict:", dict(g))
    brojac = defaultdict(int)
    brojac["x"] += 1                # radi, jer je početna vrednost 0
    print("defaultdict(int):", dict(brojac))


def e3(words):
    """Grupiši reči po prvom slovu. Vrati OBIČAN dict: {'a': [...], 'b': [...]}, redosled reči zadrži."""
    g = defaultdict(list)
    for rec in words:
        g[rec[0]].append(rec)
    return g



# =============================================================================
# LEKCIJA 4: sorted sa key (sortiranje po pravilu)
# =============================================================================
# sorted(lista) vraća NOVU sortiranu listu, a lista.sort() sortira na mestu. Oba su O(n log n).
#
# key=funkcija kaže PO ČEMU sortiraš: Python pozove funkciju na svakom elementu
# i sortira po onome što ona vrati.
#     sorted(reci, key=len)                  -> po dužini
#     sorted(parovi, key=lambda p: p[1])     -> po drugom elementu para
#
# Više kriterijuma: vrati TUPLE. Tuple se porede element po element:
# prvo prvi; ako su jednaki, onda drugi itd.
#     key=lambda p: (-p[1], p[0])   -> po p[1] OPADAJUĆE (minus obrne redosled brojeva),
#                                      pa kod jednakih po p[0] rastuće
# (Minus radi samo za brojeve. Za opadajuće po stringu koristi reverse=True ili drugi trik.)
#
# Gde se koristi: Merge Intervals (sortiraš po početku), Top K, rangiranje.
def demo_4():
    reci = ["kiwi", "banana", "fig"]
    print("po dužini:", sorted(reci, key=len))
    igraci = [("ana", 7), ("bob", 9), ("cira", 7)]
    print("po poenima:", sorted(igraci, key=lambda p: p[1]))
    print("poeni opad., ime rast.:", sorted(igraci, key=lambda p: (-p[1], p[0])))
    print("poređenje tuple-ova: (1, 'b') < (1, 'c') ->", (1, "b") < (1, "c"))


def e4(pairs):
    """pairs su (ime, poeni). Sortiraj po poenima OPADAJUĆE, a kod istih poena po imenu RASTUĆE."""
    return sorted(pairs, key = lambda p: (-p[1], p[0]))

# =============================================================================
# LEKCIJA 5: deque (red, "queue")
# =============================================================================
# Red (queue) je FIFO: prvi ušao, prvi izašao, kao red u prodavnici.
# Lista nije dobra za red: list.pop(0) pomera SVE ostale elemente za jedno mesto, O(n).
# deque ("deck", double-ended queue) dodaje i skida sa OBA kraja u O(1):
#     q.append(x)      dodaj na kraj           q.popleft()    skini sa početka
#     q.appendleft(x)  dodaj na početak        q.pop()        skini sa kraja
#
# Gde se koristi: BFS (pretraga u širinu): Number of Islands, Rotting Oranges, Level Order Traversal.
# Šablon BFS-a koji ćeš videti u bloku 4:
#     q = deque([start])
#     while q:
#         cvor = q.popleft()
#         for sused in susedi(cvor): q.append(sused)
def demo_5():
    q = deque([1, 2, 3])
    q.append(4)
    print("posle append(4):", q)
    prvi = q.popleft()
    print("popleft() vratio:", prvi, " ostalo:", q)
    print("kao lista:", list(q))


def e5(items):
    """Napravi deque od items, dodaj 99 na kraj, skini prvi element.
    Vrati DVE stvari kao tuple: (skinuti_element, list(ostatak))."""
    q = deque(items)
    q.append(99)
    prvi = q.popleft()
    return (prvi, list(q))


# =============================================================================
# LEKCIJA 6: heapq.nlargest / nsmallest
# =============================================================================
# Kad ti treba samo k najvećih, ne moraš da sortiraš celu listu (O(n log n)).
# heapq.nlargest(k, lista) to radi u O(n log k), što je brže kad je k malo.
#     heapq.nlargest(2, [5, 1, 9]) -> [9, 5]
#     heapq.nsmallest(2, [5, 1, 9]) -> [1, 5]
# Prima i key, kao sorted: heapq.nlargest(k, cnt.keys(), key=cnt.get)
#
# Gde se koristi: Kth Largest Element, Top K Frequent, K Closest Points.
def demo_6():
    nums = [5, 1, 9, 3, 7]
    print("2 najveća:", heapq.nlargest(2, nums))
    print("2 najmanja:", heapq.nsmallest(2, nums))
    cnt = Counter("aaabbc")
    print("2 najčešća slova:", heapq.nlargest(2, cnt.keys(), key=cnt.get))


def e6(nums, k):
    """Vrati k najvećih brojeva, od najvećeg ka manjem."""
    return heapq.nlargest(k, nums)

# =============================================================================
# LEKCIJA 7: heap kao prioritetni red (heappush / heappop)
# =============================================================================
# HEAP je struktura koja UVEK zna najmanji element: on je na h[0].
# Nije sortirana lista; samo je garantovano da je najmanji na vrhu.
#     heapq.heappush(h, x)   dodaj element         O(log n)
#     heapq.heappop(h)       skini i vrati NAJMANJI O(log n)
#     h[0]                   pogledaj najmanji bez skidanja, O(1)
# h je obična Python lista; heapq samo održava redosled.
#
# Python ima samo MIN-heap. Za MAX-heap guraš negativne brojeve:
#     heappush(h, -x) ... najveci = -heappop(h)
#
# Klasičan trik (Kth Largest): drži heap veličine k; kad pređe k, izbaci najmanji.
# Na kraju je h[0] k-ti najveći.
#
# Gde se koristi: Kth Largest, Merge K Sorted Lists, Dijkstra, Top K.
def demo_7():
    h = []
    for x in [5, 1, 9, 3]:
        heapq.heappush(h, x)
        print(f"push {x}: heap = {h}, najmanji h[0] = {h[0]}")
    print("pop:", heapq.heappop(h), " ostalo:", h)
    maxh = []
    for x in [5, 1, 9]:
        heapq.heappush(maxh, -x)
    print("max-heap trik, najveći:", -heapq.heappop(maxh))


def e7(nums):
    """Ubaci sve brojeve u heap jedan po jedan (heappush), pa ih skidaj (heappop) dok heap ne bude prazan.
    Vrati listu u redosledu skidanja. (Primeti da dobijaš sortirano: to je heap sort.)"""
    h = []
    for x in nums:
        heapq.heappush(h, x)
    lista = []
    while h:
        lista.append(heapq.heappop(h))
    return lista

# =============================================================================
# LEKCIJA 8: enumerate (indeks + vrednost)
# =============================================================================
# Umesto:   for i in range(len(nums)): x = nums[i]
# piše se:  for i, x in enumerate(nums):
# Svaki korak daje par (indeks, vrednost).
#
# Gde se koristi: Two Sum (danas!), gde moraš da vratiš INDEKSE, a gledaš VREDNOSTI.
def demo_8():
    for i, x in enumerate(["a", "b", "c"]):
        print(f"indeks {i}: vrednost {x}")


def e8(nums, target):
    """Vrati indeks PRVOG pojavljivanja target u nums, ili -1 ako ga nema. Koristi enumerate."""
    if target not in nums:
        return -1
    else:
        for i, x in enumerate(nums):
            if x == target:
                return i
                #continue




# =============================================================================
# LEKCIJA 9: zip (dve liste paralelno)
# =============================================================================
# zip(a, b) daje parove (a[0], b[0]), (a[1], b[1]), ... i staje na kraju kraće liste.
#     for x, y in zip(a, b): ...
# Trik: zip(nums, nums[1:]) daje susedne parove (nums[0], nums[1]), (nums[1], nums[2]), ...
#
# Gde se koristi: poređenje dva stringa slovo po slovo, susedni elementi, matrice (zip(*m) je transponovanje).
def demo_9():
    imena = ["ana", "bob"]
    poeni = [7, 9]
    for ime, p in zip(imena, poeni):
        print(ime, "->", p)
    nums = [1, 4, 9]
    print("susedni parovi:", list(zip(nums, nums[1:])))
    m = [[1, 2, 3], [4, 5, 6]]
    print("transponovano:", [list(red) for red in zip(*m)])


def e9(a, b):
    """Vrati listu zbirova a[i] + b[i], u jednom redu (list comprehension + zip)."""
    return [x + y for x, y in zip(a, b)]


# =============================================================================
# LEKCIJA 10: set (skup)
# =============================================================================
# SET je kolekcija BEZ duplikata, takođe hash tabela kao dict (samo ključevi, bez vrednosti).
#     x in skup      O(1)        x in lista     O(n)!   <- česta greška koja daje Time Limit Exceeded
#     A & B presek   A | B unija   A - B razlika (ono što je u A, a nije u B)
#     set(lista)     uklanja duplikate
#
# Gde se koristi: Contains Duplicate, Longest Consecutive Sequence, "da li sam ovaj čvor već posetio" u BFS/DFS.
def demo_10():
    lista = [3, 1, 3, 2, 1]
    s = set(lista)
    print("set uklanja duplikate:", s)
    print("ima duplikata?", len(s) != len(lista))
    A, B = {1, 2, 3}, {2, 3, 4}
    print("presek:", A & B, " unija:", A | B, " razlika A-B:", A - B)
    poseceni = set()
    poseceni.add((0, 0))           # koordinate kao tuple, jer lista ne može u set
    print("(0,0) posećen?", (0, 0) in poseceni)


def e10(a, b):
    """a i b su liste. Vrati TRI skupa kao tuple: (presek, unija, razlika a minus b)."""
    A = set(a)
    B = set(b)
    return (A&B, A|B, A-B)


# =============================================================================
# LEKCIJA 11: ord / chr i ''.join (slova kao brojevi, građenje stringa)
# =============================================================================
# Svako slovo ima broj (Unicode kod):  ord('a') -> 97,  chr(97) -> 'a'.
# Slova a-z su uzastopna, pa je  ord(c) - ord('a')  indeks od 0 do 25.
# Trik: umesto rečnika, niz od 26 brojača:
#     cnt = [0] * 26
#     for c in s: cnt[ord(c) - ord('a')] += 1
# (Group Anagrams: tuple(cnt) može biti ključ rečnika.)
#
# Stringovi su NEPROMENLJIVI: s += c pravi novi string svaki put, pa u petlji ispadne O(n²).
# Pravilo: skupljaj delove u listu, pa na kraju ''.join(lista), što je O(n).
#     ''.join(['a', 'b', 'c']) -> 'abc'      ', '.join(['a', 'b']) -> 'a, b'
def demo_11():
    print("ord('a') =", ord("a"), "  chr(98) =", chr(98))
    print("indeks slova 'd':", ord("d") - ord("a"))
    cnt = [0] * 26
    for c in "abca":
        cnt[ord(c) - ord("a")] += 1
    print("26 brojača (prvih 5):", cnt[:5])
    delovi = []
    for c in "xyz":
        delovi.append(c.upper())
    print("join:", "".join(delovi))


def e11(s):
    """Pomeri svako slovo za jedno mesto napred: 'abc' -> 'bcd'. Koristi ord, chr i ''.join."""
    chars = []
    for c in s:
        chars.append(ord(c))

    for i in range(len(chars)):
        chars[i] += 1

    for i in range(len(chars)):
        chars[i] = chr(chars[i])

    return ''.join(chars)



# =============================================================================
# LEKCIJA 12: matrica (2D lista) i ZAMKA sa *
# =============================================================================
# Pravilno:   g = [[0] * m for _ in range(n)]     -> n NEZAVISNIH redova
# POGREŠNO:   g = [[0] * m] * n                   -> n referenci na ISTI red!
# U pogrešnoj verziji g[0][0] = 1 promeni prvi element u SVAKOM redu.
# ([0] * m je u redu jer su brojevi nepromenljivi; problem je samo lista lista.)
#
# Obilazak matrice:  for r in range(len(g)): for c in range(len(g[0])): ...
# Četiri suseda:     for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]: nr, nc = r + dr, c + dc
# Provera granica:   0 <= nr < len(g) and 0 <= nc < len(g[0])
#
# Gde se koristi: ceo blok 4 (Number of Islands, Rotting Oranges, Spiral Matrix, Rotate Image).
def demo_12():
    dobro = [[0] * 3 for _ in range(2)]
    lose = [[0] * 3] * 2
    dobro[0][0] = 1
    lose[0][0] = 1
    print("dobro:", dobro)
    print("loše: ", lose, "  <- promenio se i drugi red!")


def e12(n, m):
    """Napravi n x m matricu nula (PRAVILNO), postavi g[0][0] = 1 i vrati je."""
    g = [[0] * m for r in range(n)]
    g[0][0] = 1
    return g


# =============================================================================
# LEKCIJA 13: čitanje ulaza (HackerRank)
# =============================================================================
# Na LeetCode-u dobiješ funkciju sa argumentima. Na HackerRanku ponekad moraš sam da čitaš
# standardni ulaz (stdin): input() čita JEDAN red kao string.
#     n = int(input())                          -> jedan broj
#     nums = list(map(int, input().split()))    -> red brojeva razdvojenih razmakom
# split() deli string po razmacima; map(int, ...) pretvara svaki deo u ceo broj.
# Ceo ulaz odjednom (brže za veliki ulaz):  podaci = sys.stdin.read().split()
#
# Na testu prvo pogledaj da li je funkcija već data (onda ništa ne čitaš) ili moraš sam.
def demo_13():
    red = "5 -2 10"
    print("split():", red.split())
    print("map int:", list(map(int, red.split())))


def e13(line):
    """line je string tipa '3 10 -2'. Vrati listu celih brojeva."""
    return list(map(int, line.split()))


# =============================================================================
# LEKCIJA 14: slicing (isecanje)
# =============================================================================
# s[i:j]   od indeksa i do j-1 (j NIJE uključen)
# s[:j]    od početka;   s[i:] do kraja;   s[-1] poslednji;   s[-2:] poslednja dva
# s[::-1]  obrnut string/lista (korak -1)
# Radi i za liste. Pravi KOPIJU, što je O(dužina isečka); u petlji pazi na složenost.
#
# Gde se koristi: Valid Palindrome (s == s[::-1]), klizeći prozor, podnizovi.
def demo_14():
    s = "python"
    print("s[1:4] =", s[1:4], "  s[:2] =", s[:2], "  s[-2:] =", s[-2:], "  s[::-1] =", s[::-1])
    print("palindrom 'anavolimilovana'?", "anavolimilovana" == "anavolimilovana"[::-1])


def e14(s):
    """Vrati TRI stvari kao tuple: (obrnut s, karakteri sa indeksima 1 do 3 uključno, poslednja dva karaktera)."""
    return (s[::-1], s[1:4], s[-2:])


# ---------------- testovi i pokretanje, ne menjaj ispod ----------------
TESTS = [
    ("e0", lambda: e0([1, 2, 3, 4]) == [4, 16]),
    ("e1", lambda: e1("banana") == 3),
    ("e2", lambda: e2([1, 1, 1, 2, 2, 3], 2) == [1, 2]),
    ("e3", lambda: e3(["apple", "avocado", "banana"]) == {"a": ["apple", "avocado"], "b": ["banana"]}),
    ("e4", lambda: e4([("a", 2), ("b", 3), ("c", 2)]) == [("b", 3), ("a", 2), ("c", 2)]),
    ("e5", lambda: e5([1, 2, 3]) == (1, [2, 3, 99])),
    ("e6", lambda: e6([5, 1, 9, 3], 2) == [9, 5]),
    ("e7", lambda: e7([5, 1, 9, 3]) == [1, 3, 5, 9]),
    ("e8", lambda: e8([4, 7, 9], 9) == 2 and e8([4], 1) == -1),
    ("e9", lambda: e9([1, 2], [10, 20]) == [11, 22]),
    ("e10", lambda: e10([1, 2, 3], [2, 3, 4]) == ({2, 3}, {1, 2, 3, 4}, {1})),
    ("e11", lambda: e11("abc") == "bcd"),
    ("e12", lambda: e12(2, 3) == [[1, 0, 0], [0, 0, 0]]),
    ("e13", lambda: e13("3 10 -2") == [3, 10, -2]),
    ("e14", lambda: e14("python") == ("nohtyp", "yth", "on")),
]

DEMOS = [demo_0, demo_1, demo_2, demo_3, demo_4, demo_5, demo_6, demo_7,
         demo_8, demo_9, demo_10, demo_11, demo_12, demo_13, demo_14]


def run_tests():
    ok = 0
    for name, test in TESTS:
        try:
            passed = test()
        except Exception as err:
            print(f"{name}: FAIL ({type(err).__name__}: {err})")
            continue
        print(f"{name}: {'OK' if passed else 'FAIL'}")
        ok += bool(passed)
    print(f"\n{ok}/{len(TESTS)} prolazi")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "demo":
        brojevi = [int(a) for a in sys.argv[2:]] or range(len(DEMOS))
        for n in brojevi:
            print(f"\n--- DEMO {n} ---")
            DEMOS[n]()
    else:
        run_tests()