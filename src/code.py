import pandas as pd
import numpy as np

def process_data():
    """
    A dummy function that creates a dataframe and performs some np operations.
    """
    data = {
        'A': np.random.rand(5),
        'B': np.random.randint(0, 100, 5)
    }
    df = pd.DataFrame(data)
    print("Dummy DataFrame created:")
    print(df)
    
    mean_a = np.mean(df['A'])
    print(f"\nMean of column A: {mean_a}")
    
    return True

if __name__ == "__main__":
    process_data()
