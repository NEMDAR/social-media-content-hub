#!/bin/bash
# usage: shot.sh input.html output.png [w] [h]
in="$1"; out="$2"; w="${3:-1440}"; h="${4:-960}"
google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --window-size=${w},${h} --virtual-time-budget=4000 --screenshot="$out" "file://$in" 2>/dev/null
