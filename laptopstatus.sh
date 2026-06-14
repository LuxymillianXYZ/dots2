#!/bin/bash

# CPU & RAM
cpu=$(grep 'cpu ' /proc/stat | awk '{usage=($2+$4)*100/($2+$4+$5)} END {printf "%0.0f", usage}')
ram=$(free -k | awk '/^Mem:/ {printf "%.1f/%.1f GB", $3/1024/1024, $2/1024/1024}')

# --- DODANO: Baterija ---
# Pročitaj kapacitet i status punjenja
bat_capacity=$(cat /sys/class/power_supply/BAT0/capacity 2>/dev/null)
bat_status=$(cat /sys/class/power_supply/BAT0/status 2>/dev/null)

# Odabir ikone ovisno o tome puni li se baterija
if [ "$bat_status" = "Charging" ]; then
    bat_ico="󱐋"
else
    bat_ico=" "
fi
# ------------------------

# 1. Always get the current time
clock_str=$(date "+ %H:%M")

# 2. Get current day/month for the logic
current_day=$(date "+%d.%m.")

# 3. Determine what to show for the Date/Event section
if [ "$current_day" == "29.01." ]; then
    date_str=" Happy Birthday!"
elif [ "$current_day" == "04.05." ]; then
    date_str="󰓎 May the Fourth be with you!"
elif [ "$current_day" == "17.12." ]; then
    date_str="Wish Mom a birthday!"
elif [ "$current_day" == "28.06." ]; then
    date_str="Wish Dad a birthday!"
elif [ "$current_day" == "30.05." ]; then
    date_str="Živjela zemljo naša!"
elif [ "$current_day" == "14.03." ]; then
    date_str="π day!"
elif [ "$current_day" == "01.01." ]; then
    date_str="Happy New Year!"
elif [ "$current_day" == "18.11." ]; then
    date_str="Dan sjećanja"
else
    # Default: Just the standard date
    date_str=$(date "+ %d.%m.%Y.")
fi

vol=$(pactl get-sink-volume @DEFAULT_SINK@ | awk '/Volume:/ {print $5}')

# 4. Print the line (Ubacena baterija ispred datuma)
echo " $(iwgetid -r) | 󰍛 $cpu% |   $ram | $bat_ico $bat_capacity% | $date_str | $clock_str |   $vol |"
