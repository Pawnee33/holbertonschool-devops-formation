#!/usr/bin/env python3
"""A tiny DevOps maintenance bot."""


def validate_energy(energy):
    if energy > 100:
        energy = 100
    if energy < 0:
        energy = 0
    return energy

def bot_status(name, energy):
    energy = validate_energy(energy)
    return f"{name} is online with {energy}% energy"
  
def deploy():
    return "Deployment started"


if __name__ == "__main__":
    print(bot_status("HolbieBot", 100))
    print(deploy())
    print(bot_status("HolbieBot", 150))
    print(bot_status("HolbieBot", -20))
