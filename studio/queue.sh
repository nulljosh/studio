#!/bin/zsh
# ./queue.sh [how many]: builds the songs listed in build/ready.txt that have no finished mix yet, one at a time, then stops so they can be published
cd "$(dirname "$0")"; export PATH=$HOME/.local/bin:$PATH; left=${1:-8}; idle=0
touch build/ready.txt build/tried.txt
while (( left > 0 )); do
  n=$(for x in $(cat build/ready.txt); do (( $(grep -cx "$x" build/tried.txt) < 1 )) && { echo $x; break }; done)
  if [[ -z $n ]]; then [[ -e build/ready.all ]] && break; (( idle++ > 360 )) && { echo "nothing new for 3 hours"; break }; sleep 30; continue; fi
  idle=0; echo $n >> build/tried.txt; ./batch.sh $n; (( left-- ))
done; echo "QUEUE STOPPED"
