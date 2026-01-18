import random

def former_groupes(liste_noms, taille_groupe):
    random.shuffle(liste_noms)
    groupes = [] # 

    # Création des groupes de taille p
    for i in range(0, len(liste_noms), taille_groupe): 


        # ex de range = (0, 2, 4, ..., 14)
        slice = liste_noms[i:i + taille_groupe]


        # chaque morceau (slice) devient un groupe
        # morceau 1 -> [0:2], i commence toujours à 0 
        groupes.append(slice)


    # Gestion d'un dernier groupe incomplet (une seule personne)
    if len(groupes[-1]) == 1:
        personne_seule = groupes.pop(-1)
        groupes[-1] += personne_seule


    return groupes


# Exemple d'utilisation
if __name__ == "__main__": 


    # Exécuter ce qui suit uniquement si le fichier est lancé directement
    noms = [
        "Samuel", "Alissiane", "Schuyler", "Valentin", "Stephan",
        "Sarah", "Leonel", "Mohammed", "Prisca", "Rokhaya", "Vincent",
        "Zakia", "Isaac", "Anais"
    ]


    taille = 2  # p = nombre de personnes par groupe


    resultats = former_groupes(noms, taille)
    # resultats est une liste dont on peut énumérer les index et éléments




    for idx, groupe in enumerate(resultats, start=1):# start index at 1
        print(f"Groupe {idx} :", groupe)
