worksheet = open("luke-6-input.txt").read()
rader = list(worksheet.split("\n"))
operasjoner = rader[-1] + " +"

tall = rader[:-1]

sum_av_alle_operasjoner = 0

operasjon = operasjoner[0]
sum_på_operasjon = 0 if operasjon == "+" else 1

for colonne in range(len(operasjoner) - 1):
    if operasjoner[colonne + 1] != " ":
        sum_av_alle_operasjoner += sum_på_operasjon
        operasjon = operasjoner[colonne + 1]
        sum_på_operasjon = 0 if operasjon == "+" else 1
        continue

    tall_på_rad = ""
    for rad in range(len(tall)):
        tall_på_rad += tall[rad][colonne].replace(" ", "")

    sum_på_operasjon = eval(f"{sum_på_operasjon} {operasjon} {tall_på_rad}")

print(sum_av_alle_operasjoner)
