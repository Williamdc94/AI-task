import numpy as np


#features

x = np.array([
    [100, 85, 90],
    [250, 70, 80],
    [80, 95, 95],
    [300, 60, 65],
    [120, 88,85],
])

#labels
y = np.array([
    1,
    0,
    1,
    0,
    1
])

print(x.shape)
print(y.shape)

scores = x[:, 1]
print(scores)
attendance = x[:, 2]
print(attendance)

average_score = np.mean(scores)
print(average_score)

average_attendance = np.mean(attendance)
print(average_attendance)   

print(x[0])