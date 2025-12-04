import random
import math

def distancia(p1, p2):
    return math.dist(p1, p2)

def longitud_ruta(ruta, puntos):
    total = 0
    for i in range(len(ruta) - 1):
        total += distancia(puntos[ruta[i]], puntos[ruta[i+1]])
    total += distancia(puntos[ruta[-1]], puntos[ruta[0]])
    return total

def elegir_siguiente(actual, disponibles, feromonas, visibilidad, alpha, beta):
    probs = []
    for j in disponibles:
        tau = feromonas[actual][j] ** alpha
        eta = visibilidad[actual][j] ** beta
        probs.append(tau * eta)
        
    total = sum(probs)
    if total == 0:
        return random.choice(disponibles)
        
    probs = [p / total for p in probs]
    
    r = random.random()
    acumulado = 0
    for idx, p in enumerate(probs):
        acumulado += p
        if r <= acumulado:
            return disponibles[idx]

def construir_ruta(n, feromonas, visibilidad, alpha, beta):
    inicio = random.randrange(n)
    ruta = [inicio]
    disponibles = list(range(n))
    disponibles.remove(inicio)
    actual = inicio
    
    while disponibles:
        siguiente = elegir_siguiente(actual, disponibles, feromonas, visibilidad, alpha, beta)
        ruta.append(siguiente)
        disponibles.remove(siguiente)
        actual = siguiente
        
    return ruta

def aco(puntos, n_hormigas=20, iteraciones=50, alpha=1.0, beta=2.0, rho=0.5, Q=100):
    n = len(puntos)
    
    feromonas = [[1.0 for _ in range(n)] for _ in range(n)]
    
    visibilidad = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j:
                visibilidad[i][j] = 1 / distancia(puntos[i], puntos[j])
            else:
                visibilidad[i][j] = 0
                
    mejor_ruta = None
    mejor_dist = float("inf")
    
    for it in range(iteraciones):
        rutas = []
        distancias = []
        
        for _ in range(n_hormigas):
            ruta = construir_ruta(n, feromonas, visibilidad, alpha, beta)
            d = longitud_ruta(ruta, puntos)
            rutas.append(ruta)
            distancias.append(d)
            
            if d < mejor_dist:
                mejor_dist = d
                mejor_ruta = ruta
                
        for i in range(n):
            for j in range(n):
                feromonas[i][j] *= (1 - rho)
                
        for ruta, d in zip(rutas, distancias):
            deposito = Q / d
            
            for i in range(len(ruta)):
                a = ruta[i]
                b = ruta[(i + 1) % n]
                
                feromonas[a][b] += deposito
                feromonas[b][a] += deposito
                
        print(f"Iteración {it+1}: mejor distancia = {mejor_dist:.3f}")
        
    return mejor_ruta, mejor_dist

if __name__ == "__main__":
    puntos = [
        (0, 0),
        (1, 5),
        (4, 2),
        (6, 6),
        (8, 3),
        (3, 7),
        (7, 1),
    ]
    
    mejor_ruta, mejor_dist = aco(puntos)
    
    print("Mejor ruta:", mejor_ruta)
    print("Distancia total:", mejor_dist)