"""Random ensembles."""



import numpy as np
from numpy.typing import NDArray
from .rand import rand_ortho_pair
from .qm import states_to_density, rho_to_g
from .hermf import hermfkin



__all__ = (
    'rand_ensembles',
)



def rand_ensembles(D: int, M: int, grade: int=4) \
        -> tuple[tuple[NDArray[object], NDArray[object]],
        NDArray[object], NDArray[object], NDArray[object]]:
    
    v, w = np.empty((M, D+1), object), np.empty((M, D+1), object)
    rho, g = np.empty((M, D+1, D+1), object), np.empty((M, 2*D+1), object)
    T = np.empty((M,), object)
    
    for i in range(M):
        vi, wi = rand_ortho_pair(D+1, grade=grade)
        v[i,...], w[i,...] = tuple(vi), tuple(wi)
        
        rhoi = states_to_density(vi, wi)
        rho[i,...] = rhoi
        g[i,...] = tuple(rho_to_g(rhoi).expand())
        T[i] = (hermfkin(vi) + hermfkin(wi)).expand()
    
    return (v, w), rho, g, T