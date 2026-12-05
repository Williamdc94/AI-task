scores = [30, 35, 40, 75, 80, 85]

cluster_a = 35
cluster_b = 80

for score in scores:
    distance_a = abs(score - cluster_a)
    distance_b = abs(score - cluster_b)

    if distance_a < distance_b:
        print(score, "belongs to Cluster A")
    else:
        print(score, "belongs to Cluster B")