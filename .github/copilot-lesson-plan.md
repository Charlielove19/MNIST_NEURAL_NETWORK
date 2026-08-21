

---

# MNIST Neural Networks — Learning Curriculum

This project should follow a progressive curriculum that builds from Python/PyTorch fundamentals toward a complete MNIST neural network.

The curriculum should balance:

* Understanding how neural networks work internally.
* Learning the mathematics at an intuitive and practical level.
* Writing code and experimenting independently.
* Learning standard PyTorch workflows and abstractions.
* Gradually building toward a complete MNIST classifier.

Do not rush through the curriculum. Each topic may take multiple lessons where necessary.

---

## Phase 1 — Tensors and Numerical Computing

### Lesson 1 — Understanding Tensors

Learn what tensors are and why they are the fundamental data structure used by PyTorch.

Cover:

* What a tensor is.
* Scalars, vectors, matrices, and higher-dimensional tensors.
* Tensor dimensions, rank, and shape.
* Creating tensors.
* Inspecting tensors.
* `shape`, `dtype`, and `device`.
* Basic tensor indexing.
* Basic tensor operations.
* CPU vs GPU tensors.
* Why neural networks represent data as tensors.

The goal is to be comfortable looking at a tensor and understanding what its dimensions represent.

---

### Lesson 2 — Tensor Manipulation and Shapes

Develop a deeper understanding of how tensor shapes change.

Cover:

* Indexing and slicing.
* Reshaping tensors.
* `view()` and `reshape()`.
* Adding and removing dimensions.
* `squeeze()` and `unsqueeze()`.
* Transposing tensors.
* Concatenation and stacking.
* Broadcasting.

Focus heavily on predicting tensor shapes before running operations.

The goal is to develop intuition for how data moves through a neural network.

---

### Lesson 3 — Mathematical Operations with Tensors

Learn the mathematical operations that will eventually power neurons and neural network layers.

Cover:

* Element-wise operations.
* Addition, subtraction, multiplication, and division.
* The difference between element-wise multiplication and matrix multiplication.
* Dot products.
* Matrix multiplication.
* `torch.matmul()` and the `@` operator.
* How tensor shapes determine whether operations are valid.

The goal is to understand why matrix multiplication is fundamental to neural networks.

---

## Phase 2 — Understanding the MNIST Data

### Lesson 4 — What Is MNIST?

Introduce the actual problem we are trying to solve.

Cover:

* What MNIST contains.
* Training vs test data.
* Images and labels.
* What classification means.
* What the neural network's input and output will represent.
* How handwritten digits become numerical data.

Use visualisations to inspect actual MNIST digits.

The goal is to understand exactly what information enters the neural network and what we want it to produce.

---

### Lesson 5 — Images as Tensors

Understand how an image is represented numerically.

Cover:

* Pixels.
* Grayscale values.
* Image dimensions.
* Why an MNIST image is `28 × 28`.
* Image tensors.
* Inspecting pixel values.
* Visualising tensors as images.
* Understanding batches of images.

Explore shapes such as:

```text
28 × 28
```

and eventually:

```text
batch × channels × height × width
```

The goal is to understand what every dimension represents.

---

### Lesson 6 — Preparing Data for a Neural Network

Learn how raw image data becomes suitable input for a simple neural network.

Cover:

* Flattening a `28 × 28` image.
* Why flattening produces 784 input values.
* The relationship between image shape and feature vectors.
* Normalisation.
* Why neural networks generally benefit from scaled inputs.

Connect:

```text
28 × 28 image
        ↓
flatten
        ↓
784 input features
```

The goal is to understand what the network will actually receive as input.

---

## Phase 3 — Building a Neuron

### Lesson 7 — The Simplest Possible Neuron

Introduce the fundamental unit of a neural network.

Cover:

* Inputs.
* Weights.
* Bias.
* Weighted sums.
* The basic neuron equation:

```text
output = inputs × weights + bias
```

Initially implement this manually using small tensors.

Then connect the implementation to PyTorch operations.

The goal is to understand what a neuron actually calculates.

---

### Lesson 8 — From One Neuron to a Layer

Expand from a single neuron to multiple neurons.

Cover:

* Multiple sets of weights.
* Why matrix multiplication allows many neurons to operate efficiently.
* Input features.
* Output features.
* Weight matrices.
* Bias vectors.
* Output shapes.

Manually explore the equivalent operations before introducing:

```python
nn.Linear
```

Then learn how `nn.Linear` represents the same concept.

The goal is to understand what happens inside a PyTorch linear layer.

---

### Lesson 9 — Activation Functions

Learn why stacking only linear layers is not enough.

Cover:

* Linear transformations.
* Why multiple linear layers collapse into another linear transformation.
* Non-linearity.
* ReLU.
* Sigmoid.
* Tanh.

Focus primarily on understanding **why ReLU is useful** for our MNIST model.

Use visualisations where useful.

Then use:

```python
torch.relu()
```

and:

```python
nn.ReLU()
```

The goal is to understand what an activation function changes and why neural networks need them.

---

## Phase 4 — Building the Forward Pass

### Lesson 10 — From Image to Prediction

Combine the previous concepts.

Build the conceptual pipeline:

```text
MNIST image
      ↓
Flatten
      ↓
Linear layer
      ↓
Activation
      ↓
Linear layer
      ↓
Output
```

Understand:

* Inputs.
* Hidden layers.
* Outputs.
* Forward propagation.
* Tensor shapes at every stage.

The goal is to manually trace a piece of data through the network.

---

### Lesson 11 — Understanding Network Outputs

Understand what the network should produce for ten possible digits.

Cover:

* One output per digit.
* Output vectors.
* Scores/logits.
* Why the largest output corresponds to the predicted class.
* `argmax()`.

Introduce the idea of probabilities without yet relying heavily on them.

The goal is to understand how:

```text
[score0, score1, ..., score9]
```

becomes:

```text
Predicted digit = 7
```

---

### Lesson 12 — Softmax and Probabilities

Cover:

* Why raw network outputs are not probabilities.
* Softmax.
* Probability distributions.
* Why probabilities sum to one.
* Confidence.

Use small manually created examples before applying it to the network.

Introduce:

```python
torch.softmax()
```

The goal is to understand how network scores can be interpreted as probabilities.

---

## Phase 5 — Learning From Mistakes

### Lesson 13 — What Is a Loss Function?

Introduce the fundamental question:

> How does the network know whether its prediction was good?

Cover:

* Predictions vs correct labels.
* Measuring error.
* Loss.
* Why accuracy alone is not sufficient for training.
* Classification loss.

Build intuition before introducing PyTorch's loss functions.

---

### Lesson 14 — Cross-Entropy Loss

Focus on the loss function we will likely use for MNIST.

Cover:

* Why incorrect confident predictions should be penalised heavily.
* The intuition behind cross-entropy.
* Log probabilities at a conceptual level.
* Why PyTorch's `CrossEntropyLoss` expects logits.

Use small examples.

Then introduce:

```python
nn.CrossEntropyLoss()
```

The goal is to understand what the loss value is telling us.

---

## Phase 6 — Gradients and Learning

### Lesson 15 — Functions, Slopes and Gradients

Step away briefly from neural networks to understand the mathematical idea of a gradient.

Cover:

* Functions.
* Slopes.
* Derivatives.
* Partial derivatives.
* Gradients.

Use simple visual examples.

The goal is to understand:

> A gradient tells us how changing something changes the result.

---

### Lesson 16 — Autograd

Introduce PyTorch's automatic differentiation.

Cover:

* `requires_grad`.
* Computational graphs.
* `backward()`.
* `.grad`.

Use extremely small examples before applying this to the network.

The goal is to understand what PyTorch is tracking and what appears after calling:

```python
loss.backward()
```

---

### Lesson 17 — Backpropagation

Connect gradients to the neural network.

Cover:

* Loss at the output.
* Working backwards through the network.
* How each weight contributed to the error.
* Chain rule at an intuitive level.
* Gradient flow.

Do not require a full symbolic derivation unless useful.

The goal is to understand what backpropagation is doing conceptually.

---

### Lesson 18 — Gradient Descent

Cover how gradients actually improve the model.

Cover:

* Parameters.
* Learning rate.
* Moving in the direction that reduces loss.
* Why we move opposite the gradient.
* Overshooting.
* Slow learning.

Experiment with simple examples before applying it to MNIST.

The goal is to understand:

```text
weights
   ↓
prediction
   ↓
loss
   ↓
gradient
   ↓
update weights
   ↓
better prediction
```

---

### Lesson 19 — PyTorch Optimisers

Now introduce PyTorch's abstraction.

Cover:

```python
optimizer.zero_grad()
loss.backward()
optimizer.step()
```

Understand exactly what each line does.

Introduce:

```python
torch.optim.SGD
```

and later compare it conceptually with Adam.

The goal is to understand what an optimiser automates.

---

## Phase 7 — Real Training Data

### Lesson 20 — Batches

Cover:

* Why we don't necessarily train on the entire dataset at once.
* Batch size.
* One training example vs a batch.
* Tensor shapes with batches.
* Batch processing on the GPU.

The goal is to understand how the network processes:

```text
batch_size × features
```

rather than one image at a time.

---

### Lesson 21 — Dataset and DataLoader

Introduce the standard PyTorch data pipeline.

Cover:

* `Dataset`.
* `DataLoader`.
* Shuffling.
* Batch size.
* Iteration.

Connect these abstractions to what you already understand about batches.

The goal is to comfortably inspect a batch and understand its structure.

---

## Phase 8 — Building a Real PyTorch Model

### Lesson 22 — `nn.Module`

Introduce the standard way of defining neural networks in PyTorch.

Cover:

* What `nn.Module` represents.
* `__init__`.
* `forward`.
* Layers as objects.
* Parameters.

Connect this back to the manually explored:

```text
weights + biases
matrix multiplication
activation functions
```

The goal is to understand that `nn.Module` is an organised way to represent the network rather than magic.

---

### Lesson 23 — Build the MNIST Network

Build the first complete model.

Potential architecture:

```text
784 inputs
    ↓
Hidden layer
    ↓
ReLU
    ↓
Hidden layer
    ↓
10 outputs
```

Before implementing, predict the tensor shape at every stage.

The goal is to be able to explain every component of the model.

---

### Lesson 24 — The Complete Training Loop

Combine everything.

Cover:

```text
Load batch
    ↓
Forward pass
    ↓
Calculate loss
    ↓
Clear gradients
    ↓
Backpropagation
    ↓
Update parameters
    ↓
Repeat
```

Implement the training loop yourself with guidance.

The goal is to understand every line rather than copying a standard PyTorch training loop.

---

## Phase 9 — Evaluation

### Lesson 25 — Testing the Model

Cover:

* Training mode vs evaluation mode.
* `model.train()`.
* `model.eval()`.
* `torch.no_grad()`.
* Accuracy.

Understand why these exist rather than simply memorising the commands.

---

### Lesson 26 — Understanding Predictions

Inspect the model's behaviour.

Cover:

* Correct predictions.
* Incorrect predictions.
* Confidence.
* Visualising predictions alongside MNIST images.

The goal is to understand **how the model behaves**, not just its final accuracy number.

---

## Phase 10 — Experiments and Improvements

Once the first complete model works, begin experimenting.

Possible lessons:

### Architecture

Experiment with:

* More/fewer neurons.
* More/fewer layers.

### Activations

Compare:

* ReLU.
* Other activation functions where useful.

### Optimisation

Compare:

* SGD.
* Adam.

### Hyperparameters

Explore:

* Learning rate.
* Batch size.
* Number of epochs.

### Overfitting

Learn:

* Training accuracy vs test accuracy.
* Generalisation.
* Why a model can memorise training data.

### Regularisation

Potentially introduce:

* Dropout.
* Weight decay.

The goal is to learn how machine learning experimentation actually works.

---

## Final Goal

By the end of the project, I should be able to start with:

```python
import torch
```

and explain and build an MNIST neural network from the ground up.

I should understand the journey:

```text
Image
 ↓
Tensor
 ↓
Features
 ↓
Weighted sums
 ↓
Layers
 ↓
Activation functions
 ↓
Predictions
 ↓
Loss
 ↓
Gradients
 ↓
Backpropagation
 ↓
Optimisation
 ↓
Training
 ↓
Evaluation
```

---


