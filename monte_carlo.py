import random
import math
import statistics

def monte_carlo(n, radius):
    hits = 0

    for i in range(n):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)

        if x**2 + y**2 <= radius**2:
            hits += 1

    probability = hits / n
    estimated_pi = (4 * probability) / radius**2

    return hits, probability, estimated_pi

trial_sizes = [1000, 10000, 100000, 1000000]

radius = 1

print("Monte Carlo Simulation")
print("Actual Pi:", math.pi)

for n in trial_sizes: # Loop through trial sizes

    results = []

    print("Number of Trials:", n)


    for experiment in range(10): # Repeat each experiment 10 times

        hits, probability, estimated_pi = monte_carlo(n, radius)

        results.append(estimated_pi)

        print("\nExperiment:", experiment + 1)
        print("Total Trials:", n)
        print("Hits:", hits)
        print("Misses:", n - hits)
        print("Probability:", probability)
        print("Estimated Pi:", estimated_pi)

    mean_pi = statistics.mean(results)# Calculate Mean and Mode
    mode_pi = statistics.multimode(results)

    print("\nMean Pi:", mean_pi)

    if len(set(results)) == len(results):
        print("Mode Pi: No mode")
    else:
        print("Mode Pi:", mode_pi)