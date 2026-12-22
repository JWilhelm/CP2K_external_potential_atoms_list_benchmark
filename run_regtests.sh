#!/bin/bash
# CP2K regression tests of the two folders with &FORCE_EVAL &EXTERNAL_POTENTIAL inputs, with one build.
# The tests folder (inputs and references) is the one of the tree with the fix, for both builds.
# Usage: run_regtests.sh <tree with the fix> <folder with cp2k.psmp> <label> <cores>
source /etc/profile >/dev/null 2>&1 || true
module load chem CP2K/2026.2-foss-2025b-cpu >/dev/null 2>&1 || true
export OPENBLAS_NUM_THREADS=1
mkdir -p regtests
nice -n 10 python3 $1/tests/do_regtest.py --mpiranks 2 --ompthreads 2 --maxtasks $4 --workbasedir $PWD/regtests/work_$3 \
  --restrictdir Fist/regtest-3 --restrictdir Fist/regtest-6 $2 psmp > regtests/regtest_$3.log 2>&1
grep -a "RUNTIME FAIL\|WRONG RESULT\|TIMED OUT\|^Summary\|^Status\|ext_pot_all_then_list\|extern_pot\|argon_ext\|2d_pot" regtests/regtest_$3.log | cut -c1-200 > regtests/regtest_$3.summary
echo CLAUDE_REGTEST_DONE $3
