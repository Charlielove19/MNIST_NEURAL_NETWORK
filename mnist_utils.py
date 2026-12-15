import matplotlib.pyplot as plt

def inspect_image(dataset, index):
    image, label = dataset[index]

    plt.imshow(image.squeeze(), cmap="gray")
    plt.title(f"Label: {label}")
    plt.axis("off")
    plt.show()




    

def show_incorrect_grid(incorrect, n=25, cols=5, start=0):
    """Plot a grid of misclassified images.

    incorrect: list of (index, prediction, label, image) tuples.
    n: how many images to show, starting at `start`.
    """
    subset = incorrect[start:start + n]
    rows = -(-len(subset) // cols)  # ceiling division

    fig, axes = plt.subplots(rows, cols, figsize=(cols * 2, rows * 2.3))
    axes = axes.flatten() if hasattr(axes, "flatten") else [axes]

    for ax in axes:
        ax.axis("off")

    for ax, (index, prediction, label, image) in zip(axes, subset):
        ax.imshow(image.squeeze(), cmap="gray")
        ax.set_title(f"Pred: {int(prediction)}  Actual: {int(label)}", fontsize=9)

    fig.suptitle(f"Incorrect predictions ({len(incorrect)} total)")
    plt.tight_layout()
    plt.show()
