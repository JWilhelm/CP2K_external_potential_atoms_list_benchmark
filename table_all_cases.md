# All test cases

Energy error in Hartree and largest error of a force component in Hartree/bohr (with the number of the atom) against the reference; a run is right when both are below 1e-06. Sections are listed in input order; `all` = section without `ATOMS_LIST`.

| system | sections of the case | MPI ranks | energy error, the current CP2K master | force error, the current CP2K master | the current CP2K master | energy error, with the fix | force error, with the fix | with the fix |
|---|---|---|---|---|---|---|---|---|
| argon_6_atoms__one_section_all_atoms | all: `0.01*X**2 + 0.02*Y**2` | 1 | 0.0e+00 | 4.7e-12 (atom 3) | right | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__one_section_all_atoms | all: `0.01*X**2 + 0.02*Y**2` | 2 | 0.0e+00 | 4.7e-12 (atom 3) | right | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__one_section_atoms_2_5 | 2 5: `0.03*Z**2 + 0.005*X` | 1 | -4.4e-16 | 4.0e-12 (atom 5) | right | -4.4e-16 | 4.0e-12 (atom 5) | right |
| argon_6_atoms__one_section_atoms_2_5 | 2 5: `0.03*Z**2 + 0.005*X` | 2 | -4.4e-16 | 4.0e-12 (atom 5) | right | -4.4e-16 | 4.0e-12 (atom 5) | right |
| argon_6_atoms__all_atoms_then_atoms_2_5 | all: `0.01*X**2 + 0.02*Y**2`; 2 5: `0.03*Z**2 + 0.005*X` | 1 | -1.7e+00 | 5.4e-01 (atom 5) | **wrong** | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atoms_2_5 | all: `0.01*X**2 + 0.02*Y**2`; 2 5: `0.03*Z**2 + 0.005*X` | 2 | -1.7e+00 | 5.4e-01 (atom 5) | **wrong** | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__atoms_2_5_then_all_atoms | 2 5: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2` | 1 | 0.0e+00 | 4.7e-12 (atom 3) | right | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__atoms_2_5_then_all_atoms | 2 5: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2` | 2 | 0.0e+00 | 4.7e-12 (atom 3) | right | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atom_4 | all: `0.01*X**2 + 0.02*Y**2`; 4: `0.03*Z**2 + 0.005*X` | 1 | -3.2e+00 | 6.9e-01 (atom 4) | **wrong** | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atom_4 | all: `0.01*X**2 + 0.02*Y**2`; 4: `0.03*Z**2 + 0.005*X` | 2 | -3.2e+00 | 6.9e-01 (atom 4) | **wrong** | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__atom_4_then_all_atoms | 4: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2` | 1 | 0.0e+00 | 4.7e-12 (atom 3) | right | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__atom_4_then_all_atoms | 4: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2` | 2 | 0.0e+00 | 4.7e-12 (atom 3) | right | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atoms_1_2 | all: `0.01*X**2 + 0.02*Y**2`; 1 2: `0.03*Z**2 + 0.005*X` | 1 | 0.0e+00 | 4.7e-12 (atom 3) | right | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atoms_1_2 | all: `0.01*X**2 + 0.02*Y**2`; 1 2: `0.03*Z**2 + 0.005*X` | 2 | 0.0e+00 | 4.7e-12 (atom 3) | right | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atom_3_and_atoms_5_6_in_two_lines | all: `0.01*X**2 + 0.02*Y**2`; 3, 5 6: `0.03*Z**2 + 0.005*X` | 1 | -5.3e+00 | 7.5e-01 (atom 6) | **wrong** | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atom_3_and_atoms_5_6_in_two_lines | all: `0.01*X**2 + 0.02*Y**2`; 3, 5 6: `0.03*Z**2 + 0.005*X` | 2 | -5.3e+00 | 7.5e-01 (atom 6) | **wrong** | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atoms_3_to_5_as_range | all: `0.01*X**2 + 0.02*Y**2`; 3..5: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 1 | 4.1e-02 | 7.4e-03 (atom 4) | **wrong** | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atoms_3_to_5_as_range | all: `0.01*X**2 + 0.02*Y**2`; 3..5: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 2 | 4.1e-02 | 7.4e-03 (atom 4) | **wrong** | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_twice | all: `0.01*X**2 + 0.02*Y**2`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 1 | 0.0e+00 | 5.0e-12 (atom 3) | right | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_twice | all: `0.01*X**2 + 0.02*Y**2`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 2 | 0.0e+00 | 5.0e-12 (atom 3) | right | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__atoms_1_2_3_then_atoms_2_3_4 | 1 2 3: `0.01*X**2 + 0.02*Y**2`; 2 3 4: `0.03*Z**2 + 0.005*X` | 1 | 0.0e+00 | 4.7e-12 (atom 3) | right | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__atoms_1_2_3_then_atoms_2_3_4 | 1 2 3: `0.01*X**2 + 0.02*Y**2`; 2 3 4: `0.03*Z**2 + 0.005*X` | 2 | 0.0e+00 | 4.7e-12 (atom 3) | right | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atoms_2_3_4_then_atoms_3_4_5 | all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 2 3 4: `0.01*X**2 + 0.02*Y**2`; 3 4 5: `0.03*Z**2 + 0.005*X` | 1 | -5.4e+00 | 6.9e-01 (atom 4) | **wrong** | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atoms_2_3_4_then_atoms_3_4_5 | all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 2 3 4: `0.01*X**2 + 0.02*Y**2`; 3 4 5: `0.03*Z**2 + 0.005*X` | 2 | -5.4e+00 | 6.9e-01 (atom 4) | **wrong** | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__atoms_2_5_then_all_atoms_then_atoms_3_6 | 2 5: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2`; 3 6: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 1 | 2.1e-02 | 6.9e-03 (atom 3) | **wrong** | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__atoms_2_5_then_all_atoms_then_atoms_3_6 | 2 5: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2`; 3 6: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 2 | 2.1e-02 | 6.9e-03 (atom 3) | **wrong** | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__atoms_2_5_then_atoms_3_6_then_all_atoms | 2 5: `0.03*Z**2 + 0.005*X`; 3 6: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; all: `0.01*X**2 + 0.02*Y**2` | 1 | 0.0e+00 | 5.0e-12 (atom 3) | right | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__atoms_2_5_then_atoms_3_6_then_all_atoms | 2 5: `0.03*Z**2 + 0.005*X`; 3 6: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; all: `0.01*X**2 + 0.02*Y**2` | 2 | 0.0e+00 | 5.0e-12 (atom 3) | right | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atom_6_then_atoms_4_5 | all: `0.01*X**2 + 0.02*Y**2`; 6: `0.03*Z**2 + 0.005*X`; 4 5: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 1 | -3.9e+00 | 7.5e-01 (atom 6) | **wrong** | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atom_6_then_atoms_4_5 | all: `0.01*X**2 + 0.02*Y**2`; 6: `0.03*Z**2 + 0.005*X`; 4 5: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 2 | -3.9e+00 | 7.5e-01 (atom 6) | **wrong** | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atoms_5_2 | all: `0.01*X**2 + 0.02*Y**2`; 5 2: `0.03*Z**2 + 0.005*X` | 1 | -1.7e+00 | 5.4e-01 (atom 5) | **wrong** | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atoms_5_2 | all: `0.01*X**2 + 0.02*Y**2`; 5 2: `0.03*Z**2 + 0.005*X` | 2 | -1.7e+00 | 5.4e-01 (atom 5) | **wrong** | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__atom_3_and_atoms_5_6_in_two_lines_then_all_atoms | 3, 5 6: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2` | 1 | 0.0e+00 | 4.7e-12 (atom 3) | right | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__atom_3_and_atoms_5_6_in_two_lines_then_all_atoms | 3, 5 6: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2` | 2 | 0.0e+00 | 4.7e-12 (atom 3) | right | 0.0e+00 | 4.7e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_three_times | all: `0.01*X**2 + 0.02*Y**2`; all: `0.03*Z**2 + 0.005*X`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 1 | 0.0e+00 | 5.0e-12 (atom 3) | right | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_three_times | all: `0.01*X**2 + 0.02*Y**2`; all: `0.03*Z**2 + 0.005*X`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 2 | 0.0e+00 | 5.0e-12 (atom 3) | right | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_twice_then_atoms_2_5 | all: `0.01*X**2 + 0.02*Y**2`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 2 5: `0.03*Z**2 + 0.005*X` | 1 | -1.7e+00 | 5.4e-01 (atom 5) | **wrong** | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_twice_then_atoms_2_5 | all: `0.01*X**2 + 0.02*Y**2`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 2 5: `0.03*Z**2 + 0.005*X` | 2 | -1.7e+00 | 5.4e-01 (atom 5) | **wrong** | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atoms_2_5_then_all_atoms | all: `0.01*X**2 + 0.02*Y**2`; 2 5: `0.03*Z**2 + 0.005*X`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 1 | -1.7e+00 | 5.4e-01 (atom 5) | **wrong** | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__all_atoms_then_atoms_2_5_then_all_atoms | all: `0.01*X**2 + 0.02*Y**2`; 2 5: `0.03*Z**2 + 0.005*X`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 2 | -1.7e+00 | 5.4e-01 (atom 5) | **wrong** | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__atoms_2_5_then_all_atoms_twice | 2 5: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 1 | 0.0e+00 | 5.0e-12 (atom 3) | right | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__atoms_2_5_then_all_atoms_twice | 2 5: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 2 | 0.0e+00 | 5.0e-12 (atom 3) | right | 0.0e+00 | 5.0e-12 (atom 3) | right |
| argon_6_atoms__atoms_2_5_then_atoms_3_6_then_atom_4 | 2 5: `0.03*Z**2 + 0.005*X`; 3 6: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 4: `0.01*X**2 + 0.02*Y**2` | 1 | 0.0e+00 | 4.0e-12 (atom 5) | right | 0.0e+00 | 4.0e-12 (atom 5) | right |
| argon_6_atoms__atoms_2_5_then_atoms_3_6_then_atom_4 | 2 5: `0.03*Z**2 + 0.005*X`; 3 6: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 4: `0.01*X**2 + 0.02*Y**2` | 2 | 0.0e+00 | 4.0e-12 (atom 5) | right | 0.0e+00 | 4.0e-12 (atom 5) | right |
| argon_6_atoms__all_atoms_then_atoms_2_5_then_all_atoms_then_atoms_3_6 | all: `0.01*X**2 + 0.02*Y**2`; 2 5: `0.03*Z**2 + 0.005*X`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 3 6: `0.01*X**2 + 0.02*Y**2` | 1 | -6.3e+00 | 5.4e-01 (atom 5) | **wrong** | 0.0e+00 | 1.5e-11 (atom 6) | right |
| argon_6_atoms__all_atoms_then_atoms_2_5_then_all_atoms_then_atoms_3_6 | all: `0.01*X**2 + 0.02*Y**2`; 2 5: `0.03*Z**2 + 0.005*X`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 3 6: `0.01*X**2 + 0.02*Y**2` | 2 | -6.3e+00 | 5.4e-01 (atom 5) | **wrong** | 0.0e+00 | 1.5e-11 (atom 6) | right |
| water_3_molecules__one_section_all_atoms | all: `0.01*X**2 + 0.02*Y**2` | 1 | 0.0e+00 | 5.0e-12 (atom 5) | right | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__one_section_all_atoms | all: `0.01*X**2 + 0.02*Y**2` | 2 | 0.0e+00 | 5.0e-12 (atom 5) | right | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__one_section_atoms_2_5 | 2 5: `0.03*Z**2 + 0.005*X` | 1 | 4.4e-16 | 4.7e-12 (atom 2) | right | 4.4e-16 | 4.7e-12 (atom 2) | right |
| water_3_molecules__one_section_atoms_2_5 | 2 5: `0.03*Z**2 + 0.005*X` | 2 | 4.4e-16 | 4.7e-12 (atom 2) | right | 4.4e-16 | 4.7e-12 (atom 2) | right |
| water_3_molecules__all_atoms_then_atoms_2_5 | all: `0.01*X**2 + 0.02*Y**2`; 2 5: `0.03*Z**2 + 0.005*X` | 1 | -1.1e+00 | 4.3e-01 (atom 5) | **wrong** | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__all_atoms_then_atoms_2_5 | all: `0.01*X**2 + 0.02*Y**2`; 2 5: `0.03*Z**2 + 0.005*X` | 2 | -1.1e+00 | 4.3e-01 (atom 5) | **wrong** | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__atoms_2_5_then_all_atoms | 2 5: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2` | 1 | 0.0e+00 | 5.0e-12 (atom 5) | right | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__atoms_2_5_then_all_atoms | 2 5: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2` | 2 | 0.0e+00 | 5.0e-12 (atom 5) | right | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__all_atoms_then_atom_4 | all: `0.01*X**2 + 0.02*Y**2`; 4: `0.03*Z**2 + 0.005*X` | 1 | -8.1e-01 | 3.9e-01 (atom 4) | **wrong** | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__all_atoms_then_atom_4 | all: `0.01*X**2 + 0.02*Y**2`; 4: `0.03*Z**2 + 0.005*X` | 2 | -8.1e-01 | 3.9e-01 (atom 4) | **wrong** | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__atom_4_then_all_atoms | 4: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2` | 1 | 0.0e+00 | 5.0e-12 (atom 5) | right | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__atom_4_then_all_atoms | 4: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2` | 2 | 0.0e+00 | 5.0e-12 (atom 5) | right | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__all_atoms_then_atoms_1_2 | all: `0.01*X**2 + 0.02*Y**2`; 1 2: `0.03*Z**2 + 0.005*X` | 1 | 0.0e+00 | 5.0e-12 (atom 5) | right | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__all_atoms_then_atoms_1_2 | all: `0.01*X**2 + 0.02*Y**2`; 1 2: `0.03*Z**2 + 0.005*X` | 2 | 0.0e+00 | 5.0e-12 (atom 5) | right | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__all_atoms_then_atom_3_and_atoms_5_6_in_two_lines | all: `0.01*X**2 + 0.02*Y**2`; 3, 5 6: `0.03*Z**2 + 0.005*X` | 1 | -2.3e+00 | 4.4e-01 (atom 6) | **wrong** | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__all_atoms_then_atom_3_and_atoms_5_6_in_two_lines | all: `0.01*X**2 + 0.02*Y**2`; 3, 5 6: `0.03*Z**2 + 0.005*X` | 2 | -2.3e+00 | 4.4e-01 (atom 6) | **wrong** | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__all_atoms_then_atoms_3_to_5_as_range | all: `0.01*X**2 + 0.02*Y**2`; 3..5: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 1 | 7.2e-02 | 6.9e-03 (atom 2) | **wrong** | 0.0e+00 | 4.1e-12 (atom 4) | right |
| water_3_molecules__all_atoms_then_atoms_3_to_5_as_range | all: `0.01*X**2 + 0.02*Y**2`; 3..5: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 2 | 7.2e-02 | 6.9e-03 (atom 2) | **wrong** | 0.0e+00 | 4.1e-12 (atom 4) | right |
| water_3_molecules__all_atoms_twice | all: `0.01*X**2 + 0.02*Y**2`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 1 | 0.0e+00 | 4.4e-12 (atom 6) | right | 0.0e+00 | 4.4e-12 (atom 6) | right |
| water_3_molecules__all_atoms_twice | all: `0.01*X**2 + 0.02*Y**2`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 2 | 0.0e+00 | 4.4e-12 (atom 6) | right | 0.0e+00 | 4.4e-12 (atom 6) | right |
| water_3_molecules__atoms_1_2_3_then_atoms_2_3_4 | 1 2 3: `0.01*X**2 + 0.02*Y**2`; 2 3 4: `0.03*Z**2 + 0.005*X` | 1 | 0.0e+00 | 4.7e-12 (atom 2) | right | 0.0e+00 | 4.7e-12 (atom 2) | right |
| water_3_molecules__atoms_1_2_3_then_atoms_2_3_4 | 1 2 3: `0.01*X**2 + 0.02*Y**2`; 2 3 4: `0.03*Z**2 + 0.005*X` | 2 | 0.0e+00 | 4.7e-12 (atom 2) | right | 0.0e+00 | 4.7e-12 (atom 2) | right |
| water_3_molecules__all_atoms_then_atoms_2_3_4_then_atoms_3_4_5 | all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 2 3 4: `0.01*X**2 + 0.02*Y**2`; 3 4 5: `0.03*Z**2 + 0.005*X` | 1 | -2.8e+00 | 4.3e-01 (atom 5) | **wrong** | 8.9e-16 | 4.1e-12 (atom 4) | right |
| water_3_molecules__all_atoms_then_atoms_2_3_4_then_atoms_3_4_5 | all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 2 3 4: `0.01*X**2 + 0.02*Y**2`; 3 4 5: `0.03*Z**2 + 0.005*X` | 2 | -2.8e+00 | 4.3e-01 (atom 5) | **wrong** | 8.9e-16 | 4.1e-12 (atom 4) | right |
| water_3_molecules__atoms_2_5_then_all_atoms_then_atoms_3_6 | 2 5: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2`; 3 6: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 1 | 2.7e-02 | 6.9e-03 (atom 2) | **wrong** | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__atoms_2_5_then_all_atoms_then_atoms_3_6 | 2 5: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2`; 3 6: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 2 | 2.7e-02 | 6.9e-03 (atom 2) | **wrong** | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__atoms_2_5_then_atoms_3_6_then_all_atoms | 2 5: `0.03*Z**2 + 0.005*X`; 3 6: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; all: `0.01*X**2 + 0.02*Y**2` | 1 | 0.0e+00 | 5.0e-12 (atom 5) | right | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__atoms_2_5_then_atoms_3_6_then_all_atoms | 2 5: `0.03*Z**2 + 0.005*X`; 3 6: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; all: `0.01*X**2 + 0.02*Y**2` | 2 | 0.0e+00 | 5.0e-12 (atom 5) | right | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__all_atoms_then_atom_6_then_atoms_4_5 | all: `0.01*X**2 + 0.02*Y**2`; 6: `0.03*Z**2 + 0.005*X`; 4 5: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 1 | -1.1e+00 | 4.4e-01 (atom 6) | **wrong** | 0.0e+00 | 4.1e-12 (atom 4) | right |
| water_3_molecules__all_atoms_then_atom_6_then_atoms_4_5 | all: `0.01*X**2 + 0.02*Y**2`; 6: `0.03*Z**2 + 0.005*X`; 4 5: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 2 | -1.1e+00 | 4.4e-01 (atom 6) | **wrong** | 0.0e+00 | 4.1e-12 (atom 4) | right |
| water_3_molecules__all_atoms_then_atoms_5_2 | all: `0.01*X**2 + 0.02*Y**2`; 5 2: `0.03*Z**2 + 0.005*X` | 1 | -1.1e+00 | 4.3e-01 (atom 5) | **wrong** | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__all_atoms_then_atoms_5_2 | all: `0.01*X**2 + 0.02*Y**2`; 5 2: `0.03*Z**2 + 0.005*X` | 2 | -1.1e+00 | 4.3e-01 (atom 5) | **wrong** | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__atom_3_and_atoms_5_6_in_two_lines_then_all_atoms | 3, 5 6: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2` | 1 | 0.0e+00 | 5.0e-12 (atom 5) | right | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__atom_3_and_atoms_5_6_in_two_lines_then_all_atoms | 3, 5 6: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2` | 2 | 0.0e+00 | 5.0e-12 (atom 5) | right | 0.0e+00 | 5.0e-12 (atom 5) | right |
| water_3_molecules__all_atoms_three_times | all: `0.01*X**2 + 0.02*Y**2`; all: `0.03*Z**2 + 0.005*X`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 1 | 0.0e+00 | 4.7e-12 (atom 2) | right | 0.0e+00 | 4.7e-12 (atom 2) | right |
| water_3_molecules__all_atoms_three_times | all: `0.01*X**2 + 0.02*Y**2`; all: `0.03*Z**2 + 0.005*X`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 2 | 0.0e+00 | 4.7e-12 (atom 2) | right | 0.0e+00 | 4.7e-12 (atom 2) | right |
| water_3_molecules__all_atoms_twice_then_atoms_2_5 | all: `0.01*X**2 + 0.02*Y**2`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 2 5: `0.03*Z**2 + 0.005*X` | 1 | -1.1e+00 | 4.3e-01 (atom 5) | **wrong** | 0.0e+00 | 4.7e-12 (atom 2) | right |
| water_3_molecules__all_atoms_twice_then_atoms_2_5 | all: `0.01*X**2 + 0.02*Y**2`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 2 5: `0.03*Z**2 + 0.005*X` | 2 | -1.1e+00 | 4.3e-01 (atom 5) | **wrong** | 0.0e+00 | 4.7e-12 (atom 2) | right |
| water_3_molecules__all_atoms_then_atoms_2_5_then_all_atoms | all: `0.01*X**2 + 0.02*Y**2`; 2 5: `0.03*Z**2 + 0.005*X`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 1 | -1.1e+00 | 4.3e-01 (atom 5) | **wrong** | 0.0e+00 | 4.7e-12 (atom 2) | right |
| water_3_molecules__all_atoms_then_atoms_2_5_then_all_atoms | all: `0.01*X**2 + 0.02*Y**2`; 2 5: `0.03*Z**2 + 0.005*X`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 2 | -1.1e+00 | 4.3e-01 (atom 5) | **wrong** | 0.0e+00 | 4.7e-12 (atom 2) | right |
| water_3_molecules__atoms_2_5_then_all_atoms_twice | 2 5: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 1 | 0.0e+00 | 4.7e-12 (atom 2) | right | 0.0e+00 | 4.7e-12 (atom 2) | right |
| water_3_molecules__atoms_2_5_then_all_atoms_twice | 2 5: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 2 | 0.0e+00 | 4.7e-12 (atom 2) | right | 0.0e+00 | 4.7e-12 (atom 2) | right |
| water_3_molecules__atoms_2_5_then_atoms_3_6_then_atom_4 | 2 5: `0.03*Z**2 + 0.005*X`; 3 6: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 4: `0.01*X**2 + 0.02*Y**2` | 1 | 0.0e+00 | 4.7e-12 (atom 2) | right | 0.0e+00 | 4.7e-12 (atom 2) | right |
| water_3_molecules__atoms_2_5_then_atoms_3_6_then_atom_4 | 2 5: `0.03*Z**2 + 0.005*X`; 3 6: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 4: `0.01*X**2 + 0.02*Y**2` | 2 | 0.0e+00 | 4.7e-12 (atom 2) | right | 0.0e+00 | 4.7e-12 (atom 2) | right |
| water_3_molecules__all_atoms_then_atoms_2_5_then_all_atoms_then_atoms_3_6 | all: `0.01*X**2 + 0.02*Y**2`; 2 5: `0.03*Z**2 + 0.005*X`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 3 6: `0.01*X**2 + 0.02*Y**2` | 1 | -1.7e+00 | 4.3e-01 (atom 5) | **wrong** | 0.0e+00 | 4.7e-12 (atom 2) | right |
| water_3_molecules__all_atoms_then_atoms_2_5_then_all_atoms_then_atoms_3_6 | all: `0.01*X**2 + 0.02*Y**2`; 2 5: `0.03*Z**2 + 0.005*X`; all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 3 6: `0.01*X**2 + 0.02*Y**2` | 2 | -1.7e+00 | 4.3e-01 (atom 5) | **wrong** | 0.0e+00 | 4.7e-12 (atom 2) | right |
| formaldehyde_water_xtb__all_atoms_then_atoms_2_5 | all: `0.01*X**2 + 0.02*Y**2`; 2 5: `0.03*Z**2 + 0.005*X` | 1 | -4.7e+00 | 9.6e-01 (atom 5) | **wrong** | 3.6e-15 | 4.9e-12 (atom 4) | right |
| formaldehyde_water_xtb__all_atoms_then_atoms_2_5 | all: `0.01*X**2 + 0.02*Y**2`; 2 5: `0.03*Z**2 + 0.005*X` | 2 | -4.7e+00 | 9.6e-01 (atom 5) | **wrong** | 3.6e-15 | 4.9e-12 (atom 4) | right |
| formaldehyde_water_xtb__atoms_2_5_then_all_atoms | 2 5: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2` | 1 | -7.1e-15 | 4.9e-12 (atom 4) | right | -7.1e-15 | 4.9e-12 (atom 4) | right |
| formaldehyde_water_xtb__atoms_2_5_then_all_atoms | 2 5: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2` | 2 | 0.0e+00 | 4.9e-12 (atom 4) | right | 0.0e+00 | 4.9e-12 (atom 4) | right |
| formaldehyde_water_xtb__all_atoms_then_atoms_2_3_4_then_atoms_3_4_5 | all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 2 3 4: `0.01*X**2 + 0.02*Y**2`; 3 4 5: `0.03*Z**2 + 0.005*X` | 1 | -4.9e+00 | 9.6e-01 (atom 5) | **wrong** | 0.0e+00 | 4.9e-12 (atom 2) | right |
| formaldehyde_water_xtb__all_atoms_then_atoms_2_3_4_then_atoms_3_4_5 | all: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`; 2 3 4: `0.01*X**2 + 0.02*Y**2`; 3 4 5: `0.03*Z**2 + 0.005*X` | 2 | -4.9e+00 | 9.6e-01 (atom 5) | **wrong** | -1.8e-15 | 4.9e-12 (atom 2) | right |
| formaldehyde_water_xtb__atoms_2_5_then_all_atoms_then_atoms_3_6 | 2 5: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2`; 3 6: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 1 | -6.3e-03 | 7.5e-03 (atom 2) | **wrong** | -1.1e-14 | 4.9e-12 (atom 4) | right |
| formaldehyde_water_xtb__atoms_2_5_then_all_atoms_then_atoms_3_6 | 2 5: `0.03*Z**2 + 0.005*X`; all: `0.01*X**2 + 0.02*Y**2`; 3 6: `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z` | 2 | -6.3e-03 | 7.5e-03 (atom 2) | **wrong** | -3.6e-15 | 4.9e-12 (atom 4) | right |

Wrong energy or forces in 50 of 100 runs, the current CP2K master.
Wrong energy or forces in 0 of 100 runs, with the fix.

## Example: argon_6_atoms__all_atoms_then_atoms_2_5, 1 MPI rank

z component of the force on every atom in Hartree/bohr; the second section acts on atoms 2 and 5.

| atom | reference | the current CP2K master | with the fix |
|---|---|---|---|
| 1 | 0.000119 | -0.299881 | 0.000119 |
| 2 | -0.360153 | -0.360153 | -0.360153 |
| 3 | 0.000116 | 0.000116 | 0.000116 |
| 4 | 0.000009 | 0.000009 | 0.000009 |
| 5 | -0.543958 | -0.003958 | -0.543958 |
| 6 | 0.003866 | 0.003866 | 0.003866 |
| energy [Hartree] | 16.506261 | 14.781261 | 16.506261 |
