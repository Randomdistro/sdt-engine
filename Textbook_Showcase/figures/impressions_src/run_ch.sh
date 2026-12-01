#!/usr/bin/env bash
# Usage (repo root, Git Bash):  bash Textbook_Showcase/figures/impressions_src/run_ch.sh 17
# Builds chapter N graphics, renders its data figures and flowchart, inserts the text blocks, and writes the contact sheet.
N=$1; T=Textbook_Showcase; P=$(printf "%02d" $N)
python -I $T/figures/impressions_src/ch${P}_build.py || exit 1
for s in $T/figures/specs/ch${P}_fig*.json; do
  b=$(basename $s)
  if grep -q '"nodes"' $s; then python $T/tools/sb_diagram.py figures/specs/$b | tail -1; else python $T/tools/sb_figs.py figures/specs/$b | tail -1; fi
done
f=$(ls $T/volume_0*/ch${P}_*.md)
python -I $T/figures/impressions_src/ins_blocks.py $f $T/figures/impressions_src/ch${P}_blocks.txt
for i in 1 2 3; do python $T/tools/sb_sheet.py ch${P} | grep -q FAILED || break; done; cp /c/Users/Jimmi/AppData/Local/Temp/ch${P}_sheet.png /c/Users/Jimmi/AppData/Local/Temp/ch${P}_sheet_$RANDOM.png; ls -t /c/Users/Jimmi/AppData/Local/Temp/ch${P}_sheet_*.png | head -1
