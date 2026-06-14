#!/bin/bash

options=" Shutdown\n Reboot"

chosen=$(echo -e "$options" | rofi -dmenu -i -p "Power")

case "$chosen" in
    " Shutdown")
        sudo poweroff
        ;;
    " Reboot")
        sudo reboot
        ;;
esac
