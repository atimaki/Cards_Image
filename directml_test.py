import time

import torch
import torch_directml
from torch import nn


def timed(name, fn):
    start = time.perf_counter()
    value = fn()
    print(f"{name}: {time.perf_counter() - start:.3f} s")
    return value


device = torch_directml.device()
print("DirectML eszköz:", device)

matrix = torch.randn(1024, 1024).to(device)
timed("DirectML 1024x1024 mátrixszorzás", lambda: (matrix @ matrix.T).cpu())

model = nn.Sequential(
    nn.Conv2d(3, 32, 3, padding=1),
    nn.BatchNorm2d(32),
    nn.ReLU(),
    nn.Conv2d(32, 64, 3, padding=1),
    nn.ReLU(),
    nn.AdaptiveAvgPool2d(1),
    nn.Flatten(),
    nn.Linear(64, 53),
).to(device)
optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3)
criterion = nn.CrossEntropyLoss()
images = torch.randn(16, 3, 224, 224).to(device)
labels = torch.randint(0, 53, (16,)).to(device)


def training_step():
    optimizer.zero_grad(set_to_none=True)
    loss = criterion(model(images), labels)
    loss.backward()
    optimizer.step()
    return loss.detach().cpu().item()


timed("Első CNN-tanítási lépés (fordítás / bemelegítés)", training_step)
loss = timed("Második CNN-tanítási lépés", training_step)
print("Veszteség:", loss)
print("DirectML CPU-n kívüli tanítási teszt sikeres.")
