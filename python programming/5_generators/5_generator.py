import random 
import time

names = ["sham","ram","pratik","aniket","vishal","navnath"]
subjects = ["python","java","cpp","blockchain","web development"]

def people_list(num):
    results = []
    for i in range(num):
        person = {
            "id" : i,
            "name": random.choice(names),
            "subject": random.choice(subjects)
        }
        results.append(person)
    return results

def people_generator(num):
    for i in range(num):
        person = {
            "id" : i,
            "name": random.choice(names),
            "subject": random.choice(subjects)
        }
        yield person

t1 = time.time()
people = people_list(100)
t2 = time.time()
print("Time taken for list : ",t2-t1)

t1 = time.time()
people = people_generator(100)
t2 = time.time()
print("Time taken for generator : ",t2-t1)
