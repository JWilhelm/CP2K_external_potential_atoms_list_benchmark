#!/usr/bin/env python3
"""Writes cases/<system>__<case>/run.inp for every case of systems_functions_and_cases.py and, per system,
cases/<system>__no_external_potential/run.inp (the forces and the energy of the force field or of xTB alone).

All runs are RUN_TYPE ENERGY_FORCE and print the forces on all atoms with 10 digits.
"""
import os

from systems_functions_and_cases import CASES, FUNCTIONS, SYSTEMS, cases_of_system

HEAD = """&GLOBAL
  PRINT_LEVEL LOW
  PROJECT run
  RUN_TYPE ENERGY_FORCE
&END GLOBAL
&FORCE_EVAL
"""

PRINT_AND_SUBSYS = """  &PRINT
    &FORCES ON
      NDIGITS 10
    &END FORCES
  &END PRINT
  &SUBSYS
    &CELL
      ABC [bohr] 40.0 40.0 40.0{periodic}
    &END CELL
    &COORD
      UNIT bohr
{coord}
    &END COORD{topology}
  &END SUBSYS
&END FORCE_EVAL
"""

METHOD = {
    "argon_6_atoms": """  METHOD FIST
  &MM
    &FORCEFIELD
      &CHARGE
        ATOM Ar
        CHARGE 0.0
      &END CHARGE
      &NONBONDED
        &LENNARD-JONES
          ATOMS Ar Ar
          EPSILON 119.8
          RCUT 8.4
          SIGMA 3.405
        &END LENNARD-JONES
      &END NONBONDED
    &END FORCEFIELD
    &POISSON
      &EWALD
        EWALD_TYPE none
      &END EWALD
    &END POISSON
  &END MM
""",
    "water_3_molecules": """  METHOD FIST
  &MM
    &FORCEFIELD
      &BEND
        ATOMS H O H
        K [au_e*rad^-2] 0.07
        THETA0 [rad] 1.911
      &END BEND
      &BOND
        ATOMS H O
        K [au_e*au_l^-2] 0.5
        R0 [au_l] 1.81
      &END BOND
      &CHARGE
        ATOM O
        CHARGE -0.82
      &END CHARGE
      &CHARGE
        ATOM H
        CHARGE 0.41
      &END CHARGE
      &NONBONDED
        &LENNARD-JONES
          ATOMS O O
          EPSILON [kcalmol] 0.1554
          RCUT [angstrom] 9.0
          SIGMA [angstrom] 3.166
        &END LENNARD-JONES
        &LENNARD-JONES
          ATOMS O H
          EPSILON [kcalmol] 0.0
          RCUT [angstrom] 9.0
          SIGMA [angstrom] 1.0
        &END LENNARD-JONES
        &LENNARD-JONES
          ATOMS H H
          EPSILON [kcalmol] 0.0
          RCUT [angstrom] 9.0
          SIGMA [angstrom] 1.0
        &END LENNARD-JONES
      &END NONBONDED
    &END FORCEFIELD
    &POISSON
      &EWALD
        ALPHA 0.44
        EWALD_TYPE ewald
        GMAX 21
      &END EWALD
    &END POISSON
  &END MM
""",
    "formaldehyde_water_xtb": """  METHOD QUICKSTEP
  &DFT
    &QS
      METHOD xTB
      &XTB
      &END XTB
    &END QS
    &SCF
      EPS_SCF 1.0E-9
      MAX_SCF 100
      SCF_GUESS MOPAC
      &MIXING
        ALPHA 0.2
        METHOD DIRECT_P_MIXING
      &END MIXING
    &END SCF
  &END DFT
""",
}

PERIODIC = {"argon_6_atoms": "", "water_3_molecules": "", "formaldehyde_water_xtb": "\n      PERIODIC NONE"}
TOPOLOGY = {
    "argon_6_atoms": "",
    "water_3_molecules": "\n    &TOPOLOGY\n      &GENERATE\n        CREATE_MOLECULES\n      &END GENERATE\n    &END TOPOLOGY",
    "formaldehyde_water_xtb": "",
}


def external_potential_sections(sections):
    text = ""
    for atoms_list_lines, function in sections:
        text += "  &EXTERNAL_POTENTIAL\n"
        for line in atoms_list_lines:
            text += f"    ATOMS_LIST {line}\n"
        text += f"    FUNCTION {FUNCTIONS[function]['input']}\n  &END EXTERNAL_POTENTIAL\n"
    return text


for system, atoms in SYSTEMS.items():
    coord = "\n".join(f"      {element} {x:.2f} {y:.2f} {z:.2f}" for element, x, y, z in atoms)
    tail = PRINT_AND_SUBSYS.format(periodic=PERIODIC[system], coord=coord, topology=TOPOLOGY[system])
    inputs = {"no_external_potential": HEAD + METHOD[system] + tail}
    for case in cases_of_system(system):
        inputs[case] = HEAD + external_potential_sections(CASES[case]) + METHOD[system] + tail
    for case, text in inputs.items():
        folder = os.path.join("cases", f"{system}__{case}")
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "run.inp"), "w") as handle:
            handle.write(text)
        print(folder)
