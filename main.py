import math

def f(x):
	return x +1

def solution_exacte(t):
	return math.exp(t) -1

def euler(n, a, b, x0 =0.0):
    h = (b-a)/n

    x = [0.0] * (n+1)
    x[0] = x0

    for i in range(n):
        x[i+1]=x[i]+h*f(x[i]) 

    return x


def main():
    n, a, b = 10, 0, 1
    x = euler(n, a, b)
    h = (b-a)/n

    for k in range (n+1):
        t=a+k*h
        ex=solution_exacte(t)
        erreur =abs(x[k] - ex)
        print(f"t: {t:.3f},\t euler: {x[k]:.3f}, \t exacte:{ex:.3f}, \t erreur: {erreur:.3f}")


if __name__ == "__main__":
    main()
