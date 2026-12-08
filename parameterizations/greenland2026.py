"""Calculation of density.

This module implements the methods to derive density from SnowMicroPen's signal as described in publication 
`Snow Micropenetrometer Measurements in the Accumulation Zone of the Greenland Ice Sheet
<https://doi.org/10.5194/egusphere-2026-7775>`_ Benoit Montpetit, Chris Derksen, Anne M. Solgaard, 
Christopher L. Shields, Baptise Vandercrux, Andreas P. Ahlstrøm, Julien Meloche, Mike Brady, and 
Nanna B. Karlsson:  preprinted in `EGUsphere`
<https://doi.org/10.5194/egusphere-2026-7775>`_, 2026.

"""

from .. import derivatives
import numpy as np

class Greenland2026(derivatives.Derivatives):
    def __init__(self):
        """Properties of the parameterization.

        name: Descriptive long name (used in menus etc.)
        shortname: Shortcut name (used in file output etc.)
        window_size: Size of the moving window in mm
        overlap: Overlap factor in %
        """
        self.name = 'Greenland 2026'
        self.shortname = 'G2026'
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
        # in publication
        aa = [312.97, 45.82, -8.33, -24.33]
        return aa[0] + aa[1] * np.log(F_m) + aa[2] * np.log(F_m) * LL + aa[3] * LL

    # def ssa(self, density, F_m, LL, lamb, f0, delta):
    #     """Calculation of SSA from density, median of force and element size.

    #     :param density: Density in kg/m^3
    #     :param F_m: Median of force in N.
    #     :param LL: Element size in mm.
    #     :param lamb: Intensity of point process in mm^-1 (unused in Calonne/Richter).
    #     :param f0: Mean rupture force in N (unused in Calonne/Richter).
    #     :param delta: Deflection at rupture in mm (unused in Calonne/Richter).
    #     :return: SSA value in m^2/kg.
    #     """
    #     # Equation (2) in publication
    #     bb = [0.57, -18.56, -3.66]
    #     return bb[0] + bb[1] * np.log(LL) + bb[2] * np.log(F_m)

derivatives.parameterizations.register(Greenland2026()) # create instance for all of SMPyn
