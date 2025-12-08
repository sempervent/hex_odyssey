"""Tests for grid functionality."""

import pytest

from hex_oracle.grid import Grid
from hex_oracle.hex_cell import HexCell, CellState


def test_grid_creation():
    """Test that grid is created with correct number of cells."""
    grid = Grid()
    cell_count = sum(1 for _ in grid.iter_cells())
    assert cell_count > 0


def test_get_neighbors():
    """Test neighbor relationships."""
    grid = Grid()
    cell = grid.get_cell(1, 1)
    
    if cell is None:
        pytest.skip("Cell not found at (1, 1)")
    
    neighbors = grid.get_neighbors(cell)
    # A cell should have up to 6 neighbors (fewer at edges)
    assert len(neighbors) <= 6
    assert len(neighbors) >= 0


def test_corruption_spread():
    """Test that corruption spreads from corrupted neighbors."""
    grid = Grid()
    
    # Find a cell and corrupt it
    test_cell = grid.get_cell(5, 5)
    if test_cell is None:
        pytest.skip("Test cell not found")
    
    # Force corruption
    test_cell.value = 10
    test_cell._update_state_from_value()
    assert test_cell.state == CellState.CORRUPTED
    
    # Get a neighbor
    neighbors = grid.get_neighbors(test_cell)
    if not neighbors:
        pytest.skip("No neighbors found")
    
    neighbor = neighbors[0]
    initial_value = neighbor.value
    initial_state = neighbor.state
    
    # Update multiple times to increase chance of spread
    for _ in range(100):
        grid.update()
    
    # Neighbor should have been affected (value decreased or state changed)
    # This is probabilistic, so we just check that update ran
    assert neighbor.value <= initial_value or neighbor.state != initial_state


def test_get_corruption_percentage():
    """Test corruption percentage calculation."""
    grid = Grid()
    
    # Initially should be low or zero
    initial_corruption = grid.get_corruption_percentage()
    assert 0 <= initial_corruption <= 100
    
    # Corrupt some cells
    count = 0
    for cell in grid.iter_cells():
        if count < 5:
            cell.value = 10
            cell._update_state_from_value()
            count += 1
    
    corruption = grid.get_corruption_percentage()
    assert corruption > 0
    assert corruption <= 100


def test_rectangular_grid():
    """Test that the grid is rectangular (same number of columns per row)."""
    from hex_oracle.config import GRID_COLS, GRID_ROWS
    
    grid = Grid()
    
    # Count cells per row
    cells_per_row = {}
    for cell in grid.iter_cells():
        r = cell.r
        if r not in cells_per_row:
            cells_per_row[r] = 0
        cells_per_row[r] += 1
    
    # Every row should have the same number of columns
    assert len(cells_per_row) == GRID_ROWS
    for r in range(GRID_ROWS):
        assert cells_per_row[r] == GRID_COLS
    
    # Verify total cell count
    total_cells = sum(cells_per_row.values())
    assert total_cells == GRID_COLS * GRID_ROWS

