import pandas as pd
import random
import os

def generate_transactions(num_transactions=100, output_file='data/transactions.csv'):
    """
    Generates a synthetic dataset of transactions.
    """
    items = ['Milk', 'Bread', 'Butter', 'Eggs', 'Cheese', 'Yogurt', 'Apples', 'Bananas', 'Coffee', 'Tea', 'Sugar', 'Cereal']
    
    transactions = []
    for i in range(num_transactions):
        # Randomly select 2 to 5 items for each transaction
        num_items = random.randint(2, 5)
        basket = random.sample(items, num_items)
        
        # Inject patterns to ensure rules are found
        # Pattern 1: Milk -> Bread (High probability)
        if 'Milk' in basket and 'Bread' not in basket:
            if random.random() < 0.7: # 70% chance
                basket.append('Bread')
        elif 'Bread' in basket and 'Milk' not in basket:
             if random.random() < 0.7:
                basket.append('Milk')
                
        # Pattern 2: Coffee -> Sugar
        if 'Coffee' in basket and 'Sugar' not in basket:
            if random.random() < 0.8:
                basket.append('Sugar')
        
        transactions.append(basket)
        
    # Convert to DataFrame for easier viewing/saving (optional, but CSV is standard)
    # We'll save as a simple CSV where each row is a transaction string or just comma separated
    
    # For mlxtend, a list of lists is best, but to save to file we can use a simple format
    # Let's save as a CSV with one column 'Items' where items are comma-separated
    
    df = pd.DataFrame({'TransactionID': range(1, num_transactions + 1),
                       'Items': [','.join(t) for t in transactions]})
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    df.to_csv(output_file, index=False)
    print(f"Generated {num_transactions} transactions and saved to {output_file}")

if __name__ == "__main__":
    generate_transactions()
