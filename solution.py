

def solution(terrain):
    lignes = len(terrain)
    colonnes = len(terrain[0])
    cote = [[0] * colonnes for _ in range(lignes)]
    meilleur = 0

    for i in range(lignes):
        for j in range(colonnes):
            if terrain[i][j] == 0:
                if i == 0 or j == 0:
                    cote[i][j] = 1
                else:
                    cote[i][j] = 1 + min(cote[i-1][j], cote[i][j-1], cote[i-1][j-1])
                                             
                meilleur = max(meilleur, cote[i][j])

    return meilleur * meilleur