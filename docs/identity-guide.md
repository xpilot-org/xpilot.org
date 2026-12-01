# XPilot Classic identity guide

*Draft, not official. Written for the 2010 www.xpilot.org and moved here from the About page in November 2026.*

XPilot is one game with several brands. This guide covers the original; for the others, see the [development lines](https://www.xpilot.org/development/#xp-forks).

XPilot is made by volunteers. No studio or budget stands behind it, and it does not try to compete with commercial titles. That it has passed its peak popularity is no cause for worry: most games peak for a year or two and then vanish. Really good games, like XPilot, are still around after decades.

## Classic colors

Taken from the XPilot client:

| Index | Color |
|---|---|
| 0 | `#000000` |
| 1 | `#ffffff` |
| 2 | `#4e7cff` |
| 3 | `#ff3a27` |
| 4 | `#33bb44` |
| 5 | `#992200` |
| 6 | `#bb7700` |
| 7 | `#ee9900` |

## Names

| Word | Description | Form |
|---|---|---|
| XPilot | Name of the game | Capital X and P, lowercase "ilot". No hyphen. |
| xpilot | File-name prefix for any implementation | All lowercase. |

## Terminology

Some XPilot terms have grown historical and get in the way of a modern presentation. This usage is recommended:

| Recommended term | Usage | Potential conflict |
|---|---|---|
| Bullets | Shots fired by the ship's cannons. | Other shots: be specific. |
| Space map | The definition of a region in space. The link to space may not be obvious to non-native speakers, hence the explicit term. | Key maps: be specific. |
| Ship items | Weapons and other devices installed in your ship. | |

## Command line

A subjective impression after seeing how the different development lines do it: executable names should avoid conflicts and be obvious to the user. Every file name should start with the name of the game and be all lowercase.

| Command | Description |
|---|---|
| `xpilot` | The preferred control center, graphical or text-based, possibly via `/etc/alternatives`. |
| `xpilot-client` | The preferred XPilot client. |
| `xpilot-<line>-client-<ui>` | An installed client of a development line with a specific user interface. |
| `xpilot-<line>-server`, `xpilot-<line>-replay`, … | Any other installed component of a development line. |

## www.xpilot.org (2010)

The website had three goals: to be a place where the development lines meet; to present the game well enough that new players can see its value; and to protect the intellectual property by documenting the development. You may use the xpilot.org design for a private XPilot page, as long as its heading is clearly distinct from xpilot.org's.

The site was mostly hand-written static HTML. XPilot predates HTML itself, and content-management systems came and went around it. Other XPilot sites vanished with their technology; this one is still here. We think in decades.

Blank picture templates for submissions: [128×128](https://www.xpilot.org/about/identity/templates/blank_128x128.png) and [240×240](https://www.xpilot.org/about/identity/templates/blank_240x240.png).
