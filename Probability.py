import random
trials = 10000
heads = sum([random.choice(['H', 'T']) == 'H' for _ in range(trials)])
print("P(Head) ≈", heads/trials)
