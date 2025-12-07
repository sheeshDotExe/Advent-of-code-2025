from collections import defaultdict

tachyon_manifold = open("luke-7-input.txt").read()

rader = tachyon_manifold.split("\n")

beam_koordinater = defaultdict(lambda: 0)

antall_stier = 0

for rad in rader:
    for x, tegn in enumerate(rad):
        if tegn == "S":
            beam_koordinater[x] += 1
            antall_stier += 1
        elif tegn == "^" and beam_koordinater[x] > 0:
            antall_stier += beam_koordinater[x]
            beam_koordinater[x - 1] += beam_koordinater[x]
            beam_koordinater[x + 1] += beam_koordinater[x]
            beam_koordinater[x] = 0

print(antall_stier)
