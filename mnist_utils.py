import matplotlib.pyplot as plt

def inspect_image(dataset, index):
    image, label = dataset[index]

    plt.imshow(image.squeeze(), cmap="gray")
    plt.title(f"Label: {label}")
    plt.axis("off")
    plt.show()




    