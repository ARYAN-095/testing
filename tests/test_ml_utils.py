"""
Test ML utilities module.
"""
import pytest
import time
import sys
import os
import math

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from pro_actions.ml_utils import SimpleMLModel, DataAugmentation, run_ml_pipeline


class TestSimpleMLModel:
    """Test cases for SimpleMLModel class."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.model = SimpleMLModel(learning_rate=0.1, epochs=100)
    
    def test_initialization(self):
        """Test model initialization."""
        assert self.model.learning_rate == 0.1
        assert self.model.epochs == 100
        assert self.model.weights is None
        assert self.model.bias is None
        assert self.model.training_history == []
    
    def test_sigmoid_function(self):
        """Test sigmoid activation function."""
        # Test standard cases
        assert abs(self.model.sigmoid(0) - 0.5) < 1e-6
        assert self.model.sigmoid(10) > 0.9
        assert self.model.sigmoid(-10) < 0.1
        
        # Test extreme values (should not cause overflow)
        assert 0 < self.model.sigmoid(1000) <= 1
        assert 0 <= self.model.sigmoid(-1000) < 1
    
    def test_generate_training_data(self):
        """Test training data generation."""
        X, y = self.model.generate_training_data(num_samples=100)
        
        assert len(X) == 100
        assert len(y) == 100
        assert len(X[0]) == 2  # 2D features
        
        # Check data types
        for sample in X:
            assert len(sample) == 2
            assert all(isinstance(x, float) for x in sample)
        
        for label in y:
            assert label in [0, 1]
    
    def test_training_workflow(self):
        """Test model training workflow."""
        # Generate small dataset for quick testing
        X, y = self.model.generate_training_data(num_samples=100)
        
        # Train model
        results = self.model.train(X, y)
        
        # Check training results
        assert isinstance(results, dict)
        assert 'epoch' in results
        assert 'loss' in results
        assert 'accuracy' in results
        
        # Check model state after training
        assert self.model.weights is not None
        assert self.model.bias is not None
        assert len(self.model.weights) == 2
        assert len(self.model.training_history) == self.model.epochs
        
        # Check training history structure
        for history_item in self.model.training_history:
            assert 'epoch' in history_item
            assert 'loss' in history_item
            assert 'accuracy' in history_item
    
    def test_prediction(self):
        """Test model prediction."""
        # Train a simple model first
        X, y = self.model.generate_training_data(num_samples=50)
        self.model.train(X, y)
        
        # Test prediction on new data
        X_test, _ = self.model.generate_training_data(num_samples=10)
        predictions = self.model.predict(X_test)
        
        assert len(predictions) == 10
        for pred in predictions:
            assert 0 <= pred <= 1  # Sigmoid output range
    
    def test_prediction_without_training(self):
        """Test that prediction fails without training."""
        X_test = [[1.0, 2.0], [3.0, 4.0]]
        
        with pytest.raises(ValueError, match="Model must be trained"):
            self.model.predict(X_test)
    
    def test_evaluation(self):
        """Test model evaluation."""
        # Train model
        X_train, y_train = self.model.generate_training_data(num_samples=100)
        self.model.train(X_train, y_train)
        
        # Evaluate on test data
        X_test, y_test = self.model.generate_training_data(num_samples=50)
        eval_results = self.model.evaluate(X_test, y_test)
        
        assert isinstance(eval_results, dict)
        assert 'accuracy' in eval_results
        assert 'loss' in eval_results
        assert 0 <= eval_results['accuracy'] <= 1
        assert eval_results['loss'] >= 0
    
    @pytest.mark.slow
    def test_long_training(self):
        """Test longer training session."""
        long_model = SimpleMLModel(learning_rate=0.01, epochs=500)
        X, y = long_model.generate_training_data(num_samples=1000)
        
        start_time = time.time()
        results = long_model.train(X, y)
        end_time = time.time()
        
        training_time = end_time - start_time
        assert training_time > 1  # Should take some time
        
        # Check final accuracy is reasonable
        assert results['accuracy'] > 0.4  # Should learn something


class TestDataAugmentation:
    """Test cases for DataAugmentation class."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.augmenter = DataAugmentation()
    
    def test_add_noise(self):
        """Test noise addition."""
        original_data = [[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]]
        noisy_data = self.augmenter.add_noise(original_data, noise_level=0.1)
        
        assert len(noisy_data) == len(original_data)
        assert len(noisy_data[0]) == len(original_data[0])
        
        # Data should be different (with high probability)
        assert noisy_data != original_data
    
    def test_bootstrap_sample(self):
        """Test bootstrap sampling."""
        X = [[i, i+1] for i in range(10)]
        y = [i % 2 for i in range(10)]
        
        X_bootstrap, y_bootstrap = self.augmenter.bootstrap_sample(X, y, num_samples=15)
        
        assert len(X_bootstrap) == 15
        assert len(y_bootstrap) == 15
        
        # All samples should be from original data
        for sample in X_bootstrap:
            assert sample in X
    
    def test_bootstrap_default_size(self):
        """Test bootstrap sampling with default size."""
        X = [[i, i+1] for i in range(5)]
        y = [i % 2 for i in range(5)]
        
        X_bootstrap, y_bootstrap = self.augmenter.bootstrap_sample(X, y)
        
        assert len(X_bootstrap) == len(X)
        assert len(y_bootstrap) == len(y)


class TestMLPipeline:
    """Test the complete ML pipeline."""
    
    def test_run_ml_pipeline(self):
        """Test the complete ML pipeline."""
        results = run_ml_pipeline()
        
        assert isinstance(results, dict)
        assert 'training_results' in results
        assert 'test_results' in results
        assert 'model_weights' in results
        assert 'training_history' in results
        
        # Check training results structure
        training_results = results['training_results']
        assert 'epoch' in training_results
        assert 'loss' in training_results
        assert 'accuracy' in training_results
        
        # Check test results structure
        test_results = results['test_results']
        assert 'accuracy' in test_results
        assert 'loss' in test_results
        
        # Check model weights
        assert isinstance(results['model_weights'], list)
        assert len(results['model_weights']) == 2  # 2D features
        
        # Check training history
        assert isinstance(results['training_history'], list)
        assert len(results['training_history']) <= 5  # Last 5 epochs
    
    @pytest.mark.slow
    def test_multiple_pipeline_runs(self):
        """Test running the pipeline multiple times."""
        results_list = []
        
        for i in range(3):
            print(f"Running pipeline iteration {i+1}/3...")
            results = run_ml_pipeline()
            results_list.append(results)
        
        assert len(results_list) == 3
        
        # Each run should produce valid results
        for results in results_list:
            assert 'training_results' in results
            assert 'test_results' in results
            assert results['test_results']['accuracy'] >= 0


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "-s"])