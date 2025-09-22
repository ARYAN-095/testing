"""
Machine learning utilities for the testing ground.
"""
import time
import math
import random
from typing import List, Tuple, Dict, Any


class SimpleMLModel:
    """A simple machine learning model for testing purposes."""
    
    def __init__(self, learning_rate: float = 0.01, epochs: int = 1000):
        self.learning_rate = learning_rate
        self.epochs = epochs
        self.weights = None
        self.bias = None
        self.training_history = []
    
    def sigmoid(self, x: float) -> float:
        """Sigmoid activation function."""
        return 1 / (1 + math.exp(-max(-500, min(500, x))))  # Prevent overflow
    
    def generate_training_data(self, num_samples: int = 10000) -> Tuple[List[List[float]], List[int]]:
        """Generate synthetic training data."""
        print(f"Generating {num_samples} training samples...")
        
        X = []
        y = []
        
        for _ in range(num_samples):
            # Generate 2D features
            x1 = random.uniform(-10, 10)
            x2 = random.uniform(-10, 10)
            
            # Simple classification rule: positive if x1 + x2 > 0
            label = 1 if (x1 + x2 + random.uniform(-1, 1)) > 0 else 0
            
            X.append([x1, x2])
            y.append(label)
        
        # Add some delay to simulate data loading
        time.sleep(1)
        
        return X, y
    
    def train(self, X: List[List[float]], y: List[int]) -> Dict[str, Any]:
        """Train the model using gradient descent."""
        print(f"Training model for {self.epochs} epochs...")
        
        # Initialize weights
        self.weights = [random.uniform(-1, 1) for _ in range(len(X[0]))]
        self.bias = random.uniform(-1, 1)
        
        num_samples = len(X)
        
        for epoch in range(self.epochs):
            total_loss = 0
            correct_predictions = 0
            
            # Shuffle data each epoch
            combined = list(zip(X, y))
            random.shuffle(combined)
            X_shuffled, y_shuffled = zip(*combined)
            
            for i in range(num_samples):
                # Forward pass
                z = sum(w * x for w, x in zip(self.weights, X_shuffled[i])) + self.bias
                prediction = self.sigmoid(z)
                
                # Calculate loss (binary cross-entropy)
                epsilon = 1e-15  # Prevent log(0)
                prediction = max(epsilon, min(1 - epsilon, prediction))
                loss = -(y_shuffled[i] * math.log(prediction) + 
                        (1 - y_shuffled[i]) * math.log(1 - prediction))
                total_loss += loss
                
                # Calculate accuracy
                pred_class = 1 if prediction > 0.5 else 0
                if pred_class == y_shuffled[i]:
                    correct_predictions += 1
                
                # Backward pass (gradient calculation)
                error = prediction - y_shuffled[i]
                
                # Update weights
                for j in range(len(self.weights)):
                    self.weights[j] -= self.learning_rate * error * X_shuffled[i][j]
                self.bias -= self.learning_rate * error
            
            # Record training metrics
            avg_loss = total_loss / num_samples
            accuracy = correct_predictions / num_samples
            
            self.training_history.append({
                'epoch': epoch + 1,
                'loss': avg_loss,
                'accuracy': accuracy
            })
            
            # Print progress every 100 epochs
            if (epoch + 1) % 100 == 0:
                print(f"Epoch {epoch + 1}/{self.epochs}, Loss: {avg_loss:.4f}, Accuracy: {accuracy:.4f}")
        
        final_metrics = self.training_history[-1]
        print(f"Training completed! Final accuracy: {final_metrics['accuracy']:.4f}")
        return final_metrics
    
    def predict(self, X: List[List[float]]) -> List[float]:
        """Make predictions on new data."""
        if self.weights is None:
            raise ValueError("Model must be trained before making predictions")
        
        predictions = []
        for sample in X:
            z = sum(w * x for w, x in zip(self.weights, sample)) + self.bias
            prediction = self.sigmoid(z)
            predictions.append(prediction)
        
        return predictions
    
    def evaluate(self, X: List[List[float]], y: List[int]) -> Dict[str, float]:
        """Evaluate the model on test data."""
        predictions = self.predict(X)
        
        correct = 0
        total_loss = 0
        
        for i, pred in enumerate(predictions):
            # Accuracy
            pred_class = 1 if pred > 0.5 else 0
            if pred_class == y[i]:
                correct += 1
            
            # Loss
            epsilon = 1e-15
            pred = max(epsilon, min(1 - epsilon, pred))
            loss = -(y[i] * math.log(pred) + (1 - y[i]) * math.log(1 - pred))
            total_loss += loss
        
        return {
            'accuracy': correct / len(y),
            'loss': total_loss / len(y)
        }


class DataAugmentation:
    """Class for data augmentation techniques."""
    
    def __init__(self):
        pass
    
    def add_noise(self, data: List[List[float]], noise_level: float = 0.1) -> List[List[float]]:
        """Add Gaussian noise to the data."""
        print(f"Adding noise with level {noise_level}...")
        
        noisy_data = []
        for sample in data:
            noisy_sample = []
            for feature in sample:
                noise = random.gauss(0, noise_level)
                noisy_sample.append(feature + noise)
            noisy_data.append(noisy_sample)
        
        # Simulate processing time
        time.sleep(0.5)
        return noisy_data
    
    def bootstrap_sample(self, X: List[List[float]], y: List[int], 
                        num_samples: int = None) -> Tuple[List[List[float]], List[int]]:
        """Create a bootstrap sample of the data."""
        if num_samples is None:
            num_samples = len(X)
        
        print(f"Creating bootstrap sample with {num_samples} samples...")
        
        X_bootstrap = []
        y_bootstrap = []
        
        for _ in range(num_samples):
            idx = random.randint(0, len(X) - 1)
            X_bootstrap.append(X[idx])
            y_bootstrap.append(y[idx])
        
        time.sleep(0.3)
        return X_bootstrap, y_bootstrap


def run_ml_pipeline():
    """Run a complete machine learning pipeline."""
    print("Starting ML pipeline...")
    
    # Initialize model
    model = SimpleMLModel(learning_rate=0.01, epochs=500)
    augmenter = DataAugmentation()
    
    # Generate and augment data
    X_train, y_train = model.generate_training_data(5000)
    X_test, y_test = model.generate_training_data(1000)
    
    # Add noise to training data
    X_train_noisy = augmenter.add_noise(X_train)
    
    # Create bootstrap samples
    X_bootstrap, y_bootstrap = augmenter.bootstrap_sample(X_train_noisy, y_train, 3000)
    
    # Train model
    training_results = model.train(X_bootstrap, y_bootstrap)
    
    # Evaluate model
    test_results = model.evaluate(X_test, y_test)
    
    print(f"Test Results: Accuracy = {test_results['accuracy']:.4f}, Loss = {test_results['loss']:.4f}")
    
    return {
        'training_results': training_results,
        'test_results': test_results,
        'model_weights': model.weights,
        'training_history': model.training_history[-5:]  # Last 5 epochs
    }


if __name__ == "__main__":
    run_ml_pipeline()