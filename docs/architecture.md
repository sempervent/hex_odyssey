# Architecture

This document describes the high-level architecture of Hex Grid Oracle, including module responsibilities, the game loop, coordinate systems, and potential future extensions.

## Module Responsibilities

### `__main__.py`
- Entry point for the application
- Initializes Pygame
- Creates and runs the Game instance
- Handles cleanup on exit

### `config.py`
- Central configuration file
- Defines constants for:
  - Screen dimensions and FPS
  - Grid size and hex radius
  - Color palette
  - Game mechanics (corruption rates, tick rates)
- Easy to tweak for gameplay balance

### `hex_cell.py`
- Defines the `HexCell` class
- Manages individual cell state (Normal, Risk, Corrupted)
- Implements corruption mechanics:
  - State transitions
  - Value decay
  - Stabilization
- Provides color mapping for rendering

### `grid.py`
- Manages the hex grid collection
- Handles coordinate conversions (hex to pixel)
- Provides neighbor lookup
- Implements grid-wide updates
- Calculates global statistics (corruption percentage)

### `player.py`
- Represents the player character
- Tracks position on the grid
- Handles movement between cells
- Manages energy and stabilization actions

### `game.py`
- Central game loop and state management
- Coordinates all game systems
- Handles input events
- Manages rendering pipeline
- Controls frame rate and tick timing

### `states.py`
- Defines game state enumeration
- Currently supports: MENU, PLAYING, PAUSED, GAME_OVER
- Extensible for future state additions

### `ui.py`
- UI rendering helpers
- Text rendering utilities
- HUD drawing functions
- Keeps UI logic separate from game logic

## Game Loop

The main game loop follows this structure:

```
1. Initialize
   - Create Game instance
   - Initialize Pygame
   - Create Grid and Player

2. Main Loop (while running)
   a. Handle Events
      - Process input (keyboard, mouse, window close)
      - Update game state based on input
   
   b. Update
      - Update grid (at specified tick rate)
      - Update player state
      - Process game logic
   
   c. Render
      - Clear screen
      - Draw grid cells
      - Draw player
      - Draw HUD
      - Draw UI elements
      - Flip display buffer
   
   d. Frame Limiting
      - Tick clock to maintain target FPS

3. Cleanup
   - Quit Pygame
   - Release resources
```

### Update Timing

- **Frame Rate**: 60 FPS (configurable)
- **Tick Rate**: Grid updates every N frames (default: 30)
- This separation allows smooth rendering while controlling simulation speed

## Coordinate System

### Axial Coordinates

The game uses **axial coordinates** (q, r) for hex grid representation:

- **q**: Column-like coordinate
- **r**: Row-like coordinate
- Each hex has 6 neighbors at offsets:
  - (1, 0), (1, -1), (0, -1)
  - (-1, 0), (-1, 1), (0, 1)

### Pixel Conversion

Hex coordinates are converted to pixel positions using:

```
x = radius * (√3 * q + √3/2 * r)
y = radius * (3/2 * r)
```

This provides consistent hexagonal spacing for rendering.

### Grid Layout

The grid uses a simple rectangular layout with offset coordinates internally, converted to axial for hex math. This provides:
- Easy iteration (nested loops)
- Predictable neighbor relationships
- Simple boundary checking

## Corruption System

### State Machine

Each cell follows a state progression:

```
Normal → Risk → Corrupted
  ↑        ↑
  └────────┘ (via stabilization)
```

### Update Logic

1. **Natural Decay**: Random chance for state transitions
2. **Neighbor Spread**: Corrupted cells affect neighbors
3. **Gradual Decay**: Continuous value reduction for non-normal cells
4. **Stabilization**: Player action increases value, potentially reversing state

### Value System

- Cells have a value from 0-100
- State is determined by value thresholds:
  - 0-30: Corrupted
  - 30-60: Risk
  - 60-100: Normal
- Value changes drive state transitions

## Rendering Pipeline

1. **Background**: Fill screen with background color
2. **Grid Cells**: Draw each hex cell with state-based color
3. **Player Marker**: Draw player indicator at current position
4. **HUD Overlay**: Draw semi-transparent HUD with stats
5. **UI Elements**: Draw instructions and other UI

## Data Flow

```
Input Events → Game.handle_events()
                    ↓
              Player.move() / Player.stabilize()
                    ↓
              Game.update()
                    ↓
              Grid.update()
                    ↓
              HexCell.update(neighbors)
                    ↓
              Game.draw()
                    ↓
              Grid.iter_cells() → HexCell.to_color()
                    ↓
              Render to screen
```

## Future Extensions

### Potential Features

1. **Biomes/Regions**
   - Different cell types with unique properties
   - Varied corruption mechanics per biome
   - Visual distinction between regions

2. **Events System**
   - Random events affecting grid
   - Special corruption patterns
   - Player-triggered events

3. **Advanced Corruption Logic**
   - Multiple corruption types
   - Corruption resistance per cell
   - Chain reactions and cascades

4. **Game States**
   - Menu system
   - Pause functionality
   - Game over conditions
   - Win/loss scenarios

5. **Player Progression**
   - Energy regeneration
   - Upgrades and abilities
   - Multiple stabilization types

6. **Visual Enhancements**
   - Animations for state transitions
   - Particle effects
   - Smooth camera movement
   - Zoom functionality

7. **Audio**
   - Background music
   - Sound effects for actions
   - Ambient corruption sounds

### Architecture Considerations

- Keep modules focused and loosely coupled
- Use configuration for tunable values
- Maintain clear separation between:
  - Game logic (grid, cells)
  - Presentation (rendering, UI)
  - Control (input, game loop)
- Design for extensibility without breaking existing functionality

## Performance Considerations

- Grid updates are batched (every N frames)
- Rendering uses efficient Pygame primitives
- No unnecessary object creation in hot paths
- Simple data structures (dicts, lists) for fast lookups

## Testing Strategy

- Unit tests for core logic (grid, cells)
- Integration tests for corruption mechanics
- Visual/manual testing for rendering
- Focus on deterministic behavior where possible

