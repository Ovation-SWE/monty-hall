import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import catppuccin

def run(trials=100_000, switch=True):
    wins = 0
    for _ in range(trials):
        prize = np.random.randint(0, 3)
        pick  = np.random.randint(0, 3)
        doors = [0, 1, 2]
        possible_opens = [d for d in doors if d != pick and d != prize]
        opened = np.random.choice(possible_opens)
        if switch:
            pick = [d for d in doors if d not in (pick, opened)][0]
        wins += (pick == prize)
    return wins / trials

trials = 100000
stay_winrate = run(trials, switch=False)
switch_winrate = run(trials, switch=True)

mpl.style.use(catppuccin.PALETTE.mocha.identifier)

labels = ["Stay", "Switch"]
win_rates = [stay_winrate, switch_winrate]
plt.bar(labels, win_rates)
plt.ylabel("Win Rate")
plt.title(f"Monty Hall Simulation ({trials:,} trials)")
plt.ylim(0, 1)
plt.show()
