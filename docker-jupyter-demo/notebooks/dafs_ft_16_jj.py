import random 

### Create a list of buddies in your class 
GROUPS_SIZE = 2
buddies = [
        "Samuel", "Alissiane", "Schuyler", "Valentin", "Stephan",
        "Sarah", "Leonel", "Mohammed", "Prisca", "Rokhaya", "Vincent",
        "Zakia", "Isaac", "Anais"
    ]

random.shuffle(buddies)

#### Match each buddy to a person 
groups = [buddies[x:x+GROUPS_SIZE] for x in range(0, len(buddies), GROUPS_SIZE)]
# buddies[x:x+GROUPS_SIZE]
# 
#  
if len(groups[-1]) ==1:
    # si le dernier groupe [-1] a une seule personne
    alone_person = groups.pop(-1)
    # on retire ce groupe -> .pop(-1)
    groups[-1] += alone_person
    # on rajoute cette personne au groupe précédent

### Print matching buddies
print("Here are your groups")
print("\n")

for i, group in enumerate(groups):
    print(f"group {i}: {group}")
