from cq.pythonic import *
from random import randint
from fractions import Fraction
import numpy as np
from radicalfield import QuadraticElement235



M: int = 100
N: int = 5



def test_veczero():
    assert isinstance(veczero, tuple) and veczero==()

def test_vecbasis():
    assert vecbasis(0) == (1,)
    assert vecbasis(1) == (0, 1)
    assert vecbasis(2) == (0, 0, 1)
    
    for n in range(20):
        v = vecbasis(n)
        assert isinstance(v, tuple) and len(v) == n+1
        assert all(isinstance(vi, int) for vi in v)
        assert all(vi==0 for vi in v[:-1]) and v[-1]==1

def test_vecpos():
    assert vecpos([+1, -2]) == (+1, -2)
    
    for _ in range(M):
        v = np.random.rand(np.random.randint(0, N))
        assert np.allclose(vecpos(v), +v)

def test_vecneg():
    assert vecneg([+1, -2, +3]) == (-1, +2, -3)
    
    for _ in range(M):
        v = np.random.rand(np.random.randint(0, N))
        assert np.allclose(vecneg(v), -v)

def test_vecadd():
    assert vecadd([1, 2, 3], (4, 5)) == (5, 7, 3)
    
    for _ in range(M):
        v, w = np.random.rand(2, np.random.randint(0, N))
        assert np.allclose(vecadd(v, w), v+w)

def test_vecsub():
    assert vecsub([1, 2, 3], (4, 5)) == (-3, -3, 3)
    
    for _ in range(M):
        v, w = np.random.rand(2, np.random.randint(0, N))
        assert np.allclose(vecsub(v, w), v-w)

def test_vecmul():
    assert vecmul([1, 2, 3], 2) == (2, 4, 6)
    
    for _ in range(M):
        v, a = np.random.rand(np.random.randint(0, N)), np.random.rand()
        assert np.allclose(vecmul(v, a), v*a)

def test_vecrmul():
    assert vecrmul(2, [1, 2, 3]) == (2, 4, 6)
    
    for _ in range(M):
        a, v = np.random.rand(), np.random.rand(np.random.randint(0, N))
        assert np.allclose(vecrmul(a, v), a*v)

def test_vectruediv():
    assert vectruediv([2, 4, 6], 2) == (1, 2, 3)
    
    for _ in range(M):
        v, a = np.random.rand(np.random.randint(0, N)), np.random.rand()
        assert np.allclose(vectruediv(v, a), v/a)

def test_vecfloordiv():
    assert vecfloordiv([3, 4, 7], 2) == (1, 2, 3)
    
    for _ in range(M):
        v = np.random.randint(-100, +100, np.random.randint(0, N))
        a = np.random.randint(-100, +100)
        assert np.allclose(vecfloordiv(v, a), v//a)

def test_vecmod():
    assert vecmod([3, 4, 7], 2) == (1, 0, 1)
    
    for _ in range(M):
        v = np.random.randint(-100, +100, np.random.randint(0, N))
        a = np.random.randint(-100, +100)
        assert np.allclose(vecmod(v, a), v%a)

def test_vecdot():
    assert vecdot([1, 2, 3], [4, 5, 6]) == 32
    
    for _ in range(M):
        v, w = np.random.rand(2, np.random.randint(0, N))
        assert np.isclose(vecdot(v, w), v@w)

def test_vecabsq():
    assert vecabsq([1, 2, 3]) == 14
    
    for _ in range(M):
        v = np.random.rand(np.random.randint(0, N))
        assert np.isclose(vecabsq(v), v@v)


def test_vrandz():
    N = 10000
    for sigma in (10, 20, 40, 80, 160, 320):
        x = vrandz(N, sigma)
        assert abs(np.mean(x)) < 5 * sigma/np.sqrt(N) #std(X_bar)=sigma/sqrt(N), test within 5 sigma
        assert abs(np.var(x)-sigma**2) < 5 * sigma**2*np.sqrt(2/N) #std(X_var)=sigma^2*sqrt(2/N), test within 5 sigma
        #not sure about formulas for X_bar & X_var standard deviations

def test_rand_ortho_pair():
    for _ in range(100):
        N = randint(2, 10)
        v, w = rand_ortho_pair(N)
        
        assert isinstance(v, tuple) and isinstance(w, tuple)
        assert len(v) == len(w) == N
        assert all(isinstance(vi, Fraction) for vi in v)
        assert all(isinstance(wi, Fraction) for wi in w)
        
        assert vecabsq(v) != 0 and vecabsq(w) != 0
        assert vecdot(v, w) == 0



#qe235ker
def test_decompose():
    A = np.array([QuadraticElement235(+1, +2, +3, +5, +6, +10, +15, +30), QuadraticElement235(-1, -2, -3, -5, -6, -10, -15, -30)])
    assert np.array_equal(decompose(A), np.array([
            +1, -1, +2, -2, +3, -3, +5, -5, +6, -6, +10, -10, +15, -15, +30, -30
    ]))

def test_recompose():
    A = np.array([+1, -1, +2, -2, +3, -3, +5, -5, +6, -6, +10, -10, +15, -15, +30, -30])
    assert np.array_equal(recompose(A), np.array([
            QuadraticElement235(+1, +2, +3, +5, +6, +10, +15, +30),
            QuadraticElement235(-1, -2, -3, -5, -6, -10, -15, -30)])
    )
