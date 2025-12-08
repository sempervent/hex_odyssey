# Gameplay

## Overview

Hex Grid Oracle is a strategy game where you navigate a hex grid that slowly corrupts over time. Your objective is to stabilize threatened cells and prevent the spread of corruption across the entire grid.

## The Hex Grid

The game takes place on a hexagonal grid where each cell represents a location that can be in one of three states:

### Cell States

1. **Normal** (Blue)
   - Healthy, stable cells
   - Low corruption value (60-100)
   - Can degrade to Risk state over time

2. **Risk** (Orange/Yellow)
   - Cells showing signs of corruption
   - Moderate corruption value (30-60)
   - More likely to become Corrupted
   - Can be stabilized back to Normal

3. **Corrupted** (Red)
   - Fully corrupted cells
   - High corruption value (0-30)
   - Spread corruption to adjacent neighbors
   - Difficult to stabilize

## Corruption Mechanics

### Natural Decay

- Cells naturally degrade over time
- Normal cells have a small chance to transition to Risk
- Risk cells have a higher chance to become Corrupted
- Corrupted cells continue to decay

### Corruption Spread

- Corrupted cells can spread corruption to their neighbors
- Each tick, corrupted neighbors have a chance to reduce the value of adjacent cells
- This creates cascading corruption effects across the grid

### Stabilization

- Use the **SPACE** key to stabilize the current cell
- Stabilization:
  - Increases the cell's value (reducing corruption)
  - Costs 10 energy
  - Can transition cells from Risk back to Normal
  - More effective on less corrupted cells

## Player Mechanics

### Movement

Navigate the grid using:
- **WASD** or **Arrow Keys**: Move to adjacent hex cells
- **Q/E**: Move diagonally (hexagonal neighbors)

Movement is constrained to valid hex cells within the grid boundaries.

### Energy System

- Player starts with 100 energy
- Stabilization costs 10 energy per use
- Energy does not regenerate (in current version)
- Plan your stabilization actions carefully

## Strategy Tips

1. **Monitor Corruption**: Keep an eye on the corruption percentage in the HUD
2. **Prioritize Risk Cells**: Stabilize Risk cells before they become Corrupted
3. **Isolate Corrupted Areas**: Prevent corruption from spreading by stabilizing cells around corrupted regions
4. **Energy Management**: Use energy wisely - you have limited stabilization actions
5. **Movement Planning**: Position yourself strategically to reach threatened areas quickly

## HUD Information

The game displays:
- **Corruption Percentage**: Global percentage of corrupted cells
- **Tick Count**: Current simulation tick
- **Energy**: Remaining player energy

## Future Enhancements

Potential future gameplay features:
- Energy regeneration mechanics
- Different cell types or biomes
- Special events or challenges
- Multiple difficulty levels
- Win/loss conditions

