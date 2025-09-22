#!/usr/bin/env python3
"""
Main entry point for running computational demonstrations.
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def main():
    """Main function to demonstrate all computational tasks."""
    print("=" * 60)
    print("Pro Actions Testing Ground - Computational Demo")
    print("=" * 60)
    
    try:
        from pro_actions.data_processor import run_intensive_computations
        from pro_actions.ml_utils import run_ml_pipeline
        from pro_actions.network_utils import run_network_operations
        
        print("\n🔥 Starting intensive computational demonstrations...")
        print("This will take several minutes to complete.\n")
        
        # Data processing
        print("📊 Phase 1: Data Processing & Statistical Analysis")
        print("-" * 50)
        data_results = run_intensive_computations()
        print("✅ Data processing completed!\n")
        
        # Machine learning
        print("🤖 Phase 2: Machine Learning Pipeline")
        print("-" * 50)
        ml_results = run_ml_pipeline()
        print("✅ ML pipeline completed!\n")
        
        # Network operations
        print("🌐 Phase 3: Network Operations Simulation")
        print("-" * 50)
        network_results = run_network_operations()
        print("✅ Network operations completed!\n")
        
        print("=" * 60)
        print("🎉 All computational demonstrations completed successfully!")
        print("=" * 60)
        
        # Summary
        print("\n📋 Summary:")
        print(f"• Data processing: {data_results.get('data_shape', 'N/A')} records processed")
        print(f"• ML training: {ml_results.get('training_results', {}).get('accuracy', 'N/A')} final accuracy")
        print(f"• Network ops: {network_results.get('total_operations', 'N/A')} operations completed")
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Some dependencies may not be installed.")
        print("Try: pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error during execution: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()