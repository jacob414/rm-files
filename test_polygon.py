#!/usr/bin/env python3
"""Test script for filled polygon generation."""

from pathlib import Path
from rmscene import scene_items as si
from rmfiles import RemarkableNotebook

# Test 1: Simple filled polygon
def test_simple_polygon():
    """Draw a simple pentagon."""
    nb = RemarkableNotebook(output="test_simple_polygon.rm", deg=True)
    nb.layer("Test Layer").tool(
        pen=si.Pen.BALLPOINT_1,
        color=si.PenColor.BLACK,
        width=2,
        pressure=100,
    )

    # Simple pentagon
    points = [
        (100, 200),
        (200, 150),
        (250, 250),
        (150, 350),
        (50, 250),
    ]

    nb.filled_polygon(points, spacing_factor=0.25, edge_outline=True)
    nb.write()
    print("✓ Created test_simple_polygon.rm")


# Test 2: Cross-hatched polygon
def test_crosshatch_polygon():
    """Draw a cross-hatched polygon."""
    nb = RemarkableNotebook(output="test_crosshatch_polygon.rm", deg=True)
    nb.layer("Test Layer").tool(
        pen=si.Pen.BALLPOINT_1,
        color=si.PenColor.BLACK,
        width=2,
        pressure=100,
    )

    # Triangle
    points = [
        (150, 100),
        (300, 300),
        (50, 300),
    ]

    nb.filled_polygon(points, spacing_factor=0.25, cross_hatch=True, edge_outline=True)
    nb.write()
    print("✓ Created test_crosshatch_polygon.rm")


# Test 3: Complex polygon
def test_complex_polygon():
    """Draw a more complex polygon shape."""
    nb = RemarkableNotebook(output="test_complex_polygon.rm", deg=True)
    nb.layer("Test Layer").tool(
        pen=si.Pen.FINELINER_1,
        color=si.PenColor.BLACK,
        width=3,
        pressure=100,
    )

    # More complex shape with more vertices
    points = [
        (150, 100),
        (250, 120),
        (300, 200),
        (280, 300),
        (200, 350),
        (120, 320),
        (80, 240),
        (100, 150),
    ]

    nb.filled_polygon(points, spacing_factor=0.2, edge_outline=False)
    nb.write()
    print("✓ Created test_complex_polygon.rm")


# Test 4: Rotated polygon (star-like shape)
def test_star_polygon():
    """Draw a star-like polygon."""
    nb = RemarkableNotebook(output="test_star_polygon.rm", deg=True)
    nb.layer("Test Layer").tool(
        pen=si.Pen.MARKER_1,
        color=si.PenColor.BLACK,
        width=4,
        pressure=120,
    )

    # Star-like shape (concave polygon)
    import math
    center_x, center_y = 200, 250
    outer_r = 100
    inner_r = 50
    n_points = 5

    points = []
    for i in range(n_points * 2):
        angle = (math.pi * 2 * i) / (n_points * 2) - math.pi / 2
        r = outer_r if i % 2 == 0 else inner_r
        x = center_x + r * math.cos(angle)
        y = center_y + r * math.sin(angle)
        points.append((x, y))

    nb.filled_polygon(points, spacing_factor=0.3, cross_hatch=True, edge_outline=True)
    nb.write()
    print("✓ Created test_star_polygon.rm")


# Test 5: Different spacing factors
def test_spacing_variations():
    """Test different spacing factors."""
    nb = RemarkableNotebook(output="test_spacing_variations.rm", deg=True)
    nb.layer("Test Layer").tool(
        pen=si.Pen.BALLPOINT_1,
        color=si.PenColor.BLACK,
        width=2,
        pressure=100,
    )

    # Three identical shapes with different spacing
    base_points = [
        (50, 50),
        (120, 50),
        (120, 120),
        (50, 120),
    ]

    # Sparse (0.5)
    nb.filled_polygon(base_points, spacing_factor=0.5, edge_outline=True)

    # Medium (0.25) - offset right
    points_2 = [(x + 150, y) for x, y in base_points]
    nb.filled_polygon(points_2, spacing_factor=0.25, edge_outline=True)

    # Dense (0.1) - offset right again
    points_3 = [(x + 300, y) for x, y in base_points]
    nb.filled_polygon(points_3, spacing_factor=0.1, edge_outline=True)

    nb.write()
    print("✓ Created test_spacing_variations.rm")


if __name__ == "__main__":
    print("Testing polygon generation...")
    print()

    test_simple_polygon()
    test_crosshatch_polygon()
    test_complex_polygon()
    test_star_polygon()
    test_spacing_variations()

    print()
    print("All test files created successfully!")
    print("You can now transfer these .rm files to your ReMarkable tablet to review.")
