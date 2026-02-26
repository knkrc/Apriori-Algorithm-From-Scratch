import itertools
import pandas as pd

def get_frequent_1_items(dataset, min_support):
    total_transitations = len(dataset)
    item_counts = {}
    
    # count one by one
    for transaction in dataset:
        
        for item in transaction:
            if item not in item_counts:
                item_counts[item] = 1
            else:
                item_counts[item] += 1
    
    # (min_support) rule
    frequent_1_itemsets = {}
    for item, count in item_counts.items():
        support = count / total_transitations
        
        # if item passes the threshold add to the list
        if support >= min_support:
            frequent_1_itemsets[frozenset([item])] = support
            
    return frequent_1_itemsets
   

def get_frequent_k_itemsets(previous_L, dataset, min_support, k):
    total_transactions = len(dataset)
    item_counts = {}
    
    # new candidates
    previous_items = list(previous_L.keys())
    candidates = set() # using a set to prevent combination repetation
    
    # combining objects
    for i in range(len(previous_items)):
        for j in range(i + 1, len(previous_items)):
            union_set = previous_items[i].union(previous_items[j])
            
            # only sets that reach the target (k) length
            if len(union_set) == k:
                candidates.add(union_set)
                
    # looking at frequency
    for transaction in dataset:
        transaction_set = set(transaction)
        for candidate in candidates:
            if candidate.issubset(transaction_set):
                if candidate not in item_counts:
                    item_counts[candidate] = 1
                else:
                    item_counts[candidate] += 1
                    
    # using (min_support) to elimination
    current_L = {}
    for itemset, count in item_counts.items():
        support = count / total_transactions
        if support >= min_support:
            current_L[itemset] = support
            
    return current_L
 

def apriori_algorithm(dataset, min_support):
    # main repository
    all_frequent_itemsets = {}
    
    # go back to find single products
    current_L = get_frequent_1_items(dataset, min_support)
    all_frequent_itemsets.update(current_L)
    
    k = 2
    
    # loop
    while True:
        current_L = get_frequent_k_itemsets(current_L, dataset, min_support, k)
        
        # if (current_L) return null
        if not current_L:
            break
        
        # adding new groups to main repository
        all_frequent_itemsets.update(current_L)
        
        # increase the value of "k" by 1 at each step
        k += 1
        
    return all_frequent_itemsets
  
    
def generate_rules(frequent_itemsets, min_confidence):
    rules = []
    for itemset, support in frequent_itemsets.items():    
        if len(itemset) > 1:
            item_list = list(itemset)
        
            # finding antecedent
            for i in range(1, len(item_list)):
                for antecedent in itertools.combinations(item_list, i):
                    antecedent = frozenset(antecedent)
                    consequent = itemset - antecedent
                
                    # confidence = support(A U B) / Support(A)
                    # (A U B) = itemset
                    support_A = frequent_itemsets[antecedent]
                    support_B = frequent_itemsets[consequent]
                    support_A_union_B = support
                
                    confidence = support_A_union_B / support_A
                
                    if confidence >= min_confidence:
                        # lift = confidence(A -> B) / support(B)
                        lift = confidence / support_B
                    
                        rules.append({
                            "Antecedent (A)": list(antecedent),
                            "Consequent (B)": list(consequent),
                            "Support": round(support_A_union_B, 3),
                            "Confidence": round(confidence, 3),
                            "Lift": round(lift, 3)})
                    
    return rules


if __name__ == "__main__":
    print("Loading Dataset...")
    
    try:
        dataset = []
        with open("data.csv", "r", encoding= "utf-8") as file:
            for line in file:
                row = [item.strip() for item in line.strip().split(",") if item.strip()]
                if row:
                    dataset.append(row)
                    
        MIN_SUPPORT = 0.4
        MIN_CONFIDENCE = 0.7
        
        print("Apriori Algorithm is being run...")
        frequent_itemsets = apriori_algorithm(dataset, min_support= MIN_SUPPORT)
        rules = generate_rules(frequent_itemsets, min_confidence= MIN_CONFIDENCE)
        
        df_rules = pd.DataFrame(rules)
        print("\n--- Association Rule Mining ---")
        
        if not df_rules.empty:
            print(df_rules.sort_values(by= "Lift", ascending= False).to_string(index= False))
        else:
            print("No rule was found that fit these support and confidence levels")
            
    except FileNotFoundError:
        print("ERROR: 'data.csv' file not found. Please make sure they are in the same folder")
                
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        