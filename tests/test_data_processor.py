"""
Test data processor module.
"""
import pytest
import time
import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from pro_actions.data_processor import DataProcessor


class TestDataProcessor:
    """Test cases for DataProcessor class."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.processor = DataProcessor(data_size=1000)  # Smaller for tests
    
    def test_initialization(self):
        """Test DataProcessor initialization."""
        assert self.processor.data_size == 1000
        assert self.processor.processed_data is None
    
    def test_generate_synthetic_data(self):
        """Test synthetic data generation."""
        data = self.processor.generate_synthetic_data()
        
        assert data is not None
        assert len(data) == 1000
        assert 'id' in data.columns
        assert 'value' in data.columns
        assert 'category' in data.columns
        assert 'timestamp' in data.columns
        assert 'score' in data.columns
        
        # Check data types and ranges
        assert data['category'].isin(['A', 'B', 'C', 'D']).all()
        assert (data['score'] >= 0).all() and (data['score'] <= 100).all()
    
    def test_complex_statistical_analysis(self):
        """Test statistical analysis functionality."""
        # This test takes time due to the sleep calls in the method
        data = self.processor.generate_synthetic_data()
        results = self.processor.complex_statistical_analysis(data)
        
        assert isinstance(results, dict)
        assert len(results) > 0
        
        for category in ['A', 'B', 'C', 'D']:
            if category in results:
                category_stats = results[category]
                assert 'mean' in category_stats
                assert 'std' in category_stats
                assert 'median' in category_stats
                assert 'percentiles' in category_stats
                assert 'correlation_with_score' in category_stats
                
                # Check percentiles structure
                percentiles = category_stats['percentiles']
                assert '25th' in percentiles
                assert '75th' in percentiles
                assert '90th' in percentiles
                assert '95th' in percentiles
    
    def test_matrix_operations(self):
        """Test matrix operations."""
        result = self.processor.matrix_operations(size=100)  # Smaller for tests
        
        assert result is not None
        assert result.shape == (100, 100)
        assert result.dtype in ['float64', 'float32']
    
    def test_monte_carlo_simulation(self):
        """Test Monte Carlo simulation."""
        pi_estimate = self.processor.monte_carlo_simulation(num_simulations=5000)
        
        assert isinstance(pi_estimate, float)
        # Pi should be roughly 3.14159, allow some variance for small sample size
        assert 2.5 < pi_estimate < 4.0
    
    def test_fibonacci_calculation(self):
        """Test Fibonacci calculation."""
        result = self.processor.fibonacci_calculation(n=10)  # Small n for tests
        
        assert isinstance(result, int)
        assert result == 55  # 10th Fibonacci number
    
    def test_fibonacci_edge_cases(self):
        """Test Fibonacci edge cases."""
        assert self.processor.fibonacci_calculation(0) == 0
        assert self.processor.fibonacci_calculation(1) == 1
        assert self.processor.fibonacci_calculation(2) == 1
    
    def test_process_all(self):
        """Test the complete processing pipeline."""
        # This is the most time-consuming test
        results = self.processor.process_all()
        
        assert isinstance(results, dict)
        assert 'data_shape' in results
        assert 'statistics' in results
        assert 'matrix_determinant' in results
        assert 'pi_estimate' in results
        assert 'fibonacci_result' in results
        
        # Verify data shape
        assert results['data_shape'] == (1000, 5)
        
        # Verify statistics structure
        assert isinstance(results['statistics'], dict)
        
        # Verify numerical results are reasonable
        assert isinstance(results['matrix_determinant'], float)
        assert 2.5 < results['pi_estimate'] < 4.0
        assert isinstance(results['fibonacci_result'], int)
    
    def test_large_data_processing(self):
        """Test processing with larger dataset."""
        large_processor = DataProcessor(data_size=5000)
        data = large_processor.generate_synthetic_data()
        stats = large_processor.complex_statistical_analysis(data)
        
        assert len(data) == 5000
        assert isinstance(stats, dict)
    
    @pytest.mark.slow
    def test_performance_benchmark(self):
        """Benchmark test for performance monitoring."""
        start_time = time.time()
        
        # Run a smaller version of the full pipeline
        processor = DataProcessor(data_size=2000)
        processor.generate_synthetic_data()
        processor.matrix_operations(200)
        processor.monte_carlo_simulation(10000)
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Should complete within reasonable time (adjust as needed)
        assert execution_time < 60  # 60 seconds max
        print(f"Performance test completed in {execution_time:.2f} seconds")


class TestDataProcessorIntegration:
    """Integration tests for DataProcessor."""
    
    def test_end_to_end_workflow(self):
        """Test complete end-to-end workflow."""
        processor = DataProcessor(data_size=500)
        
        # Step 1: Generate data
        data = processor.generate_synthetic_data()
        assert data is not None
        
        # Step 2: Analyze data
        stats = processor.complex_statistical_analysis(data)
        assert stats is not None
        
        # Step 3: Matrix operations
        matrix_result = processor.matrix_operations(50)
        assert matrix_result is not None
        
        # Step 4: Monte Carlo
        pi_estimate = processor.monte_carlo_simulation(1000)
        assert pi_estimate is not None
        
        # Step 5: Fibonacci
        fib_result = processor.fibonacci_calculation(15)
        assert fib_result is not None
    
    def test_multiple_processors(self):
        """Test multiple processor instances."""
        processors = [DataProcessor(data_size=200) for _ in range(3)]
        
        results = []
        for i, processor in enumerate(processors):
            print(f"Running processor {i+1}/3...")
            data = processor.generate_synthetic_data()
            stats = processor.complex_statistical_analysis(data)
            results.append((data, stats))
        
        assert len(results) == 3
        for data, stats in results:
            assert data is not None
            assert stats is not None


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "-s"])