import pandas as pd
from mlxtend.frequent_patterns import apriori, fpgrowth, association_rules
from mlxtend.preprocessing import TransactionEncoder
import time

class MarketBasketAnalyzer:
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None
        self.te_ary = None
        self.df_encoded = None

    def load_and_preprocess_data(self):
        """
        Loads data from CSV and performs one-hot encoding.
        Assumes 'Items' column contains comma-separated item strings.
        """
        print(f"Loading data from {self.file_path}...")
        try:
            self.df = pd.read_csv(self.file_path)
            
            # Convert comma-separated string to list of items
            transactions = self.df['Items'].apply(lambda x: x.split(',')).tolist()
            
            # One-hot encode
            te = TransactionEncoder()
            self.te_ary = te.fit(transactions).transform(transactions)
            self.df_encoded = pd.DataFrame(self.te_ary, columns=te.columns_)
            print("Data loaded and encoded successfully.")
            return True
        except Exception as e:
            print(f"Error loading data: {e}")
            return False

    def run_algorithm(self, algorithm='apriori', min_support=0.05):
        """
        Runs the specified algorithm (apriori or fpgrowth).
        """
        if self.df_encoded is None:
            print("Data not loaded. Call load_and_preprocess_data() first.")
            return None, 0

        start_time = time.time()
        if algorithm == 'apriori':
            frequent_itemsets = apriori(self.df_encoded, min_support=min_support, use_colnames=True)
        elif algorithm == 'fpgrowth':
            frequent_itemsets = fpgrowth(self.df_encoded, min_support=min_support, use_colnames=True)
        else:
            print(f"Unknown algorithm: {algorithm}")
            return None, 0
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        return frequent_itemsets, execution_time

    def get_association_rules(self, frequent_itemsets, metric="lift", min_threshold=1.0):
        """
        Generates association rules from frequent itemsets.
        """
        if frequent_itemsets is None or frequent_itemsets.empty:
            print("No frequent itemsets found.")
            return None
            
        rules = association_rules(frequent_itemsets, metric=metric, min_threshold=min_threshold)
        return rules
