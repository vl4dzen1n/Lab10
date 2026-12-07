#!/bin/sh
cd "$(dirname "$0")/.."
export LANG=C.UTF-8 LC_ALL=C.UTF-8
mkdir -p out
printf '$ javac --release 17 -encoding UTF-8 -d out Laboratory10/UniversitySystemJ/*.java\n'
javac --release 17 -encoding UTF-8 -d out Laboratory10/UniversitySystemJ/*.java || exit 1
printf 'Компиляция завершена успешно.\n$ java -cp out Main\n'
printf '6\n102\n2\n2\n0\n' | java -Dfile.encoding=UTF-8 -cp out Main
sleep 30
