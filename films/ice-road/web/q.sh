#!/bin/bash
# q.sh NAME MODULE FRAMES COLS [reload] : draw in the background, result in work/NAME.log and work/NAME/s.jpg
cd "$(dirname "$0")"; rm -f work/$1.log; ( [ -n "$5" ] && curl -s -m 500 "localhost:${CP:-8951}/reload" > work/rel.log; curl -s -m 500 "localhost:${CP:-8951}/r?m=$2&f=$3&o=work/$1&c=$4" > work/$1.log.t; mv work/$1.log.t work/$1.log ) > /dev/null 2>&1 < /dev/null &
disown -a
