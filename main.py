import os
from data.generate_data import generate_transactions
from src.analysis import MarketBasketAnalyzer

def main():
    data_file = 'data/transactions.csv'
    
    # 1. Check if data exists, if not generate it
    if not os.path.exists(data_file):
        print("Data file not found. Generating synthetic data...")
        generate_transactions(num_transactions=500, output_file=data_file)
    
    # 2. Initialize Analyzer
    analyzer = MarketBasketAnalyzer(data_file)
    if not analyzer.load_and_preprocess_data():
        return

    # 3. Run Apriori
    print("\n--- Running Apriori ---")
    apriori_itemsets, apriori_time = analyzer.run_algorithm('apriori', min_support=0.05)
    print(f"Apriori Execution Time: {apriori_time:.4f} seconds")
    print(f"Found {len(apriori_itemsets)} frequent itemsets.")
    
    # 4. Run FP Growth
    print("\n--- Running FP Growth ---")
    fpgrowth_itemsets, fpgrowth_time = analyzer.run_algorithm('fpgrowth', min_support=0.05)
    print(f"FP Growth Execution Time: {fpgrowth_time:.4f} seconds")
    print(f"Found {len(fpgrowth_itemsets)} frequent itemsets.")

    # 5. Compare Rules (using Apriori results as they should be identical itemsets)
    print("\n--- Generating Association Rules (from Apriori results) ---")
    rules = analyzer.get_association_rules(apriori_itemsets, metric="lift", min_threshold=1.2)
    
    if rules is not None and not rules.empty:
        print("\nTop 5 Rules by Lift:")
        print(rules.sort_values(by='lift', ascending=False).head(5)[['antecedents', 'consequents', 'support', 'confidence', 'lift']])
        
        # Save rules to CSV
        rules.to_csv('data/rules.csv', index=False)
        print("\nAll rules saved to data/rules.csv")
    else:
        print("No rules found with the specified threshold.")

if __name__ == "__main__":
    main()
