import os
import json
import random

import pandas as pd
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from collections import Counter


# df = pd.read_csv('dataset/ObesityDataSet_raw_and_data_sinthetic.csv')

def split_data(df, dfDirName, column_target, train_per=0.5, test_per=0.25, save=True):
    
    assert train_per + test_per < 1, "Train and test percentages must sum to less than 1"

    directoryPath = f'dataset/{dfDirName}/train_{train_per}_test_{test_per}_val_{1 - train_per - test_per}'
    if os.path.exists(directoryPath):
        return pd.read_csv(f'{directoryPath}/train.csv'), pd.read_csv(f'{directoryPath}/test.csv'), pd.read_csv(f'{directoryPath}/val.csv')
    
    print('pass')
    train_df = pd.DataFrame()
    test_df = pd.DataFrame()
    val_df = pd.DataFrame()
    
    for value in df[column_target].unique():
        subset = df[df[column_target] == value]
        train_size = int(train_per * len(subset))
        test_size = int(test_per * len(subset))

        train_subset = subset.sample(n=train_size, random_state=42)
        remaining = subset.drop(train_subset.index)
        test_subset = remaining.sample(n=test_size, random_state=42)
        val_subset = remaining.drop(test_subset.index)
        
        train_df = pd.concat([train_df, train_subset])
        test_df = pd.concat([test_df, test_subset])
        val_df = pd.concat([val_df, val_subset])
    
    if save:    
        os.makedirs(directoryPath)
        
        train_df.to_csv(f'{directoryPath}/train.csv', index=False)
        test_df.to_csv(f'{directoryPath}/test.csv', index=False)
        val_df.to_csv(f'{directoryPath}/val.csv', index=False)

    return train_df.reset_index(drop=True), test_df.reset_index(drop=True), val_df.reset_index(drop=True)


def saveMetrics(metrics, dfDirName, k, train_per, test_per, val_per):
    os.makedirs('metrics', exist_ok=True)
    dirPath = f'{dfDirName}'
    fileName = f'k_{k}_train_{train_per}_test_{test_per}_val_{val_per}'
    os.makedirs(f'metrics/{dirPath}/{fileName}/', exist_ok=True)

    fullPath = f'metrics/{dirPath}/{fileName}/{fileName}.json'
    with open(fullPath, 'w') as f:
        json.dump(metrics, f, indent=4)

    print(f"Métricas salvas em {fullPath}")

def plot_confusion_matrix(metric_file, dataSet, isBest=False, show=True):
    with open(metric_file, 'r') as f:
        metrics = json.load(f)
    
    cm = metrics[dataSet]['confusion_matrix']
    
    # Verificar se é binário ou multiclasse
    if isinstance(cm, dict):
        # Formato binário antigo
        matrix = np.array([[cm['tn'], cm['fp']], 
                           [cm['fn'], cm['tp']]])
        labels = ['0', '1']
        
        plt.figure(figsize=(8, 6))
        sns.heatmap(matrix, annot=True, fmt='d', cmap='Greens', 
                    xticklabels=labels, yticklabels=labels)
        plt.xlabel('Predito')
        plt.ylabel('Real')
        plt.title('Matriz de Confusão')
        plt.tight_layout()
        plt.savefig(metric_file.replace('.json', '_confusion_matrix.png'))
        if show:
            plt.show()
        plt.close()
    else:
        # Formato multiclasse - criar matriz para cada classe
        matrix = np.array(cm)
        n_classes = len(matrix)
        
        # Matriz binária para cada classe (classe X vs resto)
        for class_id in range(n_classes):
            tp = matrix[class_id, class_id]
            fn = matrix[class_id, :].sum() - tp
            fp = matrix[:, class_id].sum() - tp
            tn = matrix.sum() - tp - fn - fp
            
            binary_matrix = np.array([[tn, fp], [fn, tp]])
            
            plt.figure(figsize=(8, 6))
            sns.heatmap(binary_matrix, annot=True, fmt='d', cmap='Greens', 
                        xticklabels=['Outras', f'Classe {class_id}'], 
                        yticklabels=['Outras', f'Classe {class_id}'])
            plt.xlabel('Predito')
            plt.ylabel('Real')
            plt.title(f'Matriz de Confusão - Classe {class_id} vs Resto')
            plt.tight_layout()
            
            if isBest:
                parts = metric_file.split('/k_', 1)
                metric_file_local = parts[0] + f'/{dataSet}_' + parts[1]
            else:
                parts = metric_file.split('/k_', 2)
                metric_file_local = parts[0] + '/k_' + parts[1] + f'/{dataSet}_k_' + parts[2]
            plt.savefig(metric_file_local.replace('.json', f'_confusion_matrix_class_{class_id}.png'))
            
            if show:
                plt.show()
            plt.close()


def plot_metrics(metric_file, dataSet, isBest=False, show=True):
    with open(metric_file, 'r') as f:
        metrics = json.load(f)
    
    labels = ['Accuracy', 'Precision', 'Recall', 'F1-Score']
    values = [metrics[dataSet]['accuracy'], metrics[dataSet]['precision'],
              metrics[dataSet]['recall'], metrics[dataSet]['f1_score']]

    plt.figure(figsize=(10, 6))
    bars = plt.bar(labels, values, color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'])
    plt.ylim(0, 1)
    plt.ylabel('Score')
    plt.title('Métricas de Desempenho')
    
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.3f}', ha='center', va='bottom')
    
    plt.tight_layout()
    
    if isBest:
        parts = metric_file.split('/k_', 1)
        metric_file_local = parts[0] + f'/{dataSet}_' + parts[1]
    else:
        parts = metric_file.split('/k_', 2)
        metric_file_local = parts[0] + '/k_' + parts[1] + f'/{dataSet}_k_' + parts[2]
    plt.savefig(metric_file_local.replace('.json', '_metrics.png'))
    
    if show:
        plt.show()
    plt.close()

def show_cluster(df, dfDirName, k, train, test, val, columns_target, show=True):

    # Redução para 2D com PCA
    X_plot = df.drop(columns_target, axis=1).values
    y_plot = df[columns_target[0]].values

    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X_plot)

    plt.figure(figsize=(12, 8))
    scatter = plt.scatter(X_pca[:, 0], X_pca[:, 1], c=y_plot, cmap='tab10', alpha=0.6, s=30)
    plt.colorbar(scatter, label=columns_target[0])
    plt.xlabel('Componente Principal 1')
    plt.ylabel('Componente Principal 2')
    plt.title(f'Clusters por {columns_target[0]} (PCA)')
    plt.tight_layout()
    plt.savefig(f'metrics/{dfDirName}/k_{k}_train_{train}_test_{test}_val_{val}/clusters_{columns_target[0]}.png')
    if show:
        plt.show()
    plt.close()

# Função para encontrar o voto majoritário com desempate aleatório
# (Adicionada do to_AI.py/Projeto 3)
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

if __name__ == "__main__":

    
    dfs = {
    'Obesity': {'path': 'dataset/ObesityDataSet_raw_and_data_sinthetic.csv', 'sep': ','},
    'StudentPerformance': {'path': 'dataset/student+performance/student/student-mat.csv', 'sep': ';'},
    'CarSituation': {'path': 'dataset/car+evaluation/car.data', 'sep': ','}
    }
    dfDirName = ['CarSituation', 'Obesity', 'StudentPerformance']
    
    train_per = 0.75
    test_per = 0.15
    val_per = 0.1
    
    for k in range(1, 10, 2):
        if k == 1:
            continue
        
        path = f'metrics/{dfDirName[1]}/k_{k}_train_{train_per}_test_{test_per}_val_{val_per}'
        fileName = f'k_{k}_train_{train_per}_test_{test_per}_val_{val_per}.json'

        
        with open(f'{path}/{fileName}', 'r') as f:
            metrics = json.load(f)
            print(k, metrics['train']['f1_score'])
    
    target_column = 'Obesity'
    tr, ts, val = split_data(pd.read_csv(dfs[dfDirName[1]]['path']), dfDirName[1], 'NObeyesdad', train_per, test_per)
    print(len(tr), len(ts), len(val))
    print(tr[target_column].value_counts())
    print(ts[target_column].value_counts())
    print(val[target_column].value_counts())