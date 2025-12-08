class Krets:
    def __init__(self):
        self.koblingsbokser = set()
        self.siste_kobling = None

    def legg_til_boks(self, boks):
        for koblingsboks in boks.krets.koblingsbokser:
            self.koblingsbokser.add(koblingsboks)
            koblingsboks.krets = self

    def __len__(self):
        return len(self.koblingsbokser)


class Koblingsboks:
    def __init__(self, koordinater):
        self.koordinater = tuple(map(int, koordinater.split(",")))
        self.krets = Krets()
        self.krets.koblingsbokser.add(self)


koblingsbokser = list(map(Koblingsboks, open("luke-8-input.txt").read().split("\n")))


def euklidisk_avstand(punkt1, punkt2):
    return (
        sum((a - b) ** 2 for a, b in zip(punkt1.koordinater, punkt2.koordinater)) ** 0.5
    )


def finn_avstand_mellom_alle_par(koblingsbokser):
    avstander = dict()
    for i, boks1 in enumerate(koblingsbokser):
        for j, boks2 in enumerate(koblingsbokser):
            if (
                (boks1, boks2) not in avstander
                and (boks2, boks1) not in avstander
                and boks1 != boks2
            ):
                avstand = euklidisk_avstand(boks1, boks2)
                avstander[(boks1, boks2)] = avstand

    sorterte_avstander = sorted(avstander.items(), key=lambda x: x[1])
    return sorterte_avstander


antall_par = 10000
avstander = finn_avstand_mellom_alle_par(koblingsbokser)

for i in range(antall_par):
    minste_avstand = avstander.pop(0)
    boks1, boks2 = minste_avstand[0]
    if boks2 not in boks1.krets.koblingsbokser:
        boks1.krets.legg_til_boks(boks2)
        boks1.krets.siste_kobling = (boks1, boks2)

krets = koblingsbokser[0].krets
siste_kobling = krets.siste_kobling
print(siste_kobling[0].koordinater[0] * siste_kobling[1].koordinater[0])
