users = [
    {        "id":0, "name":"Hero"    },
    { "id":1, "name":'Dunn'},
    {'id':2,'name':'Sue'},
    {'id':3,'name':'Chi'},
    {'id':4,'name':'Thor'},
    {'id':5,'name':'Clive'},
    {'id':6,'name':'Hicks'},
    {'id':7,'name':'Devin'},
    {'id':8,'name':'Kate'},
    {'id':9,'name':'Klein'},
]

friendship_pairs = [
    (0,1),(0,2),(1,2),(1,3),(2,3),(3,4),(4,5),
    (5,6),(5,7),(6,8),(7,8),(8,9)
]

# To find all the friendships for user 1
#initialize the dict with an empty list for each user id:
friendships = {user['id']: [] for user in users}



# and loop over the friendship pairs to populate it;
for i, j in friendship_pairs:
    friendships[i].append(j) # add j as a friend of user i
    friendships[j].append(i) # add i as a friend of user j

#print(friendships)

#total number of connections
def number_of_friends(user):
    """How many friends does _user_have?"""
    user_id = user['id']
    friend_ids = friendships[user_id]
    return len(friend_ids)

total_connections = sum(number_of_friends(user) for user in users) # 24
#print(f"total connections:: {total_connections}")

num_users = len(users) #10
avg_connections = total_connections /num_users 

#print (avg_connections)

#create a list (user_id, number_of_friends)
num_friends_by_id = [(user['id'], number_of_friends(user)) for user in users]

num_friends_by_id.sort(key=lambda id_and_friends:id_and_friends[1], reverse=True)

#find the friends of friends
def foaf_ids_bad(user):
    """foaf is shart for friends of a friend"""
    return [foaf_id for friend_id in friendships[user['id']]
            for foaf_id in friendships[friend_id]]

#call the users[0]
"""print(foaf_ids_bad(users[0]))
print(friendships[0])
print(friendships[1])
print(friendships[2])"""

#--------------------------------------------
from collections import Counter
def friends_of_friends(user):
    user_id =user['id']
    return Counter(
        foaf_id
        for friend_id in friendships[user_id]
        for foaf_id in friendships[friend_id]
        if foaf_id != user_id
        and foaf_id not in friendships[user_id]
    )

#print(friends_of_friends(users[3]))
# interest of users (user_id, interest)
interest =[
    (0, "Hadoop"), (0, "Big Data"), (0, "HBase"), (0, "Java"),
(0, "Spark"), (0, "Storm"), (0, "Cassandra"),
(1, "NoSQL"), (1, "MongoDB"), (1, "Cassandra"), (1, "HBase"),
(1, "Postgres"), (2, "Python"), (2, "scikit-learn"), (2, "scipy"),
(2, "numpy"), (2, "statsmodels"), (2, "pandas"), (3, "R"), (3, "Python"),
(3, "statistics"), (3, "regression"), (3, "probability"),
(4, "machine learning"), (4, "regression"), (4, "decision trees"),
(4, "libsvm"), (5, "Python"), (5, "R"), (5, "Java"), (5, "C++"),
(5, "Haskell"), (5, "programming languages"), (6, "statistics"),
(6, "probability"), (6, "mathematics"), (6, "theory"),
(7, "machine learning"), (7, "scikit-learn"), (7, "Mahout"),
(7, "neural networks"), (8, "neural networks"), (8, "deep learning"),
(8, "Big Data"), (8, "artificial intelligence"), (9, "Hadoop"),
(9, "Java"), (9, "MapReduce"), (9, "Big Data")
]

# Write a function that finds users with a certain interest
def data_scientists_who_like(target_interest):
    """Find the ids of all users who like the target interest"""
    return [user_id 
            for user_id, user_interest in interest
            if user_interest == target_interest
            ]

#print(data_scientists_who_like("Big Data"))

users_with_age = [
    (0,"Ramu",24),(1,"Razak",40),(2,"Khadheer",40),(3,"Sathish",35)
]

def age_search(age):
    return [name 
            for id, name, u_age in users_with_age
            if u_age == age]

#print(age_search(35))

#--------------------------------------
from collections import defaultdict
#keys are interests, values are lists of user_ids with that interest
user_ids_by_interest = defaultdict(list)
for user_id, interests in interest:
    user_ids_by_interest[interests].append(user_id)

# Keys are user_ids, values are lists of interests for that user_id.
interests_by_user_id = defaultdict(list)
for user_id, interestt in interest:
    interests_by_user_id[user_id].append(interestt)

def most_common_interests_with(user):
    return Counter(
    interested_user_id
    for interest in interests_by_user_id[user["id"]]
    for interested_user_id in user_ids_by_interest[interest]
    if interested_user_id != user["id"]
    )

#print(most_common_interests_with(users[3]))
# Salaries and Experience
salaries_and_tenures = [
    (83000,8.7),(88000,8.1),
    (48000, 0.7), (76000, 6),
(69000, 6.5), (76000, 7.5),
(60000, 2.5), (83000, 10),
(48000, 1.9), (63000, 4.2)
]

import matplotlib.pyplot as plt

def plot_salary(data):
    salary=[]
    exp=[]
    for sal, ex in data:
        salary.append(sal)
        exp.append(ex)
    plt.scatter(exp, salary)
    plt.xlim([0,12])
    plt.ylim([40000,100000])
    plt.xlabel("Year of Experience")
    plt.ylabel("Salary")
    plt.title('Salary by Years Experience')
    plt.show()
    return "plot printed"

#plot_salary(salaries_and_tenures)
