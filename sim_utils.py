import math

def check(name, est, exact, n):
    """Compare a simulated probability with the exact one."""
    se = math.sqrt(exact * (1 - exact) / n)   # standard error of the estimate
    z = (est - exact) / se
    verdict = "OK" if abs(z) < 3 else "LOOK AT YOUR CODE"
    print(f"{name}: sim={est:.4f}  exact={exact:.4f}  z={z:+.2f}  {verdict}")