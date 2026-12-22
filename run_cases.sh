#!/bin/bash
# Runs every case of cases/ with 1 and 2 MPI ranks; output in cases/<case>/<version>_<ranks>_mpi_ranks/run.out.
# Usage (in the folder with cases/): VERSION=current_master BINARY=<path>/cp2k.psmp DATA=<tree>/data NPAR=2 ./run_cases.sh
source /etc/profile >/dev/null 2>&1 || true
module load chem CP2K/2026.2-foss-2025b-cpu >/dev/null 2>&1 || true
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 CP2K_DATA_DIR=$DATA
one_run() {
  case=${1%%:*}; ranks=${1##*:}
  folder=cases/$case/${VERSION}_${ranks}_mpi_ranks
  [ -f $folder/run.out ] && return
  mkdir -p $folder; cd $folder
  nice -n 10 mpirun --bind-to none -n $ranks $BINARY -i ../run.inp -o run.out > run.stdout 2>&1
}
export -f one_run; export VERSION BINARY
for case in $(ls cases); do echo $case:1; echo $case:2; done | xargs -P ${NPAR:-2} -I{} bash -c "one_run {}"
echo CLAUDE_CASES_DONE $VERSION
