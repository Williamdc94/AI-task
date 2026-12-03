# Each fruit has: 

# weight (grams)
# texture ( 0 = smooth, 1 = rough)

training_data = [ 

    (150, 0.2, "Apple"), (170, 0.1, "Apple"), (160, 0.3, "Apple"), (180, 0.2, "Apple"),

    (130, 0.9, "Orange"), (140, 0.8, "Orange"), (150, 0.85, "Orange"), (135, 0.95, "Orange")
 
    ]
#categorizing the dataset
apples = [
    (weight, texture) for weight, texture, label in training_data if label == "Apple"
]

oranges = [
    (weight, texture) for weight, texture, label in training_data if label == "Orange"
]
#lets calculate the average characteristic of each category also called the centroid
def calculate_centroid(fruits):
    avg_weight = sum(fruit[0] for fruit in fruits) / len(fruits)
    avg_texture = sum(fruit[1] for fruit in fruits) / len(fruits)

    return (avg_weight, avg_texture)

apple_centroid = calculate_centroid(apples)
orange_centroid = calculate_centroid(oranges)

print("Apple centroid: ", apple_centroid)
print("Orange centroid: ", orange_centroid)


#making prediction
def calculate_distance(fruit, centroid):
    weight_difference = fruit[0] - centroid[0]
    texture_difference = fruit[1] - centroid[1]

    return (
        (weight_difference ** 2 + texture_difference ** 2) ** 0.5
    )

def predict_fruit(weight, texture):

    new_fruit = (weight, texture)

    apple_distance = calculate_centroid(new_fruit, apple_centroid)
    print(apple_distance)
    orange_distance = calculate_centroid(new_fruit, orange_centroid)
    print(orange_distance)
    if apple_distance < orange_distance:
        return "Apple"
    return "Orange"


print(predict_fruit(140, 0.90)) 
print(predict_fruit(175, 0.15))



