"""Train a 2 → 5 → 1 network on the four XOR examples.

Run with Python and NumPy: python experiments/xor.py
Add --plot to rebuild the README figure with Matplotlib.
The four corners are training examples, not a separate test set.
"""

import numpy as np

X = np.array([[0., 0.], [0., 1.], [1., 0.], [1., 1.]])
y = np.array([[0.], [1.], [1.], [0.]])


def predict(x, weights):
    w1, b1, w2, b2 = weights
    hidden = np.tanh(x @ w1 + b1)
    probability = 1 / (1 + np.exp(-(hidden @ w2 + b2)))
    return hidden, probability


def train():
    rng = np.random.default_rng(7)
    w1 = rng.normal(size=(2, 5))
    b1 = np.zeros(5)
    w2 = rng.normal(size=(5, 1))
    b2 = np.zeros(1)
    weights = (w1, b1, w2, b2)

    for step in range(501):
        h, p = predict(X, weights)
        if step in (0, 100, 500):
            loss = -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))
            yield step, loss, tuple(a.copy() for a in weights)
        if step == 500:
            assert np.array_equal(p >= 0.5, y)
            return

        # The sigmoid and binary cross-entropy derivatives simplify to p - y.
        output_grad = (p - y) / len(X)
        hidden_grad = (output_grad @ w2.T) * (1 - h**2)
        w2 -= 0.5 * h.T @ output_grad
        b2 -= 0.5 * output_grad.sum(axis=0)
        w1 -= 0.5 * X.T @ hidden_grad
        b1 -= 0.5 * hidden_grad.sum(axis=0)


def plot(snapshots):
    from pathlib import Path
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap

    teal, orange = "#5cf1da", "#ffb365"
    palette = LinearSegmentedColormap.from_list(
        "probability", ["#036b78", "#092732", "#ad5225"]
    )
    axis = np.linspace(-0.32, 1.32, 151)
    xx, yy = np.meshgrid(axis, axis)
    grid = np.column_stack([xx.ravel(), yy.ravel()])
    fig, panels = plt.subplots(1, 3, figsize=(12, 4.8), facecolor="#061b26")
    fig.subplots_adjust(left=0.03, right=0.97, top=0.82, bottom=0.17, wspace=0.12)
    for ax, (step, loss, weights) in zip(panels, snapshots):
        _, probabilities = predict(grid, weights)
        z = probabilities.reshape(xx.shape)
        ax.contourf(xx, yy, z, levels=np.linspace(0, 1, 41), cmap=palette)
        ax.contour(xx, yy, z, levels=[0.5], colors="white", linewidths=1.8)
        for (x1, x2), target in zip(X, y.ravel()):
            color = orange if target else teal
            ax.scatter(x1, x2, s=720, c=color, edgecolor="#061b26", linewidth=1.8, zorder=3)
            ax.text(x1, x2, str(int(target)), ha="center", va="center",
                    color="#061b26", fontsize=16, weight="bold", zorder=4)
        ax.set_aspect("equal")
        ax.set_axis_off()
        ax.set_title(f"Step {step}", color="white", fontsize=22, pad=12)
        ax.text(0.5, -0.13, f"Loss {loss:.3f}", transform=ax.transAxes,
                color="#b7e4ee", fontsize=19, ha="center")
    fig.savefig(Path(__file__).resolve().parents[1] / "assets" / "xor.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true", help="Regenerate the chart")
    args = parser.parse_args()
    snapshots = list(train())
    for step, loss, weights in snapshots:
        _, p = predict(X, weights)
        print(f"Step {step:3d} | loss {loss:.3f} | P(1) {p.ravel().round(3)}")
    if args.plot:
        plot(snapshots)
