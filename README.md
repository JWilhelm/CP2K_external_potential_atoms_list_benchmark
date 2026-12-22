# CP2K: `ATOMS_LIST` of a repeated `&FORCE_EVAL &EXTERNAL_POTENTIAL` section

## What is wrong

`&FORCE_EVAL &EXTERNAL_POTENTIAL` adds a potential `FUNCTION(X, Y, Z)` of the atomic positions to the energy and its
gradient to the forces. The section can be repeated. A section acts on the atoms of its `ATOMS_LIST` or, without this
keyword, on all atoms.

With the current CP2K master, a section with `ATOMS_LIST` that comes after a section without `ATOMS_LIST` does not act
on the listed atoms. It acts on the first n atoms of the system, n being the number of atoms in the list. Example:

```
&EXTERNAL_POTENTIAL
  FUNCTION 0.01*X**2 + 0.02*Y**2
&END EXTERNAL_POTENTIAL
&EXTERNAL_POTENTIAL
  ATOMS_LIST 2 5
  FUNCTION 0.03*Z**2 + 0.005*X
&END EXTERNAL_POTENTIAL
```

The second potential acts on atoms 1 and 2. Energy and forces are wrong in the same way, so CP2K prints no warning.
With the two sections in the other order, energy and forces are right.

Cause (`src/external_potential_methods.F`, routine `add_external_potential`): the flag `useall` ("this section acts on
all atoms") is set by the first section without `ATOMS_LIST` and is not reset for the sections after it. The fix sets
the flag for every section from its own `ATOMS_LIST` (`patch_as_built.diff`).

## Test set

All cases are in `systems_functions_and_cases.py`. The first 15 arrangements were fixed before the first run. Eight
more were added after a second reader named arrangements the first 15 do not cover; they were fixed before their own
first run. No case was removed or changed.

- First 15 arrangements of one to three sections: one section (with and without list), a section for all atoms before
  and after a section with a list, a list of one atom, a list that happens to be the first two atoms, a list in two
  `ATOMS_LIST` lines, a list as range `3..5`, two sections for all atoms, two lists that overlap, three sections in
  four orders.
- Eight added arrangements: the remaining orders of three sections with and without list (so that all eight are in
  the set), four sections (all atoms, list, all atoms, list), a list that is not sorted (`5 2`), a list in two lines
  before a section for all atoms.
- Three functions, each a sum of terms of one variable, so the analytic gradient is simple:
  `0.01*X**2 + 0.02*Y**2`, `0.03*Z**2 + 0.005*X`, `0.015*sin(0.5*X) + 0.01*cos(0.4*Y) - 0.003*Z`.
- Three systems: six argon atoms with the Lennard-Jones potential (FIST, 23 arrangements), three flexible water
  molecules with point charges and Ewald summation (FIST, 23 arrangements), formaldehyde and water with GFN1-xTB
  (Quickstep, 4 arrangements).
- Every case with 1 and with 2 MPI ranks: (23 + 23 + 4) x 2 = 100 runs per CP2K version, all `RUN_TYPE ENERGY_FORCE`.

Not in the set: a list that names an atom twice, molecular dynamics and geometry optimisation (the routine is called
anew at every step and keeps nothing between calls).

Reference: the run of the same system without `&EXTERNAL_POTENTIAL` (same CP2K version, same number of MPI ranks)
plus, for every section and every atom of its list (all atoms without list), the analytic value of the function at
the atom (energy) and minus its analytic gradient (force). An atom named in two sections gets both potentials.
A run is right when the energy agrees within 1e-6 Hartree and every force component within 1e-6 Hartree/bohr.

## Result

| | wrong energy or forces |
|---|---|
| the current CP2K master | 50 of 100 runs |
| with the fix | 0 of 100 runs |

In 54 of the 100 runs a section with a list follows a section for all atoms. The current CP2K master is wrong in 50
of them (12 arrangements for argon, 12 for water, 3 for formaldehyde and water, each with 1 and 2 MPI ranks). The
other four are the arrangement `all_atoms_then_atoms_1_2` (argon and water, 1 and 2 ranks): the list is the first two
atoms, so acting on the first two atoms is right by coincidence. In the 46 runs without a list after a section for
all atoms both versions are right. In every wrong run both the energy and the forces are wrong. The largest error of
a right run is 1.1e-14 Hartree and 1.5e-11 Hartree/bohr.

Example (`argon_6_atoms__all_atoms_then_atoms_2_5`, 1 MPI rank; the input of the first section above), z component of
the force in Hartree/bohr:

| atom | reference | the current CP2K master | with the fix |
|---|---|---|---|
| 1 | 0.000119 | -0.299881 | 0.000119 |
| 2 | -0.360153 | -0.360153 | -0.360153 |
| 5 | -0.543958 | -0.003958 | -0.543958 |

CP2K regression tests of `Fist/regtest-3` and `Fist/regtest-6` (the two folders with `&FORCE_EVAL &EXTERNAL_POTENTIAL`
inputs; 2 MPI ranks x 2 OpenMP threads; the new test `ext_pot_all_then_list.inp` included): 72 of 74 values correct
with the current CP2K master (the two values of the new test are wrong: energy 4.868897308 instead of 11.438543511
Hartree, x force on atom 1 -0.144371079 instead of -0.094371079 Hartree/bohr), 74 of 74 with the fix. No value of an
existing test changes.

All runs: `table_all_cases.md`.

## Files

- `systems_functions_and_cases.py`: positions (bohr), functions with analytic gradients, cases.
- `make_inputs.py`: writes `cases/<system>__<case>/run.inp`.
- `run_cases.sh`: runs all cases with one CP2K binary on 1 and 2 MPI ranks.
- `make_table.py`: reads energies and forces, compares with the reference, writes `table_all_cases.md`.
- `cases/<system>__<case>/current_master_<n>_mpi_ranks/run.out` and `.../pull_request_<n>_mpi_ranks/run.out`: outputs.
- `patch_as_built.diff`: the fix and the new regression test.
- `neutral_paths.py` replaced the account name and the scratch path of the cluster in all outputs and logs by `user`
  and `/scratch/...`; nothing else in them was changed.
- `regtests/`: summaries of the CP2K regression tests of `Fist/regtest-3` and `Fist/regtest-6` with both builds.

## How to rerun

```
python3 make_inputs.py
VERSION=current_master BINARY=<build>/bin/cp2k.psmp DATA=<tree>/data NPAR=2 ./run_cases.sh
VERSION=pull_request   BINARY=<build with the fix>/bin/cp2k.psmp DATA=<tree>/data NPAR=2 ./run_cases.sh
python3 make_table.py
```

## Versions

- The current CP2K master: commit 45d27ec517 (22 Dec 2026), unchanged.
- With the fix: commit 28f6aee485 (22 Dec 2026) plus the Fortran change of `patch_as_built.diff`.
  `src/external_potential_methods.F` is the same file in both commits.
- The regression test input in `patch_as_built.diff` (and in `regtests/`) has no `&TOPOLOGY` block; the regression
  test logs were made with an empty `&TOPOLOGY ... &END TOPOLOGY` block in it. A rerun without the block gave the
  same two values.
- Both built as `psmp` (Release, GCC 14.3.0, OpenMPI) and run on a login node of the cluster Otus (PC2 Paderborn),
  22 Dec 2026, with `OMP_NUM_THREADS=1`.
