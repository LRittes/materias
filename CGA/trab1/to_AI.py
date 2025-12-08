import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import confusion_matrix, classification_report
from collections import Counter
import random

from KNN import KNN
from utils import *

# Função para encontrar o voto majoritário com desempate aleatório 
def find_majority_vote(votes):
    """
    Encontra o voto majoritário em uma lista de votos.
    Em caso de empate, escolhe aleatoriamente entre os mais votados.
    """
    vote_counts = Counter(votes)
    max_count = vote_counts.most_common(1)[0][1]
    most_voted = [vote for vote, count in vote_counts.items() if count == max_count]
    
    if len(most_voted) == 1:
        return most_voted[0]
    else:
        # Empate: escolha aleatoriamente entre os mais votados 
        return random.choice(most_voted)

# --- Carregamento e pré-processamento de dados (como no original) ---
# O PDF exige 3 bases de dados[cite: 7]. 
# O código está configurado para 'CarSituation'.
# Para cumprir o requisito, a lógica principal deve ser colocada em um 
# loop que itere sobre 'dfs' e aplique o pré-processamento correto para cada um.

dfs = {
    'Obesity': {'path': 'dataset/ObesityDataSet_raw_and_data_sinthetic.csv', 'sep': ','},
    'StudentPerformance': {'path': 'dataset/student+performance/student/student-mat.csv', 'sep': ';'},
    'CarSituation': {'path': 'dataset/car+evaluation/car.data', 'sep': ','}
}

# Focando em 'CarSituation' para implementar a lógica
dfName = 'CarSituation'
df = pd.read_csv(dfs[dfName]['path'], sep=dfs[dfName]['sep'])

le_buying = LabelEncoder()
df['buying'] = le_buying.fit_transform(df['buying'])
le_maint = LabelEncoder()
df['maint'] = le_maint.fit_transform(df['maint'])
le_doors = LabelEncoder()
df['doors'] = le_doors.fit_transform(df['doors'])
le_lug_boot = LabelEncoder()
df['lug_boot'] = le_lug_boot.fit_transform(df['lug_boot'])
le_persons = LabelEncoder()
df['persons'] = le_persons.fit_transform(df['persons'])
le_safety = LabelEncoder()
df['safety'] = le_safety.fit_transform(df['safety'])
le_situation = LabelEncoder()
df['situation'] = le_situation.fit_transform(df['situation'])

column_class = 'situation'
target_column = 'situation'

splits = [(0.7, 0.2, 0.1), (0.6, 0.3, 0.1), (0.8, 0.1, 0.1)]
dfDirName = 'CarSituation'

# --- Lógica do Projeto 3 ---

# Define o conjunto de Ks para o classificador combinado 
# Usando d=5 classificadores (um número ímpar) [cite: 5]
ENSEMBLE_KS = [1, 3, 5, 7, 9] 

for train_per, test_per, val_per in splits:
    print(f"\n{'='*50}")
    print(f"Avaliando Split: Train={train_per}, Test={test_per}, Val={val_per}")
    print(f"{'='*50}")
    
    train_df, test_df, val_df = split_data(df, dfDirName, column_target=column_class, train_per=train_per, test_per=test_per)
    
    # O PDF não usa validação, e sim combinação.
    # Vamos juntar o treino e a validação para treinar os modelos.
    train_df = pd.concat([train_df, val_df])
    
    X_train = train_df.drop(target_column, axis=1).values
    y_train = train_df[target_column].values
    X_test = test_df.drop(target_column, axis=1).values
    y_test = test_df[target_column].values

    individual_predictions = {}
    
    # 1. Treinar e avaliar cada classificador KNN individualmente 
    print("\n--- Performance dos Classificadores Individuais ---")
    for k in ENSEMBLE_KS:
        knn_individual = KNN(k=k)
        knn_individual.fit(X_train, y_train)
        
        # Gera previsões no conjunto de teste
        y_pred_individual = knn_individual.predict(X_test)
        individual_predictions[k] = y_pred_individual
        
        # Calcula e exibe métricas para o KNN individual
        print(f"\nMetrics for K={k}")
        report_individual = classification_report(y_test, y_pred_individual, output_dict=True, zero_division=0)
        print(f"  Accuracy: {report_individual['accuracy']:.4f}")
        print(f"  Macro F1: {report_individual['macro avg']['f1-score']:.4f}")
        # print(classification_report(y_test, y_pred_individual, zero_division=0)) # Descomente para relatório completo

    # 2. Criar o "novo classificador" combinado (g(x)) por votação [cite: 3, 4]
    
    # Agrupa as previsões: cada linha é uma amostra, cada coluna é um classificador
    # Ex: [[k1_pred1, k3_pred1, k5_pred1], [k1_pred2, k3_pred2, k5_pred2], ...]
    votes_array = np.array(list(individual_predictions.values())).T
    
    # Aplica a regra de votação majoritária (com desempate) para cada amostra
    combined_predictions = [find_majority_vote(sample_votes) for sample_votes in votes_array]

    # 3. Avaliar a performance do classificador combinado 
    print("\n--- Performance do Classificador Combinado (Votação) ---")
    print(f"Combinando Ks: {ENSEMBLE_KS}")
    
    report_combined = classification_report(y_test, combined_predictions, output_dict=True, zero_division=0)
    print(f"  Accuracy: {report_combined['accuracy']:.4f}")
    print(f"  Macro F1: {report_combined['macro avg']['f1-score']:.4f}")
    # print(classification_report(y_test, combined_predictions, zero_division=0)) # Descomente para relatório completo