"""Generate the Yokoi Laboratory logo as a transparent SVG.

Requirements: numpy, matplotlib
Usage: python scripts/generate_lab_logo.py --output logo.svg
"""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.patches import Polygon


CUBE_SIZE = 1.0
CUBE_COLOR = "#8D8D8D"
CUBE_LINEWIDTH = 20
Y_COLOR = "#000000"
Y_SCALE = 0.6
Y_BOTTOM_SCALE = 1.15


def rotate(points: np.ndarray, angle_deg: float) -> np.ndarray:
    """Rotate two-dimensional points about the origin counterclockwise."""
    theta = np.deg2rad(angle_deg)
    rotation = np.array([
        [np.cos(theta), -np.sin(theta)],
        [np.sin(theta), np.cos(theta)],
    ])
    return points @ rotation.T


def draw_line(
    ax: Axes, start: np.ndarray, end: np.ndarray, color: str, linewidth: float
) -> None:
    """Draw a line segment with rounded ends."""
    ax.plot(
        [start[0], end[0]],
        [start[1], end[1]],
        color=color,
        linewidth=linewidth,
        solid_capstyle="round",
        solid_joinstyle="round",
    )


def draw_cube(ax: Axes, size: float, color: str, linewidth: float) -> None:
    """Draw the isometric cube outline and three inward-facing edges."""
    half_width = np.sqrt(3) / 2 * size
    top = np.array([0, size])
    upper_right = np.array([half_width, 0.5 * size])
    lower_right = np.array([half_width, -0.5 * size])
    bottom = np.array([0, -size])
    lower_left = np.array([-half_width, -0.5 * size])
    upper_left = np.array([-half_width, 0.5 * size])

    vertices = [top, upper_right, lower_right, bottom, lower_left, upper_left, top]
    for start, end in zip(vertices[:-1], vertices[1:]):
        draw_line(ax, start, end, color, linewidth)

    # Leave a small gap at each outer vertex. The bottom edge is shorter
    # to accommodate the elongated lower arm of the Y.
    inset = 0.01 * size
    inner_edges = [
        (upper_left, np.array([np.sqrt(3) / 2, -0.5]), size / 3),
        (upper_right, np.array([-np.sqrt(3) / 2, -0.5]), size / 3),
        (bottom, np.array([0, 1]), size / 4),
    ]
    for vertex, direction, length in inner_edges:
        draw_line(
            ax,
            vertex + direction * inset,
            vertex + direction * (inset + length),
            color,
            linewidth,
        )


def draw_y(ax: Axes, size: float, color: str, bottom_scale: float) -> None:
    """Draw a three-armed Y with an elongated lower arm."""
    # The original arm profile is defined in units of 11.7.
    arm = np.array([
        [0.0, 0.0],
        [1.2, 0.0],
        [1.2, -5.2],
        [1.5, -9.5],
        [1.7, -10.5],
        [0.0, -11.7],
        [-1.7, -10.5],
        [-1.5, -9.5],
        [-1.2, -5.2],
        [-1.2, 0.0],
        [0.0, 0.0],
    ]) * size / 11.7

    bottom_arm = arm.copy()
    bottom_arm[:, 1] *= bottom_scale

    for angle, profile in [(0, bottom_arm), (120, arm), (240, arm)]:
        ax.add_patch(
            Polygon(
                rotate(profile, angle),
                closed=True,
                facecolor=color,
                edgecolor=color,
                linewidth=0,
            )
        )


def draw_logo() -> Figure:
    """Create the logo using the original geometry, colors, and framing."""
    fig, ax = plt.subplots(figsize=(10, 10))
    draw_cube(ax, CUBE_SIZE, CUBE_COLOR, CUBE_LINEWIDTH)
    draw_y(ax, CUBE_SIZE * Y_SCALE, Y_COLOR, Y_BOTTOM_SCALE)

    ax.set_aspect("equal")
    ax.set_xlim(-CUBE_SIZE, CUBE_SIZE)
    ax.set_ylim(-CUBE_SIZE - 0.15, CUBE_SIZE + 0.15)
    ax.axis("off")
    return fig


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("logo.svg"),
        help="Path to the output SVG (default: logo.svg).",
    )
    args = parser.parse_args()

    args.output.parent.mkdir(parents=True, exist_ok=True)
    # Fix SVG IDs and omit the timestamp for reproducible output.
    with matplotlib.rc_context({"svg.hashsalt": "yokoi-lab-logo"}):
        fig = draw_logo()
        try:
            fig.savefig(
                args.output,
                format="svg",
                bbox_inches="tight",
                pad_inches=0.1,
                dpi=300,
                transparent=True,
                metadata={"Date": None},
            )
        finally:
            plt.close(fig)
    print(f"Saved logo to {args.output}")


if __name__ == "__main__":
    main()
