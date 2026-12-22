"""Systems, functions and cases of the test of repeated &FORCE_EVAL &EXTERNAL_POTENTIAL sections with ATOMS_LIST.

Everything here was fixed before the first run. Positions in bohr, energies in Hartree, forces in Hartree/bohr.
"""
import math

# Each function is a sum of terms of one variable, with its analytic value and gradient.
FUNCTIONS = {
    "quadratic_xy": {
        "input": "0.01*X**2 + 0.02*Y**2",
        "value": lambda x, y, z: 0.01 * x**2 + 0.02 * y**2,
        "gradient": lambda x, y, z: (0.02 * x, 0.04 * y, 0.0),
    },
    "quadratic_z_linear_x": {
        "input": "0.03*Z**2 + 0.005*X",
        "value": lambda x, y, z: 0.03 * z**2 + 0.005 * x,
        "gradient": lambda x, y, z: (0.005, 0.0, 0.06 * z),
    },
    "sine_x_cosine_y_linear_z": {
        "input": "0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z",
        "value": lambda x, y, z: 0.015 * math.sin(0.5 * x) + 0.01 * math.cos(0.4 * y) - 0.003 * z,
        "gradient": lambda x, y, z: (0.0075 * math.cos(0.5 * x), -0.004 * math.sin(0.4 * y), -0.003),
    },
}

# A case is a list of &EXTERNAL_POTENTIAL sections in input order. A section is (ATOMS_LIST lines, function name);
# no ATOMS_LIST line means that the section acts on all atoms.
ALL_ATOMS = ()
CASES = {
    "one_section_all_atoms": [(ALL_ATOMS, "quadratic_xy")],
    "one_section_atoms_2_5": [(("2 5",), "quadratic_z_linear_x")],
    "all_atoms_then_atoms_2_5": [(ALL_ATOMS, "quadratic_xy"), (("2 5",), "quadratic_z_linear_x")],
    "atoms_2_5_then_all_atoms": [(("2 5",), "quadratic_z_linear_x"), (ALL_ATOMS, "quadratic_xy")],
    "all_atoms_then_atom_4": [(ALL_ATOMS, "quadratic_xy"), (("4",), "quadratic_z_linear_x")],
    "atom_4_then_all_atoms": [(("4",), "quadratic_z_linear_x"), (ALL_ATOMS, "quadratic_xy")],
    "all_atoms_then_atoms_1_2": [(ALL_ATOMS, "quadratic_xy"), (("1 2",), "quadratic_z_linear_x")],
    "all_atoms_then_atom_3_and_atoms_5_6_in_two_lines": [
        (ALL_ATOMS, "quadratic_xy"),
        (("3", "5 6"), "quadratic_z_linear_x"),
    ],
    "all_atoms_then_atoms_3_to_5_as_range": [(ALL_ATOMS, "quadratic_xy"), (("3..5",), "sine_x_cosine_y_linear_z")],
    "all_atoms_twice": [(ALL_ATOMS, "quadratic_xy"), (ALL_ATOMS, "sine_x_cosine_y_linear_z")],
    "atoms_1_2_3_then_atoms_2_3_4": [(("1 2 3",), "quadratic_xy"), (("2 3 4",), "quadratic_z_linear_x")],
    "all_atoms_then_atoms_2_3_4_then_atoms_3_4_5": [
        (ALL_ATOMS, "sine_x_cosine_y_linear_z"),
        (("2 3 4",), "quadratic_xy"),
        (("3 4 5",), "quadratic_z_linear_x"),
    ],
    "atoms_2_5_then_all_atoms_then_atoms_3_6": [
        (("2 5",), "quadratic_z_linear_x"),
        (ALL_ATOMS, "quadratic_xy"),
        (("3 6",), "sine_x_cosine_y_linear_z"),
    ],
    "atoms_2_5_then_atoms_3_6_then_all_atoms": [
        (("2 5",), "quadratic_z_linear_x"),
        (("3 6",), "sine_x_cosine_y_linear_z"),
        (ALL_ATOMS, "quadratic_xy"),
    ],
    "all_atoms_then_atom_6_then_atoms_4_5": [
        (ALL_ATOMS, "quadratic_xy"),
        (("6",), "quadratic_z_linear_x"),
        (("4 5",), "sine_x_cosine_y_linear_z"),
    ],
}

# Added after a second reader of the first 15 cases named arrangements they do not cover (all eight orders of three
# sections, four sections, a list that is not sorted, a list in two lines before any section for all atoms).
# Fixed before their first run; none of the first 15 cases was changed or removed.
CASES.update(
    {
        "all_atoms_then_atoms_5_2": [(ALL_ATOMS, "quadratic_xy"), (("5 2",), "quadratic_z_linear_x")],
        "atom_3_and_atoms_5_6_in_two_lines_then_all_atoms": [
            (("3", "5 6"), "quadratic_z_linear_x"),
            (ALL_ATOMS, "quadratic_xy"),
        ],
        "all_atoms_three_times": [
            (ALL_ATOMS, "quadratic_xy"),
            (ALL_ATOMS, "quadratic_z_linear_x"),
            (ALL_ATOMS, "sine_x_cosine_y_linear_z"),
        ],
        "all_atoms_twice_then_atoms_2_5": [
            (ALL_ATOMS, "quadratic_xy"),
            (ALL_ATOMS, "sine_x_cosine_y_linear_z"),
            (("2 5",), "quadratic_z_linear_x"),
        ],
        "all_atoms_then_atoms_2_5_then_all_atoms": [
            (ALL_ATOMS, "quadratic_xy"),
            (("2 5",), "quadratic_z_linear_x"),
            (ALL_ATOMS, "sine_x_cosine_y_linear_z"),
        ],
        "atoms_2_5_then_all_atoms_twice": [
            (("2 5",), "quadratic_z_linear_x"),
            (ALL_ATOMS, "quadratic_xy"),
            (ALL_ATOMS, "sine_x_cosine_y_linear_z"),
        ],
        "atoms_2_5_then_atoms_3_6_then_atom_4": [
            (("2 5",), "quadratic_z_linear_x"),
            (("3 6",), "sine_x_cosine_y_linear_z"),
            (("4",), "quadratic_xy"),
        ],
        "all_atoms_then_atoms_2_5_then_all_atoms_then_atoms_3_6": [
            (ALL_ATOMS, "quadratic_xy"),
            (("2 5",), "quadratic_z_linear_x"),
            (ALL_ATOMS, "sine_x_cosine_y_linear_z"),
            (("3 6",), "quadratic_xy"),
        ],
    }
)

# The Quickstep system runs these four cases only (seconds per run instead of a fraction of a second).
QUICKSTEP_CASES = [
    "all_atoms_then_atoms_2_5",
    "atoms_2_5_then_all_atoms",
    "all_atoms_then_atoms_2_3_4_then_atoms_3_4_5",
    "atoms_2_5_then_all_atoms_then_atoms_3_6",
]

MPI_RANKS = [1, 2]

SYSTEMS = {
    # six argon atoms with the Lennard-Jones potential (FIST)
    "argon_6_atoms": [
        ("Ar", 3.0, 4.0, 5.0),
        ("Ar", 9.5, 4.5, 6.0),
        ("Ar", 5.5, 10.0, 4.0),
        ("Ar", 6.0, 6.5, 11.5),
        ("Ar", 12.0, 10.5, 9.0),
        ("Ar", 8.0, 13.0, 12.5),
    ],
    # three flexible water molecules with point charges and Ewald summation (FIST)
    "water_3_molecules": [
        ("O", 4.0, 4.0, 4.0),
        ("H", 5.5, 5.1, 4.0),
        ("H", 2.5, 5.1, 4.0),
        ("O", 9.5, 5.0, 6.5),
        ("H", 10.4, 6.5, 7.1),
        ("H", 10.3, 3.6, 7.4),
        ("O", 5.0, 10.0, 8.0),
        ("H", 6.0, 10.5, 9.5),
        ("H", 3.4, 10.6, 8.6),
    ],
    # formaldehyde and water with GFN1-xTB (Quickstep)
    "formaldehyde_water_xtb": [
        ("O", 10.10, 10.00, 10.00),
        ("C", 12.42, 10.00, 10.00),
        ("H", 13.53, 11.78, 10.00),
        ("H", 13.53, 8.22, 10.00),
        ("O", 11.0, 10.5, 16.0),
        ("H", 10.2, 11.9, 15.2),
        ("H", 12.7, 10.9, 16.5),
    ],
}


def cases_of_system(system):
    return QUICKSTEP_CASES if system == "formaldehyde_water_xtb" else list(CASES)


def atoms_of_section(atoms_list_lines, number_of_atoms):
    """Atom numbers (starting at 1) a section has to act on, one entry per mention."""
    if not atoms_list_lines:
        return list(range(1, number_of_atoms + 1))
    atoms = []
    for line in atoms_list_lines:
        for word in line.split():
            if ".." in word:
                first, last = word.split("..")
                atoms += list(range(int(first), int(last) + 1))
            else:
                atoms.append(int(word))
    return atoms
