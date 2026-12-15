import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim

import torchvision
import torchvision.transforms as transforms

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

transform = transforms.Compose(
	[transforms.ToTensor(),
	transforms.Normalize((0.5,0.5,0.5),(0.5,0.5,0.5))])

trainset = torchvision.datasets.CIFAR10(root='./data', train=True,
					download = True, transform=transform)
trainloader = torch.utils.data.DataLoader(transet, batch_size=4,
					shuffle=True, num_workers=2)

testset = torchvision.datasets.CIFAR10(root='./data', train=False,
					download=True, transform=transform)
testloader = torch.utils.data.DataLoader(testset, batch_size=4,
					shuffle=False, num_workser=2)

classes = ('plane', 'car', 'bird', 'cat',
           'deer', 'dog', 'frog', 'horse', 'ship', 'truck')

