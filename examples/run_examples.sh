#!/bin/bash

python3 example.py

for x in talk apj jcap mnras notebook sobase; do
  python3 example.py $x; 
done

python3 ../socolors/frequencies.py frequencies.png
python3 ../socolors/lat.py lat.png
python3 ../socolors/sat.py sat.png
