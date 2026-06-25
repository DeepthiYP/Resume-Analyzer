import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

data = pd.read_csv("data.csv")
X = data['X'].values
Y = data['Y'].values

# Add bias term
X_mat = np.c_[np.ones(len(X)), X]

tau = 0.5  # bandwidth

def lwlr(query_point, X, Y, tau):
    m = len(X)
    W = np.eye(m)
    
    for i in range(m):
        diff = query_point - X[i]
        W[i, i] = np.exp(-diff**2 / (2 * tau**2))
    
    X_mat = np.c_[np.ones(m), X]
    theta = np.linalg.pinv(X_mat.T @ W @ X_mat) @ (X_mat.T @ W @ Y)
    
    return np.array([1, query_point]) @ theta

# Predictions
Y_pred = np.array([lwlr(x, X, Y, tau) for x in X])

# Plot
plt.scatter(X, Y, color='blue', label='Data')
plt.plot(X, Y_pred, color='red', label='LWR Fit')
plt.legend()
plt.show()