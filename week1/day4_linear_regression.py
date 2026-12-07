import numpy as np 

#input; study hours
x = np.array([1,2,3,4,5])

#target; exam scores
y = np.array([30,40,50,60,70])

x_mean = np.mean(x)
y_mean = np.mean(y) 

print("Mean of x:", x_mean)
print("Mean of y:", y_mean)

numerator = np.sum((x - x_mean) * (y - y_mean))
denominator = np.sum((x - x_mean) ** 2)

print("Numerator:", numerator)
print("Denominator:", denominator)

weight = numerator / denominator
bias = y_mean - (weight * x_mean)



def predict(hours):
    return weight * hours + bias

prediction = predict(6)

print("Predicted exam score:", prediction)