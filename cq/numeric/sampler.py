"""Random ensembles."""



import numpy as np
from numpy.typing import NDArray
from .rand import rand_ortho_pair
from .qm import states_to_density, rho_to_g
from .hermf import hermfkin



__all__ = (
    'rand_ensembles',
)



def rand_ensembles(D: int, M: int) \
        -> tuple[tuple[NDArray[np.float64], NDArray[np.float64]],
        NDArray[np.float64], NDArray[np.float64], NDArray[np.float64]]:
    v, w = rand_ortho_pair(D+1, M)
    rho = states_to_density(v, w)
    g = rho_to_g(rho)
    T = hermfkin(v) + hermfkin(w)
    return (v, w), rho, g, T
