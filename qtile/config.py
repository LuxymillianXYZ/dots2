import os
from collections.abc import Callable
import subprocess

import libqtile.resources
# Added 'hook' here to handle the autostart cycle
from libqtile import bar, layout, qtile, widget, hook
from libqtile.config import Click, Drag, Group, Key, Match, Output, Screen
from libqtile.lazy import lazy
from libqtile.utils import guess_terminal

mod = "mod4"
terminal = "alacritty"

def status_bar():
    return subprocess.check_output(["bash", "/home/luxymillian/status.sh"]).decode("utf-8").strip()

# Automatically run applications on startup
@hook.subscribe.startup_once
def autostart():
    home = os.path.expanduser('~')
    # If on Wayland, use swaybg to set your wall1.png background
    # If you end up on X11 later, swap this line for: subprocess.Popen(["feh", "--bg-fill", home + "/wall1.png"])
    subprocess.Popen(["bash", "/home/luxymillian/autostart.sh"])

keys = [
    # Switch between windows
    Key([mod], "h", lazy.layout.left(), desc="Move focus to left"),
    Key([mod], "l", lazy.layout.right(), desc="Move focus to right"),
    Key([mod], "j", lazy.layout.down(), desc="Move focus down"),
    Key([mod], "k", lazy.layout.up(), desc="Move focus up"),
    
    # Move windows between left/right columns
    Key([mod, "shift"], "h", lazy.layout.shuffle_left(), desc="Move window to the left"),
    Key([mod, "shift"], "l", lazy.layout.shuffle_right(), desc="Move window to the right"),
    Key([mod, "shift"], "j", lazy.layout.shuffle_down(), desc="Move window down"),
    Key([mod, "shift"], "k", lazy.layout.shuffle_up(), desc="Move window up"),
    
    # Grow windows
    Key([mod, "control"], "h", lazy.layout.grow_left(), desc="Grow window to the left"),
    Key([mod, "control"], "l", lazy.layout.grow_right(), desc="Grow window to the right"),
    Key([mod, "control"], "j", lazy.layout.grow_down(), desc="Grow window down"),
    Key([mod, "control"], "k", lazy.layout.grow_up(), desc="Grow window up"),
    Key([mod], "n", lazy.layout.normalize(), desc="Reset all window sizes"),
    
    Key([mod, "shift"], "Return", lazy.layout.toggle_split(), desc="Toggle between split and unsplit"),
    Key([mod], "Return", lazy.spawn(terminal), desc="Launch terminal"),
    Key([mod], "Tab", lazy.next_layout(), desc="Toggle between layouts"),
    Key([mod], "c", lazy.window.kill(), desc="Kill focused window"),
    Key([mod], "f", lazy.window.toggle_fullscreen(), desc="Toggle fullscreen"),
    Key([mod], "w", lazy.window.toggle_floating(), desc="Toggle floating"),
    Key([mod, "control"], "r", lazy.reload_config(), desc="Reload the config"),
    Key([mod, "control"], "q", lazy.shutdown(), desc="Shutdown Qtile"),
    Key([mod], "b", lazy.spawn("firefox"), desc="Spawn Firefox"),
    Key([mod], "space", lazy.spawn("rofi -show drun"), desc="Spawn Rofi"),
    Key([mod], "e", lazy.spawn("thunar"), desc="File Manager cuz yea"),
    Key([mod], "i", lazy.spawn("xfce4-settings-manager"), desc="Settings panel"),
    Key([mod], "s", lazy.spawn("sh -c 'maim -s | xclip -selection clipboard -t image/png'"), desc="One Liner Screenshot"),
    Key([mod], "o", lazy.spawn("bash /home/luxymillian/powermenu.sh"), desc="Simple Power Menu")
]

for vt in range(1, 8):
    keys.append(
        Key(
            ["control", "mod1"],
            f"f{vt}",
            lazy.core.change_vt(vt).when(func=lambda: qtile.core.name == "wayland"),
            desc=f"Switch to VT{vt}",
        )
    )

groups = [Group(i) for i in "123456789"]

for i in groups:
    keys.extend([
        Key([mod], i.name, lazy.group[i.name].toscreen(), desc=f"Switch to group {i.name}"),
        Key([mod, "shift"], i.name, lazy.window.togroup(i.name, switch_group=True), desc=f"Move window to group {i.name}"),
    ])

# Custom Gruvbox Palette tailored directly to match wall1.png
colors = {
    "bg":           "#282828",  # Main bar background
    "bg0_h":        "#1d2021",  # Dark border color
    "sky_gray":     "#3c3836",  # Block highlights matching wallpaper night sky
    "moon_light":   "#ebdbb2",  # Cream text matching wallpaper moon
    "text_bright":  "#fbf1c7",  # Vivid active text
    "text_dim":     "#928374",  # Muted inactive tags
    "orange":       "#fe8019",  # Primary window active border
}

layouts = [
    layout.Columns(
        border_focus=colors["orange"],
        border_normal=colors["bg0_h"],
        border_width=3,
        margin=6,
    ),
    layout.Max(),
]

widget_defaults = dict(
    font="Maple Mono NF",
    fontsize=12,
    padding=6, # Bumped up slightly for better text breathing room
)
extension_defaults = widget_defaults.copy()

logo = os.path.join(os.path.dirname(libqtile.resources.__file__), "logo.png")
screens = [
    Screen(
        bottom=bar.Bar(
            [
                widget.GroupBox(
                    background=colors["bg"],
                    active=colors["text_bright"],
                    inactive=colors["text_dim"],
                    this_current_screen_border=colors["orange"],
                    highlight_method="line",
                    highlight_color=colors["sky_gray"],
                    padding_x=4,
                ),
                widget.Prompt(
                    background=colors["bg"],
                    foreground=colors["text_bright"]
                ),
                widget.WindowName(
                    background=colors["bg"],
                    foreground=colors["moon_light"]
                ),
                widget.Chord(
                    chords_colors={
                        "launch": ("#ff0000", "#ffffff"),
                    },
                    name_transform=lambda name: name.upper(),
                ),
                widget.GenPollText(
                    func=status_bar,
                    update_interval=1,
                    background=colors["bg"],
                    foreground=colors["text_bright"]
                ),
                widget.Systray(padding=0),
                widget.Clock(
                    format='|',
                ),
            ],
            28, # Bumped size slightly for cleaner vertical layout spacing
            background=colors["bg"]
        ),
    ),
]

fake_screens: list[Screen] | None = None
generate_screens: Callable[[list[Output]], list[Screen]] | None = None

mouse = [
    Drag([mod], "Button1", lazy.window.set_position_floating(), start=lazy.window.get_position()),
    Drag([mod], "Button3", lazy.window.set_size_floating(), start=lazy.window.get_size()),
    Click([mod], "Button2", lazy.window.bring_to_front()),
]

dgroups_key_binder = None
dgroups_app_rules = []
follow_mouse_focus = True
bring_front_click = False
floats_kept_above = True
cursor_warp = False
floating_layout = layout.Floating(
    float_rules=[
        *layout.Floating.default_float_rules,
        Match(wm_class="confirmreset"),
        Match(wm_class="makebranch"),
        Match(wm_class="maketag"),
        Match(wm_class="ssh-askpass"),
        Match(title="branchdialog"),
        Match(title="pinentry"),
    ]
)
auto_fullscreen = True
focus_on_window_activation = "smart"
focus_previous_on_window_remove = False
reconfigure_screens = True
auto_minimize = True
wl_input_rules = None
wl_xcursor_theme = None
wl_xcursor_size = 24
idle_timers = []
idle_inhibitors = []
wmname = "Qtile"
