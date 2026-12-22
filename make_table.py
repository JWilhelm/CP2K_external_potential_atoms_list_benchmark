#!/usr/bin/env python3
"""Compares energy and forces of every run in cases/ with the reference and writes table_all_cases.md.

Reference of a case = the run of the same system without &EXTERNAL_POTENTIAL (same CP2K version, same number of MPI
ranks) plus, for every section and every atom the section has to act on, the analytic value of the function at the
position of the atom (energy) and minus its analytic gradient (force). An atom named in two sections gets both.
A run is right when the energy agrees within ENERGY_TOLERANCE and every force component within FORCE_TOLERANCE.
"""
import os
import re

from systems_functions_and_cases import CASES, FUNCTIONS, MPI_RANKS, SYSTEMS, atoms_of_section, cases_of_system

ENERGY_TOLERANCE = 1.0e-6  # Hartree
FORCE_TOLERANCE = 1.0e-6  # Hartree/bohr
VERSIONS = [("current_master", "the current CP2K master"), ("pull_request", "with the fix")]
EXAMPLE = ("argon_6_atoms", "all_atoms_then_atoms_2_5", 1)


def energy_and_forces(system, case, version, ranks):
    """Total energy [Hartree] and forces [Hartree/bohr] printed in a run, or None when the run has not finished."""
    path = os.path.join("cases", f"{system}__{case}", f"{version}_{ranks}_mpi_ranks", "run.out")
    if not os.path.isfile(path):
        return None
    energy, forces = None, {}
    with open(path) as handle:
        for line in handle:
            if line.startswith(" ENERGY| Total FORCE_EVAL"):
                energy = float(line.split()[-1])
            match = re.match(r"\s*FORCES\|\s+(\d+)\s+(\S+)\s+(\S+)\s+(\S+)\s+\S+\s*$", line)
            if match:
                forces[int(match.group(1))] = [float(match.group(i)) for i in (2, 3, 4)]
    if energy is None or len(forces) != len(SYSTEMS[system]):
        return None
    return energy, [forces[atom] for atom in range(1, len(SYSTEMS[system]) + 1)]


def reference_energy_and_forces(system, case, version, ranks):
    without_potential = energy_and_forces(system, "no_external_potential", version, ranks)
    if without_potential is None:
        return None
    energy, forces = without_potential[0], [list(force) for force in without_potential[1]]
    atoms = SYSTEMS[system]
    for atoms_list_lines, function in CASES[case]:
        for atom in atoms_of_section(atoms_list_lines, len(atoms)):
            position = atoms[atom - 1][1:]
            energy += FUNCTIONS[function]["value"](*position)
            for direction, derivative in enumerate(FUNCTIONS[function]["gradient"](*position)):
                forces[atom - 1][direction] -= derivative
    return energy, forces


def errors(system, case, version, ranks):
    """(energy error, largest force error, atom with the largest force error) or None for a missing run."""
    run = energy_and_forces(system, case, version, ranks)
    reference = reference_energy_and_forces(system, case, version, ranks)
    if run is None or reference is None:
        return None
    force_errors = [max(abs(a - b) for a, b in zip(f_run, f_ref)) for f_run, f_ref in zip(run[1], reference[1])]
    largest = max(force_errors)
    return run[0] - reference[0], largest, force_errors.index(largest) + 1


versions = [v for v in VERSIONS if os.path.isdir(os.path.join("cases", "%s__%s" % EXAMPLE[:2], f"{v[0]}_1_mpi_ranks"))]
lines = ["# All test cases", ""]
lines.append(
    "Energy error in Hartree and largest error of a force component in Hartree/bohr (with the number of the atom) "
    f"against the reference; a run is right when both are below {ENERGY_TOLERANCE:.0e}. "
    "Sections are listed in input order; `all` = section without `ATOMS_LIST`."
)
lines.append("")
header = "| system | sections of the case | MPI ranks |"
for _, label in versions:
    header += f" energy error, {label} | force error, {label} | {label} |"
lines += [header, "|" + "---|" * (3 + 3 * len(versions))]
wrong = {version: [] for version, _ in versions}
total = 0
for system in SYSTEMS:
    for case in cases_of_system(system):
        sections = "; ".join(
            f"{', '.join(atoms_list_lines) if atoms_list_lines else 'all'}: `{FUNCTIONS[function]['input']}`"
            for atoms_list_lines, function in CASES[case]
        )
        for ranks in MPI_RANKS:
            total += 1
            row = f"| {system}__{case} | {sections} | {ranks} |"
            for version, _ in versions:
                result = errors(system, case, version, ranks)
                if result is None:
                    row += " run failed | run failed | **wrong** |"
                    wrong[version].append(f"{system}__{case} ({ranks} ranks)")
                    continue
                right = abs(result[0]) < ENERGY_TOLERANCE and result[1] < FORCE_TOLERANCE
                if not right:
                    wrong[version].append(f"{system}__{case} ({ranks} ranks)")
                row += f" {result[0]:.1e} | {result[1]:.1e} (atom {result[2]}) | {'right' if right else '**wrong**'} |"
            lines.append(row)
lines.append("")
for version, label in versions:
    lines.append(f"Wrong energy or forces in {len(wrong[version])} of {total} runs, {label}.")
lines.append("")

system, case, ranks = EXAMPLE
lines += [f"## Example: {system}__{case}, {ranks} MPI rank", ""]
lines.append("z component of the force on every atom in Hartree/bohr; the second section acts on atoms 2 and 5.")
lines.append("")
lines.append("| atom | reference |" + "".join(f" {label} |" for _, label in versions))
lines.append("|---|---|" + "---|" * len(versions))
reference = reference_energy_and_forces(system, case, versions[0][0], ranks)
runs = [energy_and_forces(system, case, version, ranks) for version, _ in versions]
for atom in range(len(SYSTEMS[system])):
    lines.append(f"| {atom + 1} | {reference[1][atom][2]:.6f} |" + "".join(f" {run[1][atom][2]:.6f} |" for run in runs))
lines.append(f"| energy [Hartree] | {reference[0]:.6f} |" + "".join(f" {run[0]:.6f} |" for run in runs))

with open("table_all_cases.md", "w") as handle:
    handle.write("\n".join(lines) + "\n")
print("\n".join(lines[-12:]))
for version, label in versions:
    print(f"wrong in {len(wrong[version])} of {total}, {label}")
