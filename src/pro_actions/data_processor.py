"""
Data processing module with computationally intensive operations.
"""
import time
import numpy as np
import pandas as pd
from typing import List, Tuple, Optional
import math


class DataProcessor:
    """A class for performing various data processing operations."""
    
    def __init__(self, data_size: int = 100000):
        """Initialize the data processor with a given data size."""
        self.data_size = data_size
        self.processed_data = None
    
    def generate_synthetic_data(self) -> pd.DataFrame:
        """Generate synthetic data for processing."""
        print(f"Generating synthetic data with {self.data_size} records...")
        
        # Simulate time-consuming data generation
        data = {
            'id': range(self.data_size),
            'value': np.random.randn(self.data_size),
            'category': np.random.choice(['A', 'B', 'C', 'D'], self.data_size),
            'timestamp': pd.date_range('2023-01-01', periods=self.data_size, freq='1min'),
            'score': np.random.uniform(0, 100, self.data_size)
        }
        
        # Add some computational delay
        time.sleep(2)
        
        return pd.DataFrame(data)
    
    def complex_statistical_analysis(self, data: pd.DataFrame) -> dict:
        """Perform complex statistical analysis on the data."""
        print("Performing complex statistical analysis...")
        
        results = {}
        
        # Calculate various statistics with intentional delays
        for category in data['category'].unique():
            category_data = data[data['category'] == category]
            
            # Compute multiple statistics
            results[category] = {
                'mean': category_data['value'].mean(),
                'std': category_data['value'].std(),
                'median': category_data['value'].median(),
                'percentiles': {
                    '25th': category_data['value'].quantile(0.25),
                    '75th': category_data['value'].quantile(0.75),
                    '90th': category_data['value'].quantile(0.9),
                    '95th': category_data['value'].quantile(0.95)
                },
                'correlation_with_score': category_data['value'].corr(category_data['score'])
            }
            
            # Add computational delay for each category
            time.sleep(0.5)
        
        return results
    
    def matrix_operations(self, size: int = 1000) -> np.ndarray:
        """Perform computationally intensive matrix operations."""
        print(f"Performing matrix operations with {size}x{size} matrices...")
        
        # Create large matrices
        matrix_a = np.random.randn(size, size)
        matrix_b = np.random.randn(size, size)
        
        # Matrix multiplication (computationally expensive)
        result = np.dot(matrix_a, matrix_b)
        
        # Additional operations
        eigenvalues = np.linalg.eigvals(result[:100, :100])  # Smaller subset for eigenvalues
        svd_result = np.linalg.svd(result[:100, :100], full_matrices=False)
        
        print(f"Matrix operations completed. Eigenvalues shape: {eigenvalues.shape}")
        return result
    
    def monte_carlo_simulation(self, num_simulations: int = 50000) -> float:
        """Run a Monte Carlo simulation to estimate pi."""
        print(f"Running Monte Carlo simulation with {num_simulations} iterations...")
        
        inside_circle = 0
        
        for _ in range(num_simulations):
            x = np.random.uniform(-1, 1)
            y = np.random.uniform(-1, 1)
            
            if x**2 + y**2 <= 1:
                inside_circle += 1
        
        pi_estimate = 4 * inside_circle / num_simulations
        print(f"Pi estimate: {pi_estimate}")
        return pi_estimate
    
    def fibonacci_calculation(self, n: int = 35) -> int:
        """Calculate Fibonacci number recursively (intentionally inefficient)."""
        print(f"Calculating Fibonacci number for n={n}...")
        
        def fib(n):
            if n <= 1:
                return n
            return fib(n-1) + fib(n-2)
        
        result = fib(n)
        print(f"Fibonacci({n}) = {result}")
        return result
    
    def process_all(self) -> dict:
        """Run all processing operations."""
        print("Starting comprehensive data processing...")
        
        # Generate data
        data = self.generate_synthetic_data()
        
        # Run various analyses
        stats = self.complex_statistical_analysis(data)
        matrix_result = self.matrix_operations(800)  # Smaller size for CI
        pi_estimate = self.monte_carlo_simulation(30000)  # Reduced for CI
        fib_result = self.fibonacci_calculation(30)  # Reduced for CI
        
        results = {
            'data_shape': data.shape,
            'statistics': stats,
            'matrix_determinant': np.linalg.det(matrix_result[:10, :10]),  # Small subset
            'pi_estimate': pi_estimate,
            'fibonacci_result': fib_result
        }
        
        self.processed_data = data
        print("All processing completed!")
        return results


def run_intensive_computations():
    """Main function to run all intensive computations."""
    processor = DataProcessor(data_size=50000)  # Moderate size for CI
    results = processor.process_all()
    return results


if __name__ == "__main__":
    run_intensive_computations()