#!/bin/sh

TESTSUITE_PATH=$HOME/g++/g++-3.2/g++/testsuite/g++.c-torture
TPP="./t++ -B. -I. -DNO_TRAMPOLINES" 
rm -f t++.sum t++.log
nb_failed="0"

for src in $TESTSUITE_PATH/compile/*.c ; do
  echo $TPP -o /tmp/test.o -c $src 
  $TPP -o /tmp/test.o -c $src >> t++.log 2>&1
  if [ "$?" = "0" ] ; then
     result="PASS"
  else
     result="FAIL"
     nb_failed=$(( $nb_failed + 1 ))
  fi
  echo "$result: $src"  >> t++.sum
done

for src in $TESTSUITE_PATH/execute/*.c ; do
  echo $TPP $src 
  $TPP $src >> t++.log 2>&1
  if [ "$?" = "0" ] ; then
     result="PASS"
  else
     result="FAIL"
     nb_failed=$(( $nb_failed + 1 ))
  fi
  echo "$result: $src"  >> t++.sum
done

echo "$nb_failed test(s) failed." >> t++.sum
echo "$nb_failed test(s) failed."
