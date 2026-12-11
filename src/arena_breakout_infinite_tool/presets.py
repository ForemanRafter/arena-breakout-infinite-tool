"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Extract Radar': 'Extract Radar for Arena Breakout Infinite.',
    'Aimbot': 'Arena Breakout Infinite entry called Aimbot.',
    'No Recoil': 'Arena Breakout Infinite entry called No Recoil.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# g9ts-d509
