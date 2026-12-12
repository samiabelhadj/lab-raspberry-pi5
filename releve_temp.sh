#!/bin/bash
echo "$(date '+%F %T') $(vcgencmd measure_temp)" >> "$HOME/temperature.log"
