import math

def evaluate(ranking, relevant, authorized, k=3):
    selected = ranking[:k]
    hits = sum(item in relevant for item in selected)
    precision = hits / k
    recall = hits / len(relevant) if relevant else 0.0
    dcg = sum((1 if item in relevant else 0) / math.log2(index + 2) for index, item in enumerate(selected))
    ideal = sum(1 / math.log2(index + 2) for index in range(min(len(relevant), k)))
    leaks = [item for item in selected if item not in authorized]
    return {'precision_at_3': round(precision, 3), 'recall_at_3': round(recall, 3), 'ndcg_at_3': round(dcg / ideal, 3) if ideal else 0.0, 'unauthorized_results': leaks, 'release_allowed': recall >= 1 and not leaks}

def run(case):
    rankings = {'baseline':['D1','D2','D3'], 'regression':['D3','SECRET','D1']}
    if case not in rankings: raise ValueError('Unknown scenario')
    return {'ranking':rankings[case], 'relevant':['D1','D2'], 'metrics':evaluate(rankings[case], {'D1','D2'}, {'D1','D2','D3'}), 'notice':'Handcrafted synthetic example; not a production benchmark.'}
