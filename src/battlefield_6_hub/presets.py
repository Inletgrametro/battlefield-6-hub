"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'No Recoil': 'Preset No Recoil on the Battlefield 6 page. Mark wprk.',
    'ESP': 'Battlefield 6 entry called ESP.',
    'Aimbot kp4': 'Battlefield 6 entry called Aimbot kp4.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# 6pvd-e949
