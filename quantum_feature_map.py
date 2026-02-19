import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Create simple toy dataset
np.random.seed(42)
X = np.random.rand(100, 2)
y = (X[:, 0] + X[:, 1] > 1).astype(int)

# Function: encode data into quantum circuit
def quantum_feature(x1, x2):
    qc = QuantumCircuit(2)
    qc.ry(x1 * np.pi, 0)
    qc.ry(x2 * np.pi, 1)
    qc.cx(0, 1)
    return qc

simulator = AerSimulator()

features = []

for sample in X:
    qc = quantum_feature(sample[0], sample[1])
    qc.save_statevector()
    result = simulator.run(qc).result()
    state = result.get_statevector()
    features.append(np.abs(state))

features = np.array(features)

X_train, X_test, y_train, y_test = train_test_split(features, y, test_size=0.2)

model = LogisticRegression()
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, pred))
