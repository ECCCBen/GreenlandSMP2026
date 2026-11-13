"""Calculation of density.

This module implements the methods to derive density from SnowMicroPen's signal as described in publication
`Retrieval of snow and soil properties for forward radiative transfer modeling of airborne Ku-band SAR to 
estimate snow water equivalent: the Trail Valley Creek 2018/19 snow experiment
<https://doi.org/10.5194/tc-18-3857-2024>`_ Benoit Montpetit, Joshua King, Julien Meloche, 
Chris Derksen, Paul Siqueira, J. Max Adam, Peter Toose, Mike Brady, 
Anna Wendleder, Vincent Vionnet, and Nicolas R. Leroux publicised in `The Cryosphere
<https://tc.copernicus.org/articles/18/3857/2024/tc-18-3857-2024.html>`_, Volume 18, 2024.
"""

from .. import derivatives
import numpy as np

class Montpetit2024(derivatives.Derivatives):
    def __init__(self):
        """Properties of the parameterization.

        name: Descriptive long name (used in menus etc.)
        shortname: Shortcut name (used in file output etc.)
        window_size: Size of the moving window in mm
        overlap: Overlap factor in %
        """
        self.name = 'Montpetit 2024'
        self.shortname = 'M2024'
        self.window_size = 2
        self.overlap = 50

    def density(self, F_m, LL, lamb, f0, delta):
        """Calculation of density from median of force and element size.

        :param F_m: Median of force in N.
        :param LL: Element size in mm.
        :param lamb: Intensity of point process in mm^-1 (unused in Calonne/Richter).
        :param f0: Mean rupture force in N (unused in Calonne/Richter).
        :param delta: Deflection at rupture in mm (unused in Calonne/Richter).
        :return: density in kg/m^3.
        """
        # Table (4) in publication
        aa = [307.76, 53.81, -44.24, -64.8]
        return aa[0] + aa[1] * np.log(F_m) + aa[2] * np.log(F_m) * LL + aa[3] * LL

    def ssa(self, density, F_m, LL, lamb, f0, delta):
        """Calculation of SSA from density, median of force and element size.

        :param density: Density in kg/m^3
        :param F_m: Median of force in N.
        :param LL: Element size in mm.
        :param lamb: Intensity of point process in mm^-1 (unused in Calonne/Richter).
        :param f0: Mean rupture force in N (unused in Calonne/Richter).
        :param delta: Deflection at rupture in mm (unused in Calonne/Richter).
        :return: SSA value in m^2/kg.
        """
        # Equation (2) in publication
        bb = [2.37, -0.7, -0.06]
        return np.exp(bb[0] + bb[1] * np.log(LL) + bb[2] * np.log(F_m))

derivatives.parameterizations.register(Montpetit2024()) # create instance for all of SMPyn
