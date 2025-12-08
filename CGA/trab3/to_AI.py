import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import confusion_matrix, classification_report
import json
import os

from KNN import KNN
from utils import *




dfs = {
    'Obesity': {'path': 'dataset/ObesityDataSet_raw_and_data_sinthetic.csv', 'sep': ','},
    'StudentPerformance': {'path': 'dataset/student+performance/student/student-mat.csv', 'sep': ';'},
    'CarSituation': {'path': 'dataset/car+evaluation/car.data', 'sep': ','}
}

for dfDirName in dfs.keys():
    df = pd.read_csv(dfs[dfDirName]['path'], sep=dfs[dfDirName]['sep'])
    
    # --- Bloco de Pré-processamento (Idêntico ao main.py original) ---
    if dfDirName == 'Obesity':
        df['Gender'] = df['Gender'].apply(lambda x: 1 if x == 'Male' else 0)
        df['family_history_with_overweight'] = df['family_history_with_overweight'].apply(lambda x: 1 if x == 'yes' else 0)
        df['FAVC'] = df['FAVC'].apply(lambda x: 1 if x == 'yes' else 0)
        df['SMOKE'] = df['SMOKE'].apply(lambda x: 1 if x == 'yes' else 0)
        df['SCC'] = df['SCC'].apply(lambda x: 1 if x == 'yes' else 0)
        le_caec = LabelEncoder()
        df['CAEC'] = le_caec.fit_transform(df['CAEC'])
        le_calc = LabelEncoder()
        df['CALC'] = le_calc.fit_transform(df['CALC'])
        le_mtrans = LabelEncoder()
        df['MTRANS'] = le_mtrans.fit_transform(df['MTRANS'])
        le_nobeyesdad = LabelEncoder()
        df['NObeyesdad'] = le_nobeyesdad.fit_transform(df['NObeyesdad'])
        df['Obesity'] = df['NObeyesdad'].apply(lambda x: 0 if x in [3, 0, 5, 4] else 1)
        column_class = 'NObeyesdad'
        target_column = 'Obesity'

    if dfDirName == 'StudentPerformance':
        le_school = LabelEncoder()
        df['school'] = le_school.fit_transform(df['school'])
        df['sex'] = df['sex'].apply(lambda x: 1 if x == 'M' else 0)
        df['address'] = df['address'].apply(lambda x: 1 if x == 'U' else 0)
        df['famsize'] = df['famsize'].apply(lambda x: 1 if x == 'GT3' else 0)
        df['Pstatus'] = df['Pstatus'].apply(lambda x: 1 if x == 'T' else 0)
        le_medu = LabelEncoder()
        df['Medu'] = le_medu.fit_transform(df['Medu'])
        le_fedu = LabelEncoder()
        df['Fedu'] = le_fedu.fit_transform(df['Fedu'])
        le_mjob = LabelEncoder()
        df['Mjob'] = le_mjob.fit_transform(df['Mjob'])
        le_fjob = LabelEncoder()
        df['Fjob'] = le_fjob.fit_transform(df['Fjob'])
        le_reason = LabelEncoder()
        df['reason'] = le_reason.fit_transform(df['reason'])
        le_guardian = LabelEncoder()
        df['guardian'] = le_guardian.fit_transform(df['guardian'])
        df['schoolsup'] = df['schoolsup'].apply(lambda x: 1 if x == 'yes' else 0)
        df['famsup'] = df['famsup'].apply(lambda x: 1 if x == 'yes' else 0)
        df['paid'] = df['paid'].apply(lambda x: 1 if x == 'yes' else 0)
        df['activities'] = df['activities'].apply(lambda x: 1 if x == 'yes' else 0)
        df['nursery'] = df['nursery'].apply(lambda x: 1 if x == 'yes' else 0)
        df['higher'] = df['higher'].apply(lambda x: 1 if x == 'yes' else 0)
        df['internet'] = df['internet'].apply(lambda x: 1 if x == 'yes' else 0)
        df['romantic'] = df['romantic'].apply(lambda x: 1 if x == 'yes' else 0)
        df['G1'] = df['G1'].apply(lambda x: 1 if x >= 14 else 0)
        df['G2'] = df['G2'].apply(lambda x: 1 if x >= 14 else 0)
        df['G3'] = df['G3'].apply(lambda x: 1 if x >= 14 else 0)
        column_class = 'G3'
        target_column = 'G3'

    if dfDirName == 'CarSituation':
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
    
    # --- Lógica principal do main.py (Encontrar Melhor Split) ---
    
    splits = []
    for train in range(40, 91, 5):
        for test in range(10, 91 - train, 5):
            val = 100 - train - test
            if val >= 5 and len(set([train, test, val])) == 3:
                splits.append((train/100, test/100, val/100))
                
    best_f1 = 0
    best_split = None

    for train_per, test_per, val_per in splits:
        train_df, test_df, val_df = split_data(df, dfDirName, column_target=column_class, train_per=train_per, test_per=test_per)
        
        X_train = train_df.drop(target_column, axis=1).values
        y_train = train_df[target_column].values
        X_val = val_df.drop(target_column, axis=1).values
        y_val = val_df[target_column].values
        X_test = test_df.drop(target_column, axis=1).values
        y_test = test_df[target_column].values

        # --- Lógica Original do main.py (Validação para encontrar melhor k) ---
        best_local_k = 0
        best_f1_local = 0
        
        for k in range(1, 10, 2):
            dirPath = f'metrics/{dfDirName}/k_{k}_train_{train_per}_test_{test_per}_val_{val_per}/'
            fileName = f'k_{k}_train_{train_per}_test_{test_per}_val_{val_per}.json'
            
            knn_temp = KNN(k=k)
            knn_temp.fit(X_train, y_train)
            val_predictions = knn_temp.predict(X_val) # Avalia no conjunto de VALIDAÇÃO
            val_accuracy = (val_predictions == y_val).sum() / len(y_val)
            cm_local = confusion_matrix(y_val, val_predictions)
            report_local = classification_report(y_val, val_predictions, output_dict=True, zero_division=0)
            f1_local = report_local['macro avg']['f1-score']
            
            dataSet = 'train' # 'train' no seu código original refere-se ao conjunto de validação
            metrics = {dataSet: {
                'accuracy': float(val_accuracy),
                'precision': float(report_local['macro avg']['precision']),
                'recall': float(report_local['macro avg']['recall']),
                'f1_score': float(f1_local),
                'confusion_matrix': cm_local.tolist()
            }}
            
            saveMetrics(metrics, dfDirName, k=k, train_per=train_per, test_per=test_per, val_per=val_per)
            plot_confusion_matrix(dirPath + fileName, dataSet=dataSet, show=False)
            plot_metrics(dirPath + fileName, dataSet=dataSet, show=False)
            show_cluster(df, dfDirName, k, train_per, test_per, val_per, columns_target=[target_column], show=False)

            if f1_local > best_f1_local:
                best_f1_local = f1_local
                best_local_k = k
        # --- Fim da Lógica de Validação Original ---

        # --- Log Original do main.py (Mantido) ---
        print(f"Train: {train_per:.2f}, Test: {test_per:.2f}, Val: {val_per:.2f}, k: {best_local_k}, F1: {best_f1_local:.4f}")


        # --- INÍCIO DA LÓGICA ADICIONADA (PROJETO 3 / to_AI.py) ---
        
        ENSEMBLE_KS = [1, 3, 5, 7, 9] # d=5
        results_data = []
        individual_predictions = {}
        best_individual_k_test = 0
        best_individual_f1_test = -1.0
        
        # 1. Avaliar Individuais (no conjunto de TESTE)
        for k_ens in ENSEMBLE_KS:
            knn_individual = KNN(k=k_ens)
            knn_individual.fit(X_train, y_train) # Treina no Treino
            y_pred_individual = knn_individual.predict(X_test) # Avalia no Teste
            individual_predictions[k_ens] = y_pred_individual
            
            report_individual = classification_report(y_test, y_pred_individual, output_dict=True, zero_division=0)
            acc = report_individual['accuracy']
            f1 = report_individual['macro avg']['f1-score']
            
            if f1 > best_individual_f1_test:
                best_individual_f1_test = f1
                best_individual_k_test = k_ens

        # 2. Avaliar Ensemble (no conjunto de TESTE)
        votes_list = [individual_predictions[k_ens] for k_ens in ENSEMBLE_KS]
        votes_array = np.array(votes_list).T
        combined_predictions = [find_majority_vote(sample_votes) for sample_votes in votes_array]
        
        report_combined = classification_report(y_test, combined_predictions, output_dict=True, zero_division=0)
        
        # *** INÍCIO DA MODIFICAÇÃO (SALVAR MÉTRICAS ENSEMBLE) ***
        
        cm_combined = confusion_matrix(y_test, combined_predictions)
        acc_ens = report_combined['accuracy']
        f1_ens = report_combined['macro avg']['f1-score']

        # Criar dicionário de métricas para o ensemble
        metrics_ensemble = {'ensemble_test': {
            'accuracy': float(acc_ens),
            'precision': float(report_combined['macro avg']['precision']),
            'recall': float(report_combined['macro avg']['recall']),
            'f1_score': float(f1_ens),
            'confusion_matrix': cm_combined.tolist()
        }}
        
        # Salvar métricas do ensemble (usando 'ensemble' como 'k')
        saveMetrics(metrics_ensemble, dfDirName, k='ensemble', train_per=train_per, test_per=test_per, val_per=val_per)
        
        # Definir caminhos para salvar os plots do ensemble
        ens_dirPath = f'metrics/{dfDirName}/k_ensemble_train_{train_per}_test_{test_per}_val_{val_per}/'
        ens_fileName = f'k_ensemble_train_{train_per}_test_{test_per}_val_{val_per}.json'
        
        # Gerar plots para o ensemble
        plot_confusion_matrix(ens_dirPath + ens_fileName, dataSet='ensemble_test', show=False)
        plot_metrics(ens_dirPath + ens_fileName, dataSet='ensemble_test', show=False)


        if best_f1_local >= best_f1:
            # Avaliar no test (O 'best_k' encontrado na VALIDAÇÃO)
            knn = KNN(k=best_local_k)
            knn.fit(X_train, y_train)
            predictions = knn.predict(X_test)
            test_accuracy = (predictions == y_test).sum() / len(y_test)
            cm = confusion_matrix(y_test, predictions)
            report = classification_report(y_test, predictions, output_dict=True, zero_division=0)
            
            best_f1 = best_f1_local # O F1 da validação
            best_split = (train_per, test_per, val_per, best_local_k, test_accuracy, cm, report)
    

    # --- Lógica Original do main.py (Salvar métricas do 'best_split') ---
    best_dir = f'best_k_{best_split[3]}_train_{best_split[0]:.2f}_test_{best_split[1]:.2f}_val_{best_split[2]:.2f}'
    fileName = f'k_{best_split[3]}_train_{best_split[0]}_test_{best_split[1]}_val_{best_split[2]}.json'
    
    os.rename(f'metrics/{dfDirName}/k_{best_split[3]}_train_{best_split[0]}_test_{best_split[1]}_val_{best_split[2]}',f'metrics/{dfDirName}/{best_dir}')

    dataSet = 'test'
    with open(f'metrics/{dfDirName}/{best_dir}/{fileName}', 'r') as f:
        metrics = json.load(f)
        metrics[dataSet] = {
            'accuracy': float(best_split[4]),
            'precision': float(best_split[6]['macro avg']['precision']),
            'recall': float(best_split[6]['macro avg']['recall']),
            'f1_score': float(best_split[6]['macro avg']['f1-score']),
            'confusion_matrix': best_split[5].tolist()
        }
    
    with open(f'metrics/{dfDirName}/{best_dir}/{fileName}', 'w') as f:
        json.dump(metrics, f, indent=4)
    
    plot_confusion_matrix(f'metrics/{dfDirName}/{best_dir}/{fileName}', dataSet=dataSet, isBest=True, show=False)
    plot_metrics(f'metrics/{dfDirName}/{best_dir}/{fileName}', dataSet=dataSet, isBest=True, show=False)
        
    # --- Log Original do main.py (Mantido) ---
    print(f"\nMelhor split: Train={best_split[0]:.2f}, Test={best_split[1]:.2f}, Val={best_split[2]:.2f}, k={best_split[3]}, Train-F1={best_f1:.4f}, Test-F1={metrics[dataSet]['f1_score']:.4f}")