#Nearest Centroid Algorithm

training_data = [
    (30, "Not Qualified"),
    (40, "Not Qualified"),
    (45, "Not Qualified"),
    (65, "Qualified"),
    (75, "Qualified"),
    (40, "Qualified"),
]

qualified =  [ (score) for score, status in training_data if status == "Qualified"]
print(qualified)
rejected = [ (score) for score, status in training_data if status == "Not Qualified"]
print(rejected)

def calculate_centroid(scores):
    centroid = sum(scores)/len(scores)
    return round(centroid, 2)

qualified_centroid = calculate_centroid(qualified)
rejected_centroid =  calculate_centroid(rejected)

print(qualified_centroid)
print(rejected_centroid)

def predict_admission(score):
    distance_rejected = abs(score - rejected_centroid)
    distance_qualified = abs(score - qualified_centroid)
    if distance_qualified < distance_rejected:
        return "Qualified"
    return "Not Qualified"


print("Check if you are Qualified to be admitted:")
student_score = int(input("Enter your Score: "))
print(predict_admission(student_score))