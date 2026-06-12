import sys

print(f'python version running: {sys.version}')

try:
    import torch
    print('pytorch framework installed')

    #checks if apple silicon gpu acceleration is available
    if torch.backends.mps.is_available():
        print('success! m2 gpu acceleration is available')

        #run a fast matrix calculation on the m2 gpu
        device = torch.device('mps')
        x = torch.ones(3,3,device = device)
        print(f'live test tensor created on hardware device: {x.device}')
    else:
        print("pytorch is installed, but it cannot see your mac's gpu and is running on cpu")
except ImportError:
    print('PyTorch framework is not installed in this specific python environment.')