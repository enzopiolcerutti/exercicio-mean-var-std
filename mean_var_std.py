import numpy as np

def calculate(list):
    if len(list) != 9:
        raise ValueError("The list should have nine numbers in it.")
    
    matrix = np.array(list).reshape(3, 3)
    
    calculations = {
        'mean': [
            matrix.mean(axis=0).tolist(),
            matrix.mean(axis=1).tolist(),
            matrix.mean().item()
        ],
        'variance': [
            matrix.var(axis=0, ddof=0).tolist(),
            matrix.var(axis=1, ddof=0).tolist(),
            matrix.var(ddof=0).item()
        ],
        'standard deviation': [
            matrix.std(axis=0, ddof=0).tolist(),
            matrix.std(axis=1, ddof=0).tolist(),
            matrix.std(ddof=0).item()
        ],
        'max': [
            matrix.max(axis=0).tolist(),
            matrix.max(axis=1).tolist(),
            matrix.max().item()
        ],
        'min': [
            matrix.min(axis=0).tolist(),
            matrix.min(axis=1).tolist(),
            matrix.min().item()
        ],
        'sum': [
            matrix.sum(axis=0).tolist(),
            matrix.sum(axis=1).tolist(),
            matrix.sum().item()
        ]
    }
    
    return calculations